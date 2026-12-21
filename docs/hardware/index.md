---
title: "Emulator Hardware"
hide:
  - toc
---

# Compatible Emulator Hardware

There are many hardware kits that can run the Battery-Emulator software. Amount of stars ⭐ signal how easy to use the hardware is for a newcomer:

|  Product | Notes | CAN interfaces | Newcomer friendly | All features | [Unified firmware](#unified-firmware) |
| :---------: | :---------: | :----------: | :----------: | :----------: | :----------: |
| [Stark CMR Module](stark_cmr.md) | Professional HW, CE certified, Massive I/O, DIN rail mount | 2 (+ 1 add-on) | ⭐⭐⭐ | ✅ | ❌
| [BECom](becom.md) | Open source triple-CAN and RS485 (fully isolated), DIN rail mount | 3 | ⭐⭐⭐ | ✅ | ✅
| [LilyGo T-2CAN](lilygo_t_2can.md) | Dual isolated CAN | 2 (+ 1 add-on) | ⭐⭐⭐ | ✅ | ✅
| [LilyGo T-2CANFD](lilygo_t_2can.md) | Isolated CAN & Isolated CAN-FD | 2 (+ 1 add-on) | ⭐⭐⭐ | ✅ | ✅
| [Waveshare ESP32-S3-RS485-CAN](waveshare_esp32_s3_rs485_can.md) | CAN & Modbus, DIN rail mount | 1 (+ 1 add-on) | ⭐⭐ | ✅ | ✅
| [Waveshare ESP32-S3-CAN-2CH](waveshare_esp32_s3_can_2ch.md) | Dual isolated CAN, DIN rail mount, [Unified firmware](#unified-firmware) only | 2 | ⭐⭐ | ✅ | ✅
| [DFRobot Edge101](dfrobot_edge101.md) | CAN & Modbus, metal enclosure, Massive I/O, DIN rail mount | 1 | ⭐⭐ | ✅ | ❌
| [3LB](https://github.com/malcolmputer/3lb) | Open source triple-CAN (fully isolated) | 3 (+ ? add-on) | ⚠️ | ❔ | ❌
| [LilyGo T-CAN485](lilygo_t_can485.md)   | CAN & Modbus! | 1 (+ 1 add-on) | ⭐ | [Reduced](#small-flash-boards) | ❌
| [ESP32 Devkit V1](esp32_devkit_v1.md) | Build your own! For expert tinkerers | | ⭐ | [Reduced](#small-flash-boards) | ❌

!!! info "NOTE"
    There is no way to purchase a pre-programmed device. This is a hobbyist open source project. You will be responsible for loading the software and setting it up correctly for your components. There is however a [support Discord group](https://www.patreon.com/dala) available.

## Unified firmware { #unified-firmware }

The boards marked ✅ in the **Unified firmware** column can all run the same firmware binary, the [Unified firmware](../setup/software/unified_firmware.md). What tells them apart is a small configuration file stored on the board, which describes its hardware abstraction layer: which GPIO drives which contactor, where the CAN and RS485 transceivers are, whether there is a status LED or a display. The file can be changed at runtime from the web interface, without recompiling or reflashing, and the same binary runs on other ESP32-S3 boards too, once someone writes a file for them. The boards marked ❌ are built around the original ESP32 and keep their own firmware builds.

## Small flash boards { #small-flash-boards }

The [LilyGo T-CAN485](lilygo_t_can485.md) and the [ESP32 DevKit](esp32_devkit_v1.md) have only 4 MB of flash, so their firmware is built without some features to make room for the rest. 

??? quote "Reduced features"
    | Feature | On a small flash board |
    |---|---|
    | [MG 5](../battery/mg5_marvel_r.md) battery | Not offered in the battery list |
    | [Stellantis ECMPv2 102S & STLA 96S](../battery/stellantis_ecmp_citroen_ds_opel_peugeot.md#compatible-44kwh-82kwh-stla-medium-platform-batteries) battery | Not offered in the battery list |
    | [Degradation reset for Nissan LEAF](../battery/nissan_leaf_e_nv200.md#performing-the-reset) | No reset button, the LEAF battery itself works |
    | [SOC Havrla for BMW i3](../battery/bmw_i3.md#soc-havrla-voltage-based-soc), with its charge and discharge limits near full and empty, the End-of-charge power and Charge ramp shift settings, the internal resistance estimate and their MQTT values | The BMS SOC and the BMS power limits are always used, the i3 battery itself works |
    | [QNHCK2-16 DC current clamp](../setup/hardware/shunt_qnhck2_16.md) | Not offered in the measurement devices list |
    | "Custom Clamp" shunt | Not offered in the measurement devices list |
    | [CHAdeMO V2X](../battery/wip/chademo_vehicle.md) battery, with its CT clamp and IVT shunt support | Not offered in the battery list |
    | [Chargebyte CCS V2X](../battery/wip/ccs_bidirectional_charging.md) battery | Not offered in the battery list |
    | [Chevrolet Volt Gen1 charger](../setup/chargers/chevrolet_volt_gen1.md) | No Charger option in the settings |
    | [Nissan LEAF PDM charger](../setup/chargers/nissan_leaf_pdm.md) | No Charger option in the settings |
    | `<hostname>.local` address (mDNS) | Reach the board by its IP address instead |
    | [I2C display (SSD1306)](../setup/software/i2c_display.md) | Not offered for the configurable port |
    | Built-in help texts of the [Settings page](../setup/software/webserver_guide.md#settings) | Shown only when the browser has Internet access |
    | Built-in DTC descriptions on the battery pages | Shown only when the browser has Internet access |
    | Web UI icon in the browser tab (favicon) | The browser shows its default icon |
    | [SPI metrics page](../setup/software/webserver_guide.md#spi-metrics) | No SPI metrics page or button |
    | RS485 driver-enable (DE) pin control | Not driven (matters only for an RS485 transceiver that needs it) |

## Status LED 🟢

Some boards have a built-in LED that is used to signal current status. Most boards expose a GPIO pin where you can attach your own WS2812-compatible pixel you can cut off a LED strip. With this feature, it is easy to at a glance catch what info the board is getting. It will show the current colors:

* 🟢 Pulses green if all is well and BMS is active
* 🟡 Pulses yellow if battery has entered a warning state
* 🔴 Solid red if battery goes into a fault state
* 🔵 Solid blue when upgrading firmware via OTA or before rebooting
* ⚪ Pulses white at various speeds when the BOOT/User button has [been long pressed for various tasks](../setup/software/boot_button_functions.md) at runtime

The Status LED pulse pattern can be **Classic** (the default), it breathes evenly over a 3 s cycle, just showing the emulator is alive. **Energy Flow** follows power: a slow rise with a quick drop while charging, a slow fade with a snap back while discharging, and Classic's even breathing when idle. **Heartbeat** pulses a double "lub-dub" over a dim glow, at 35 BPM when OK and 70 BPM on a warning.

By visiting the [Events page](../setup/software/webserver_guide.md#events) in the Webserver UI, you can see which specific warnings/faults are active.

## Connectivity 🛜

The board has wifi, and supports running a [Webserver that you can connect to for real time values](../setup/software/webserver_guide.md), [Over The Air updates](../setup/software/ota_update.md) (OTA), cellmonitoring, changing settings and more. See the [Webserver](../setup/software/webserver_guide.md) page for more info on how to use the system.

For those into [home automation](../setup/software/home_assistant.md), the code is also supports [MQTT](../setup/software/mqtt.md). 

## Optional screen via ESPNow 🖥️
No Battery-Emulator hardware comes with displays by default. If you want to add a local display to your system, the best option is to add a [ESPNow](../setup/software/espnow.md) compatible microcontroller, which will wirelessly connect to the Battery-Emulator board and display statistics.
