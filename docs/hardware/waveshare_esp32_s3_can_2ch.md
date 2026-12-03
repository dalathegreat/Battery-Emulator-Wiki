---
title: "Waveshare ESP32‐S3‐CAN‐2CH"
---

**MCU / flash:** ESP32-S3R8 (Xtensa LX7 dual-core, 240 MHz) with 8 MB octal PSRAM, 16 MB flash.

!!! warning "Unified firmware only"
    This board is only supported through the [Unified firmware](../setup/software/unified_firmware.md): there is no separate firmware build for it. Install the Unified firmware together with the board's configuration file, [`waveshare-esp32s3-can-2ch.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-can-2ch.json).

The **Waveshare ESP32-S3-CAN-2CH** is the two-CAN sibling of the [Waveshare ESP32-S3-RS485-CAN](waveshare_esp32_s3_rs485_can.md), in the same DIN rail enclosure. Its two isolated CAN interfaces are `CAN_1`, on the ESP32-S3's own CAN controller, and `CAN_2`, on an XL2515 controller compatible with the MCP2515. It has no RS485 port and no CAN FD. It is powered with 7-36 V on its screw terminal, or 5 V over USB-C.

## Purchase link

You can buy the hardware from the official [Waveshare](https://www.waveshare.com/esp32-s3-can-2ch.htm) shop, in either version: with the internal or the external Wi-Fi antenna (-U).
