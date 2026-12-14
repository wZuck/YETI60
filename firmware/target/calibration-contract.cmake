# SPDX-License-Identifier: MIT
# Root-relative inputs keep normal/calibrator and isolated candidate builds
# consistent; console/keymap-only differences do not describe the EC signal.
function(yeti60_calibration_contract root output)
  set(inputs
    firmware/yeti60/board_pins.h
    firmware/yeti60/core.c
    firmware/yeti60/core.h
    firmware/yeti60/calibration.c
    firmware/yeti60/calibration.h
    firmware/target/src/scanner.c
    firmware/target/src/gpio_modes.h
    firmware/target/src/scanner_control.c
    firmware/target/src/scanner_control.h
    firmware/target/boards/yeti/yeti60/yeti60.dts
    firmware/target/boards/yeti/yeti60/yeti60_defconfig
    firmware/target/config/yeti60.conf
    firmware/target/config/west.yml
    firmware/target/Kconfig
    firmware/target/CMakeLists.txt
    firmware/target/calibration-contract.cmake
    mechanical/e73-fit-spec.json
    mechanical/yeti60-key-mechanism.e73.json
    mechanical/assembly-spec.json
    mechanical/e73-fit/yeti60-e73-niz-m01.dxf
    hardware/ec60-nrf52840/EC60-nRF52840.kicad_pcb)
  set(signature "yeti60-calibration-v5")
  foreach(path IN LISTS inputs)
    set(resolved "${root}/${path}")
    if(path STREQUAL "hardware/ec60-nrf52840/EC60-nRF52840.kicad_pcb" AND NOT EXISTS "${resolved}")
      set(resolved "${root}/hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb")
    endif()
    file(SHA256 "${resolved}" digest)
    string(APPEND signature "\n${path}=${digest}")
  endforeach()
  foreach(option
      CONFIG_YETI60_ACTIVE_SCAN_MS CONFIG_YETI60_IDLE_SCAN_MS
      CONFIG_YETI60_IDLE_AFTER_MS CONFIG_YETI60_AFE_IDLE_GATING)
    if(DEFINED ${option})
      set(value "${${option}}")
    elseif(option STREQUAL "CONFIG_YETI60_AFE_IDLE_GATING")
      set(value "n")
    else()
      message(FATAL_ERROR "Missing calibration scan option: ${option}")
    endif()
    string(APPEND signature "\n${option}=${value}")
  endforeach()
  string(SHA256 digest "${signature}")
  string(SUBSTRING "${digest}" 0 8 version)
  set(${output} "0x${version}" PARENT_SCOPE)
endfunction()
