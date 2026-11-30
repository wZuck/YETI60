#!/usr/bin/env python3
"""Verify verbatim scanner.c SAADC sample() clamping, calibration and fault boundaries under ASan/UBSan."""

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCANNER = ROOT / "firmware/target/src/scanner.c"


def extract_function(source: str, name: str) -> str:
    match = re.search(rf"^(?:static )?(?:int|void)(?: __unused)? {name}\(", source, re.M)
    assert match, f"Function {name} not found in scanner.c"
    brace = source.index("{", match.start())
    depth = 1
    end = brace + 1
    while depth:
        depth += (source[end] == "{") - (source[end] == "}")
        end += 1
    return source[match.start() : end] + "\n"


HARNESS = r"""
#include <assert.h>
#include <errno.h>
#include <limits.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define ARG_UNUSED(x) (void)(x)
#define BIT(x) (1u << (x))
#define MIN(a, b) ((a) < (b) ? (a) : (b))
#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define YETI_ADC_AIN 4
#define YETI_BAT_AIN 3
#define ADC_GAIN_1_6 1
#define ADC_REF_INTERNAL 2
#define ADC_ACQ_TIME_MICROSECONDS 3
#define ADC_ACQ_TIME(u, v) ((u) * 1000u + (v))

struct device { int id; };
struct adc_channel_cfg {
  int gain;
  int reference;
  unsigned acquisition_time;
  uint8_t channel_id;
  uint8_t input_positive;
};
struct adc_sequence {
  uint32_t channels;
  void *buffer;
  size_t buffer_size;
  uint8_t resolution;
  bool calibrate;
};

static const struct device mock_saadc = {1};
static const struct device *const saadc = &mock_saadc;
static bool io_fault;
static uint16_t raw[5][15];
static unsigned cursor;
static uint32_t pulse_started, timing_count, timing_min = UINT32_MAX, timing_max;
static bool pulse_active;

static int setup_err;
static int read_err;
static int16_t read_val;
static unsigned setup_calls, read_calls, calibrate_calls;
static uint8_t last_input_positive;
static uint32_t now_cycles;

static uint32_t k_cycle_get_32(void) { return now_cycles; }
static int adc_channel_setup(const struct device *dev, const struct adc_channel_cfg *cfg) {
  assert(dev == saadc);
  setup_calls++;
  last_input_positive = cfg->input_positive;
  return setup_err;
}
static int adc_read(const struct device *dev, const struct adc_sequence *seq) {
  assert(dev == saadc && seq->resolution == 12 && seq->buffer_size == sizeof(int16_t));
  read_calls++;
  if (seq->calibrate)
    calibrate_calls++;
  if (read_err)
    return read_err;
  *(int16_t *)seq->buffer = read_val;
  return 0;
}

#include "sample_under_test.inc"

int main(void) {
  /* 1. Driver error on first read leaves calibration pending and does not touch raw/cursor. */
  read_err = -EIO;
  assert(sample(NULL, YETI_ADC_AIN, 40) == -EIO);
  assert(calibrate_calls == 1 && cursor == 0);
  read_err = 0;

  /* 2. Small negative single-ended SAADC floor noise clamps to 0 (never wraps to 65535 or faults).
   * Even if pulse_active is set during the fallback calibrating read, diagnostic timing is excluded. */
  pulse_started = 10;
  now_cycles = 999;
  pulse_active = true;
  int16_t noise_cases[] = {-1, -2, -16, -64};
  for (size_t i = 0; i < sizeof(noise_cases) / sizeof(noise_cases[0]); i++) {
    read_val = noise_cases[i];
    int res = sample(NULL, YETI_ADC_AIN, 40);
    assert(res == 0);
    assert(raw[i % 5][i / 5] == 0);
    assert(cursor == i + 1);
    if (i == 0) {
      assert(timing_count == 0 && timing_max == 0);
      pulse_active = false;
    }
  }
  /* Calibration triggered once on first successful read (plus the earlier failed attempt). */
  assert(calibrate_calls == 2 && last_input_positive == YETI_ADC_AIN + 1);

  /* 3. Normal 12-bit values pass through unchanged and track timing when pulse_active. */
  pulse_started = 100;
  now_cycles = 105;
  pulse_active = true;
  read_val = 0;
  assert(sample(NULL, YETI_ADC_AIN, 40) == 0);
  assert(timing_count == 1 && timing_min == 5 && timing_max == 5);
  read_val = 2048;
  assert(sample(NULL, YETI_ADC_AIN, 40) == 2048);
  assert(raw[0][1] == 2048);
  read_val = 4095;
  assert(sample(NULL, YETI_ADC_AIN, 40) == 4095);
  assert(raw[1][1] == 4095);
  pulse_active = false;

  /* 4. Battery channel also clamps bounded negative noise without advancing scan cursor. */
  unsigned before_cursor = cursor;
  read_val = -5;
  assert(sample(NULL, YETI_BAT_AIN, 40) == 0);
  assert(cursor == before_cursor && last_input_positive == YETI_BAT_AIN + 1);

  /* 5. Large negative or >4095 readings are rejected as -ERANGE without corrupting raw/cursor. */
  int16_t bad_cases[] = {-65, -500, INT16_MIN, 4096, INT16_MAX};
  for (size_t i = 0; i < sizeof(bad_cases) / sizeof(bad_cases[0]); i++) {
    read_val = bad_cases[i];
    assert(sample(NULL, YETI_ADC_AIN, 40) == -ERANGE);
    assert(cursor == before_cursor);
  }

  /* 6. io_fault short-circuits before touching SAADC. */
  unsigned calls_before = setup_calls;
  io_fault = true;
  assert(sample(NULL, YETI_ADC_AIN, 40) == -EIO);
  assert(setup_calls == calls_before);

  puts("SAADC single-ended clamp, calibration and fault checks passed (ASan/UBSan).");
  return 0;
}
"""


