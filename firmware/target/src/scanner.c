/* SPDX-License-Identifier: MIT */
#define DT_DRV_COMPAT yeti_ec60
#include "core.h"
#include "calibration.h"
#include "usb_policy.h"
#include "gpio_modes.h"
#include "scanner_control.h"
#include <errno.h>
#include <stdlib.h>
#include <string.h>
#include <zephyr/device.h>
#include <zephyr/drivers/adc.h>
#include <zephyr/drivers/gpio.h>
#include <zephyr/drivers/kscan.h>
#include <zephyr/kernel.h>
#include <zephyr/settings/settings.h>
#include <zephyr/shell/shell.h>
#include <zephyr/sys/util.h>

static struct yeti_core core;
static const struct device *scan_device;
static kscan_callback_t callback;
static atomic_t enabled;
static bool io_fault;
static bool calibrated;
static atomic_t calibration_loaded;
static uint16_t raw[5][15];
static struct yeti_cal_stats released[5][15], pressed[5][15];
static const uint16_t active[5] = {0x7fff, 0x3fff, 0x2fff, 0x6ffd, 0x0646};
static unsigned pressed_row, pressed_col;
static bool calibration_started;
static unsigned cursor;
static uint32_t pulse_started, timing_count, timing_min = UINT32_MAX, timing_max;
static bool pulse_active;
static int calibration_mode;
static bool idle_scan;
static bool afe_asleep;
static int64_t idle_since;
static struct yeti_calibration saved;
static int load_calibration(const char *name, size_t len, settings_read_cb read,
                            void *arg) {
  if (strcmp(name, "thresholds"))
    return -ENOENT;
  if (len != sizeof(saved))
    return -EINVAL;
  struct yeti_calibration value;
  if (read(arg, &value, sizeof(value)) != sizeof(value) ||
      !yeti_calibration_valid(&value, YETI_CALIBRATION_VERSION))
    return -EINVAL;
  saved = value;
  atomic_set(&calibration_loaded, 1);
  return 0;
}
SETTINGS_STATIC_HANDLER_DEFINE(yeti60, "yeti60", NULL, load_calibration, NULL,
                               NULL);
static int __unused command(const struct shell *shell, size_t argc,
                            char **argv) {
  unsigned action = 0;
  if (argc == 2 && !strcmp(argv[1], "release"))
    action = 1;
  else if (argc == 4 && !strcmp(argv[1], "press")) {
    char *end;
    unsigned long row = strtoul(argv[2], &end, 10);
    if (end == argv[2] || *end || row >= 5)
      return -EINVAL;
    unsigned long col = strtoul(argv[3], &end, 10);
    if (end == argv[3] || *end || col >= 15 || !(active[row] & BIT(col)))
      return -EINVAL;
    action = 2 | ((row * 15 + col) << 8);
  } else if (argc == 2 && !strcmp(argv[1], "save"))
    action = 3;
  else if (argc == 2 && !strcmp(argv[1], "status"))
    action = 4;
  else if (argc == 2 && !strcmp(argv[1], "timing"))
    action = 5;
  else
    return -EINVAL;
  int err = yeti_scan_submit(action);
  if (err) {
    if (err == -ENODEV)
      shell_error(shell, "Scanner unavailable: initialization has not succeeded.");
    else if (err == -EIO)
      shell_error(shell, "Scanner fault latched: diagnose hardware and reset before capture/save.");
    else if (err == -EBUSY)
      shell_error(shell, "Scanner command pending: wait for its response.");
    return err;
  }
  if ((action & 255) == 1)
    shell_print(shell, "Queued: release ALL keys until capture completes.");
  else if ((action & 255) == 2)
    shell_print(shell, "Queued: hold the selected key BEFORE press row col; "
                       "keep it held until capture completes. Use status for bounds.");
  else
    shell_print(shell, "Queued: wait for the scanner response.");
  return 0;
}
#if defined(CONFIG_SHELL)
SHELL_CMD_ARG_REGISTER(yeti_calibrate, NULL,
                       "release | press row col | status | timing | save", command, 2, 2);
