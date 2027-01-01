---
title: "Waveshare ESP32‐S3‐CAN‐2CH"
---

**MCU / flash:** ESP32-S3 R8 (Xtensa LX7 dual-core, 240 MHz) with 8 MB octal PSRAM, 16 MB flash.

!!! warning "Unified firmware only"
    This board is only supported through the [Unified firmware](../setup/software/unified_firmware.md): there is no separate firmware build for it. Install the Unified firmware together with the board's configuration file, [`waveshare-esp32s3-can-2ch.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-can-2ch.json).

The **Waveshare ESP32-S3-CAN-2CH** is the two-CAN sibling of the [Waveshare ESP32-S3-RS485-CAN](waveshare_esp32_s3_rs485_can.md), in the same DIN rail enclosure. Its two isolated CAN interfaces are `CAN_1`, on the ESP32-S3's own CAN controller, and `CAN_2`, on an XL2515 controller compatible with the MCP2515. It has no RS485 port and no CAN FD. It is powered with 7-36 V on its screw terminal, or 5 V over USB-C.

## Where this hardware shines

For setups that require separate CAN buses for the inverter and the battery, it's a plug-and-play solution. 

![image](../images/waveshare-esp32-s3-can-2ch-01.png)

Its configuration file sets up the default GPIO layout below, which can be changed at any time as described on the [Unified firmware](../setup/software/unified_firmware.md#the-hardware-configuration-page) page.

| GPIO | Function |
|---|---|
| 0 | BOOT button — [long-press options available](../setup/software/boot_button_functions.md) |
| 1 | [QNHCK2-16](../setup/hardware/shunt_qnhck2_16.md) current sensor, on the [SH1.0 connector](#sh10-connector) |
| 2 | [Status LED](index.md#status-led), on the [SH1.0 connector](#sh10-connector): the board has no LED of its own |
| 3 | Positive [contactor output](../setup/software/contactor_control_via_gpio_pins.md) — or inverter disconnect [contactor output](../setup/software/contactor_control_via_gpio_pins.md), disabled by default |
| 4 | Negative [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 5 | Precharge [contactor output](../setup/software/contactor_control_via_gpio_pins.md) — or [HIA4V1 precharge control](../setup/hardware/high_voltage_source.md#option-c-hia4v1), disabled by default |
| 6 | [BMS Power](../setup/hardware/periodic_bms_reset.md) output; held at its driven level across a firmware-initiated reset/OTA reboot |
| 7 | [Equipment stop](../setup/software/equipment_stop.md) input |
| 8 | [Second battery](../setup/software/battery_2x.md) contactors output — or battery wake-up 1 (WUP1), disabled by default |
| 9 | SMA inverter contactor enable input — or battery wake-up 2 (WUP2), disabled by default |
| 10 | RS485 TX, for an external transceiver; disabled by default |
| 11 | RS485 RX, for an external transceiver; disabled by default |
| 12 | RS485 direction control (DE and /RE of the external transceiver, HIGH = transmit); disabled by default |
| 15 | CAN_1 (native CAN) TX |
| 16 | CAN_1 (native CAN) RX |
| 17 | CAN_2 (XL2515): CS |
| 18 | CAN_2 (XL2515): INT |
| 21 | CAN_2 (XL2515): SCK |
| 41 | CAN_2 (XL2515): MOSI |
| 42 | CAN_2 (XL2515): MISO |

!!! note "NOTE"
    There are no predefined other pin for this board. With the [Unified firmware](../setup/software/unified_firmware.md#ports) you can add them to the configuration file as you prefer, on the pins that are free.

## Optional accessories

### Expansion header

The board has pads for a 20-pin **2.0mm** pitch pin header:

![image](../images/waveshare-esp32-s3-can-2ch-02.png)

Pigtail cable (2x10P): [AliExpress](https://s.click.aliexpress.com/e/_c39RWljL) - recommended.

Another version, cut in half: [AliExpress](https://s.click.aliexpress.com/e/_c2xzReCD).

And yet another (2x10P): [AliExpress](https://s.click.aliexpress.com/e/_c2xBwT9r).

2.0 to 2.54mm Dupont wires: [AliExpress](https://s.click.aliexpress.com/e/_c3MjvIsZ)

Socket for own soldering: [AliExpress](https://s.click.aliexpress.com/e/_c40ysIWz).

Choose the **2x10p** version!

### SH1.0 connector

The 4-pin SH1.0 connector behind the USB-C connector carries GND, 3V3, GPIO2 and GPIO1, in the order printed on the case, the same as on the [ESP32-S3-RS485-CAN](waveshare_esp32_s3_rs485_can.md). The cable for it comes with the board. It takes:

- a **status LED** on GPIO2: an Adafruit NeoPixel or any other WS2812-compatible single LED, with GPIO2 going to its data input (DIN), 3V3 to V+ and GND to GND,
- a **current sensor** on GPIO1: see the [LV wiring of the QNHCK2-16](../setup/hardware/shunt_qnhck2_16.md#lv-wiring).

The two can share the 3V3 and GND pins. Please note that Waveshare outputs only 3.3V!

## Purchase link

You can buy the hardware from the official [Waveshare](https://www.waveshare.com/esp32-s3-can-2ch.htm) shop, in either version: with the internal or the external Wi-Fi antenna (-U).

### See also

- [BOOT button](../setup/software/boot_button_functions.md) for special features to enable AP, wipe wifi settings, or factory reset the device
- [CAN add-on MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) for an additional CAN interface