class ScannerSaadcContract(unittest.TestCase):
    def test_scan_control_extractions_remain_intact(self):
        source = SCANNER.read_text()
        globals_slice = source[
            source.index("static struct yeti_core core;") : source.index("static int load_calibration(")
        ]
        self.assertIn("active[5]", globals_slice)
        for fn in ("load_calibration", "command", "fault_shutdown", "run"):
            extracted = extract_function(source, fn)
            self.assertIn(fn + "(", extracted)

    def test_verbatim_sample_function_under_sanitizers(self):
        source = SCANNER.read_text()
        macro_line = next(
            line for line in source.splitlines() if line.startswith("#define YETI_SAADC_NEG_NOISE_FLOOR")
        )
        snippet = (
            macro_line
            + "\n"
            + extract_function(source, "yeti_saadc_normalize")
            + extract_function(source, "sample")
        )
        compiler = shutil.which("clang") or shutil.which("gcc")
        self.assertIsNotNone(compiler, "C compiler required")
        with tempfile.TemporaryDirectory(prefix="yeti-saadc-test-") as td:
            work = Path(td)
            (work / "sample_under_test.inc").write_text(snippet)
            src = work / "test_saadc.c"
            src.write_text(HARNESS)
            exe = work / "test_saadc"
            subprocess.run(
                [
                    compiler,
                    "-std=c11",
                    "-Wall",
                    "-Wextra",
                    "-Werror",
                    "-O1",
                    "-g",
                    "-fsanitize=address,undefined",
                    "-fno-sanitize-recover=all",
                    "-I",
                    str(work),
                    str(src),
                    "-o",
                    str(exe),
                ],
                check=True,
            )
            res = subprocess.run([str(exe)], check=True, capture_output=True, text=True)
            self.assertIn("passed", res.stdout)


if __name__ == "__main__":
    unittest.main()