#endif

static const struct device *const ports[] = {
    DEVICE_DT_GET(DT_NODELABEL(gpio0)), DEVICE_DT_GET(DT_NODELABEL(gpio1))};
static const struct device *const saadc = DEVICE_DT_GET(DT_NODELABEL(adc));
static void gpio(void *ctx, uint8_t pin, enum yeti_mode mode) {
  ARG_UNUSED(ctx);
  for (unsigned r = 0; r < YETI_ROWS; r++)
    if (pin == yeti_rows[r]) {
      if (mode == Y_HIGH) {
        /* The system cycle counter is RTC based in this build. Keep its
         * resolution explicit; this is not a hardware sample timestamp. */
        pulse_started = k_cycle_get_32();
        pulse_active = true;
      } else if (mode == Y_LOW || mode == Y_HIZ) {
        pulse_active = false;
      }
      break;
    }
  gpio_flags_t flags = yeti_target_gpio_flags(mode);
  if (gpio_pin_configure(ports[pin / 32], pin % 32, flags))
    io_fault = true;
}
static void wait_us(void *ctx, uint32_t us) {
  ARG_UNUSED(ctx);
  if (us >= 1000)
    k_sleep(K_USEC(us));
  else
    k_busy_wait(us);
}
/* nRF52840 single-ended 12-bit SAADC outputs signed two's-complement counts and
 * can legitimately return small negative values near 0 V (unused matrix slots or
 * unpressed pads) due to offset/noise. Clamp bounded floor noise to 0 while still
 * rejecting large negative or overrange values as ADC faults. */
