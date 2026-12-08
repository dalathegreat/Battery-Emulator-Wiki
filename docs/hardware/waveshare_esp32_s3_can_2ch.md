---
title: "Waveshare ESP32‐S3‐CAN‐2CH"
---

**MCU / flash:** ESP32-S3 R8 (Xtensa LX7 dual-core, 240 MHz) with 8 MB octal PSRAM, 16 MB flash.

!!! warning "Unified firmware only"
    This board is only supported through the [Unified firmware](../setup/software/unified_firmware.md): there is no separate firmware build for it. Install the Unified firmware together with the board's configuration file, [`waveshare-esp32s3-can-2ch.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-can-2ch.json).

The **Waveshare ESP32-S3-CAN-2CH** is the two-CAN sibling of the [Waveshare ESP32-S3-RS485-CAN](waveshare_esp32_s3_rs485_can.md), in the same DIN rail enclosure. Its two isolated CAN interfaces are `CAN_1`, on the ESP32-S3's own CAN controller, and `CAN_2`, on an XL2515 controller compatible with the MCP2515. It has no RS485 port and no CAN FD. It is powered with 7-36 V on its screw terminal, or 5 V over USB-C.

## Where this hardware shines

For setups that require separate CAN buses for the inverter and the battery, it's a plug-and-play solution. 

<img width="1167" height="768" alt="image" src="https://github.com/user-attachments/assets/21a2a86c-bd7e-48a6-94d8-a0271f4a4e96" />

There is no default GPIO assignment table for this board, as with [Unified firmware](../setup/software/unified_firmware.md) almost any custom GPIO assignment can be deployed for a selection of features needed in any specific setup.

## Optional accessories

### Expansion header

The board has pads for a 20-pin **2.0mm** pitch pin header:

<img width="1200" height="698" alt="image" src="https://github.com/user-attachments/assets/36182724-494f-42fe-898c-44f86f7802b8" />

Pigtail cable (2x10P): [AliExpress](https://s.click.aliexpress.com/e/_c39RWljL) - recommended.

Another version, cut in half: [AliExpress](https://s.click.aliexpress.com/e/_c2xzReCD).

And yet another (2x10P): [AliExpress](https://s.click.aliexpress.com/e/_c2xBwT9r).

2.0 to 2.54mm Dupont wires: [AliExpress](https://s.click.aliexpress.com/e/_c3MjvIsZ)

Socket for own soldering: [AliExpress](https://s.click.aliexpress.com/e/_c40ysIWz).

Choose the **2x10p** version!

## Purchase link

You can buy the hardware from the official [Waveshare](https://www.waveshare.com/esp32-s3-can-2ch.htm) shop, in either version: with the internal or the external Wi-Fi antenna (-U).

### See also

- [BOOT button](../setup/software/boot_button_functions.md) for special features to enable AP, wipe wifi settings, or factory reset the device
- [CAN add-on MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) for an additional CAN interface