#define YETI_SAADC_NEG_NOISE_FLOOR (-64)
static int yeti_saadc_normalize(int16_t raw_sample) {
  if (raw_sample < YETI_SAADC_NEG_NOISE_FLOOR || raw_sample > 4095)
    return -ERANGE;
  return raw_sample < 0 ? 0 : (int)raw_sample;
}
static int sample(void *ctx, uint8_t ain, uint32_t acquisition) {
  ARG_UNUSED(ctx);
  if (io_fault)
    return -EIO;
  static bool saadc_calibrated;
  bool do_calibrate = !saadc_calibrated;
  struct adc_channel_cfg channel = {
      .gain = ADC_GAIN_1_6,
      .reference = ADC_REF_INTERNAL,
      .acquisition_time = ADC_ACQ_TIME(ADC_ACQ_TIME_MICROSECONDS, acquisition),
      .channel_id = 0,
      .input_positive = ain + 1,
  };
  int err = adc_channel_setup(saadc, &channel);
  int16_t value = 0;
  struct adc_sequence seq = {.channels = BIT(0),
                             .buffer = &value,
                             .buffer_size = sizeof(value),
                             .resolution = 12,
                             .calibrate = do_calibrate};
  if (err)
    return err;
  err = adc_read(saadc, &seq);
  if (err)
    return err;
  saadc_calibrated = true;
  int normalized = yeti_saadc_normalize(value);
  if (normalized < 0)
    return normalized;
  /* Exclude the one-time boot CALIBRATEOFFSET read from scan timing stats. */
  if (!do_calibrate && ain == YETI_ADC_AIN && pulse_active) {
    uint32_t elapsed = k_cycle_get_32() - pulse_started;
    timing_min = MIN(timing_min, elapsed);
    timing_max = MAX(timing_max, elapsed);
    if (timing_count < UINT32_MAX)
      timing_count++;
  }
  if (ain == YETI_ADC_AIN && cursor < 75) {
    raw[cursor % 5][cursor / 5] = (uint16_t)normalized;
    cursor++;
  }
  return normalized;
}
static bool unused_report(void *ctx, enum yeti_link link,
                          const uint8_t report[8]) {
  ARG_UNUSED(ctx);
  ARG_UNUSED(link);
  ARG_UNUSED(report);
  /* ZMK owns HID delivery; this core callback only acknowledges consumption. */
  return true;
}
static void fault_shutdown(int err, uint16_t previous[YETI_ROWS]) {
  /* Run on the scan owner before another frame/capture can be published. */
  bool first = yeti_scan_fault();
  (void)yeti_power(&core, false);
  for (unsigned row = 0; row < YETI_ROWS; row++) {
    for (unsigned col = 0; col < YETI_COLS; col++)
      if ((previous[row] & BIT(col)) && callback)
        callback(scan_device, row, col, false);
    previous[row] = 0;
  }
  afe_asleep = false;
  idle_scan = false;
  calibration_mode = 0;
  calibration_started = false;
  calibrated = false;
  if (first)
    printk("YETI60 scanner fault latched: err=%d gpio_fault=%u; "
           "AFE off, keys released; diagnose hardware and reset.\n",
           err, io_fault ? 1u : 0u);
}
static void run(void *a, void *b, void *c) {
  ARG_UNUSED(a);
  ARG_UNUSED(b);
  ARG_UNUSED(c);
  uint16_t previous[YETI_ROWS] = {0};
  idle_since = k_uptime_get();
  while (true) {
    if (yeti_scan_state() == Y_SCAN_OFFLINE) {
      k_sleep(K_MSEC(20));
      continue;
    }
    if (yeti_scan_state() == Y_SCAN_RUNNING &&
        atomic_cas(&calibration_loaded, 1, 0)) {
      memcpy(core.cfg.low, saved.low, sizeof(saved.low));
      memcpy(core.cfg.high, saved.high, sizeof(saved.high));
      memset(core.matrix, 0, sizeof(core.matrix));
      memset(core.count, 0, sizeof(core.count));
      calibrated = true;
    }
    int action = yeti_scan_take();
    if (action < 0) {
      printk("YETI60 queued calibration rejected: scanner fault latched.\n");
      action = 0;
    }
    if ((action & 255) == 1) {
      calibrated = false;
      calibration_started = true;
      calibration_mode = 1;
      for (unsigned r = 0; r < 5; r++)
        for (unsigned c = 0; c < 15; c++) {
          yeti_cal_reset(&released[r][c]);
          yeti_cal_reset(&pressed[r][c]);
        }
    } else if ((action & 255) == 2) {
      bool ready = calibration_started && calibration_mode == 0;
      for (unsigned r = 0; r < 5; r++)
        for (unsigned c = 0; c < 15; c++)
          if ((active[r] & BIT(c)) &&
              released[r][c].count < YETI_CAL_CAPTURE_SAMPLES)
            ready = false;
      unsigned index = (unsigned)action >> 8;
      if (ready && index < 75 && (active[index / 15] & BIT(index % 15))) {
        pressed_row = index / 15;
        pressed_col = index % 15;
        yeti_cal_reset(&pressed[pressed_row][pressed_col]);
        calibrated = false;
        calibration_mode = 2;
      } else
        printk("YETI60: wait for release/current key capture to complete.\n");
    } else if ((action & 255) == 3) {
      struct yeti_calibration candidate = {.version = YETI_CALIBRATION_VERSION};
      bool valid = calibration_started && calibration_mode == 0;
      for (unsigned r = 0; r < 5; r++)
        for (unsigned c = 0; c < 15; c++) {
          uint16_t guard;
          candidate.low[r][c] = 4094;
          candidate.high[r][c] = 4095;
          if ((active[r] & BIT(c)) &&
              !yeti_cal_thresholds(&released[r][c], &pressed[r][c],
                                   &candidate.low[r][c], &candidate.high[r][c],
                                   &guard)) {
            valid = false;
            printk("YETI60 rejected key %u,%u: samples/margin/saturation\n", r, c);
          }
        }
      bool saved_ok = false;
      candidate.crc32 = yeti_calibration_checksum(&candidate);
      if (valid && !settings_save_one("yeti60/thresholds", &candidate, sizeof(candidate))) {
        saved_ok = true;
        saved = candidate;
        memcpy(core.cfg.low, saved.low, sizeof(saved.low));
        memcpy(core.cfg.high, saved.high, sizeof(saved.high));
        memset(core.matrix, 0, sizeof(core.matrix));
        memset(core.count, 0, sizeof(core.count));
        calibrated = true;
      }
      printk("YETI60 calibration %s\n", saved_ok ? "saved" : "rejected; inspect status and recapture");
    } else if ((action & 255) == 5) {
      if (timing_count)
        printk("YETI60 timing: n=%u min_us=%u max_us=%u clock_hz=%u "
               "(RTC-quantized estimates with one tick guard; not sample timestamps)\n",
               timing_count, (unsigned)k_cyc_to_us_ceil64((uint64_t)timing_min + 1),
               (unsigned)k_cyc_to_us_ceil64((uint64_t)timing_max + 1),
               (unsigned)CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC);
      else
        printk("YETI60 timing: no successful scan samples since boot\n");
    } else if ((action & 255) == 4) {
      printk("YETI60 calibration contract=0x%08x valid=%u scanner_fault=%u\n",
             (unsigned)YETI_CALIBRATION_VERSION, calibrated ? 1u : 0u,
             yeti_scan_state() == Y_SCAN_FAULT ? 1u : 0u);
      printk("key,row,col,release_n,release_min,release_max,press_n,press_min,press_max,low,high,guard,valid\n");
      for (unsigned r = 0; r < 5; r++)
        for (unsigned c = 0; c < 15; c++) {
          if (!(active[r] & BIT(c)))
            continue;
          uint16_t low = 0, high = 0, guard = 0;
          bool valid = yeti_cal_thresholds(&released[r][c], &pressed[r][c], &low, &high, &guard);
          printk("key,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u\n", r, c,
                 released[r][c].count, released[r][c].minimum, released[r][c].maximum,
                 pressed[r][c].count, pressed[r][c].minimum, pressed[r][c].maximum,
                 low, high, guard, valid ? 1u : 0u);
        }
    }
    (void)yeti_target_usb_poll();
    if (yeti_scan_state() == Y_SCAN_FAULT) {
      k_sleep(K_MSEC(100));
      continue;
    }
    if (atomic_get(&enabled)) {
      if (afe_asleep && yeti_afe(&core, true) == 0)
        afe_asleep = false;
      cursor = 0;
      int err = afe_asleep ? -1 : yeti_scan(&core);
      if (err || io_fault) {
        fault_shutdown(err, previous);
        k_sleep(K_MSEC(100));
        continue;
      }
      if (!err && calibration_mode == 1) {
        for (unsigned r = 0; r < 5; r++)
          for (unsigned c = 0; c < 15; c++)
            yeti_cal_add(&released[r][c], raw[r][c]);
        if (released[0][0].count >= YETI_CAL_CAPTURE_SAMPLES) {
          calibration_mode = 0;
          printk("YETI60 release capture complete; 128 frames.\n");
        }
      } else if (!err && calibration_mode == 2) {
        struct yeti_cal_stats *stats = &pressed[pressed_row][pressed_col];
        yeti_cal_add(stats, raw[pressed_row][pressed_col]);
        if (stats->count >= YETI_CAL_CAPTURE_SAMPLES) {
          calibration_mode = 0;
          printk("YETI60 press capture complete %u,%u: n=%u min=%u max=%u\n",
                 pressed_row, pressed_col, stats->count, stats->minimum, stats->maximum);
        }
      }
      if (!calibrated) {
        memset(core.matrix, 0, sizeof(core.matrix));
        memset(core.count, 0, sizeof(core.count));
      }
      bool changed = false;
      for (unsigned row = 0; row < YETI_ROWS; row++) {
        uint16_t bits = previous[row] ^ core.matrix[row];
        changed |= bits != 0;
        for (unsigned col = 0; col < YETI_COLS; col++)
          if ((bits & BIT(col)) && callback)
            callback(scan_device, row, col, (core.matrix[row] & BIT(col)) != 0);
        previous[row] = core.matrix[row];
      }
      bool any_key = false, pending = false;
      for (unsigned row = 0; row < YETI_ROWS; row++) {
        any_key |= core.matrix[row] != 0;
        for (unsigned col = 0; col < YETI_COLS; col++)
          if (active[row] & BIT(col))
            pending |= core.count[row][col] != 0;
      }
      /* Confirm an observed edge at the active rate, without bypassing the
       * normal debounce. A second idle interval can miss a short key hold. */
      if (any_key || changed || pending || calibration_mode) {
        idle_since = k_uptime_get();
        idle_scan = false;
      } else if (!idle_scan &&
                 k_uptime_get() - idle_since >= CONFIG_YETI60_IDLE_AFTER_MS) {
        idle_scan = true;
      }
      if (!err && !io_fault && idle_scan && !any_key && !calibration_mode &&
          IS_ENABLED(CONFIG_YETI60_AFE_IDLE_GATING)) {
        if (yeti_afe(&core, false) == 0)
          afe_asleep = true;
      }
    } else if (!afe_asleep && IS_ENABLED(CONFIG_YETI60_AFE_IDLE_GATING)) {
      if (yeti_afe(&core, false) == 0)
        afe_asleep = true;
    }
    if (io_fault)
      fault_shutdown(-EIO, previous);
    k_sleep(K_MSEC(idle_scan ? CONFIG_YETI60_IDLE_SCAN_MS
                             : CONFIG_YETI60_ACTIVE_SCAN_MS));
  }
}
K_THREAD_DEFINE(scan_thread, 4096, run, NULL, NULL, NULL, 2, 0, 0);
static int configure(const struct device *dev, kscan_callback_t cb) {
  ARG_UNUSED(dev);
  callback = cb;
  return cb ? 0 : -EINVAL;
}
static int enable(const struct device *dev) {
  ARG_UNUSED(dev);
  atomic_set(&enabled, 1);
  return 0;
}
static int disable(const struct device *dev) {
  ARG_UNUSED(dev);
  atomic_clear(&enabled);
  return 0;
}
static int init(const struct device *dev) {
  if (yeti_scan_state() != Y_SCAN_OFFLINE)
    return -EALREADY;
  if (!device_is_ready(saadc) || !device_is_ready(ports[0]) ||
      !device_is_ready(ports[1]))
    return -ENODEV;
  struct yeti_hal hal = {NULL, gpio, wait_us, sample, unused_report};
  struct yeti_config cfg = {.debounce_frames = 2,
                            .afe_settle_us = 5000,
                            .mux_settle_us = 3,
                            .discharge_us = 10,
                            .charge_us = 5,
                            .acquisition_us = 40};
  for (unsigned r = 0; r < YETI_ROWS; r++)
    for (unsigned c = 0; c < YETI_COLS; c++) {
      cfg.low[r][c] = 1500;
      cfg.high[r][c] = 2000;
    }
  if (yeti_init(&core, &hal, &cfg) || yeti_target_usb_init() ||
      yeti_power(&core, true) || io_fault) {
    if (core.initialized)
      (void)yeti_power(&core, false);
    return -EIO;
  }
  scan_device = dev;
  (void)yeti_scan_ready();
  return 0;
}
static const struct kscan_driver_api api = {.config = configure,
                                            .enable_callback = enable,
                                            .disable_callback = disable};
DEVICE_DT_INST_DEFINE(0, init, NULL, NULL, NULL, POST_KERNEL,
                      CONFIG_KERNEL_INIT_PRIORITY_DEVICE, &api);
