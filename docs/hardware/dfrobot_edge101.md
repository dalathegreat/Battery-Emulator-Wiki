---
title: "DFRobot Edge101"
---

**MCU / flash:** ESP32-WROOM-32E (Xtensa LX6 dual-core, 240 MHz), 16 MB flash, 520 KB SRAM, no PSRAM.

!!! tip "Unified firmware"
    This board can run the [Unified firmware](../setup/software/unified_firmware.md), the single binary for the ESP32 boards with 8 MB of flash or more, which takes the board's wiring from a configuration file. Configuration file for this board: [`dfrobot-edge101.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/dfrobot-edge101.json).

The DFRobot Edge101 is a rugged board, with the following features.

- Isolated CAN
- Isolated RS485
- Ethernet (Will become compatible in later BE releases)
- External Wifi antenna
- PCIe expansion slot with UART
- Case with DIN Rail mount (that fits perfectly inside of a Fronius Verto)
- External IO header (where you could attach an external MCP2518FD - not supported yet)
- SD Card slot
- 16MB Flash

![image](../images/dfrobot-edge101-01.png){ width="337" height="461" }

The pin assignments below are the defaults of this board's dedicated firmware. With the [Unified firmware](../setup/software/unified_firmware.md) they can be changed, and more features added.

| GPIO | Function |
|---|---|
| 5 | SD card CS |
| 12 | SD card MOSI |
| 14 | SD card SCLK |
| 15 | User LED |
| 16 | RS485 direction control (TPT75176H DE and /RE tied together) |
| 17 | RS485 TX |
| 32 | Native CAN TX (isolated TJA1050) |
| 35 | Native CAN RX (isolated TJA1050) |
| 36 | RS485 RX |
| 38 | User button — [long-press options available](../setup/software/boot_button_functions.md) (input-only pin, external pull-up on the board, no resistors needed) |
| 39 | SD card MISO |

!!! note "NOTE"
    There's no predefined contactor, precharge, [BMS Power](../setup/hardware/periodic_bms_reset.md), [Equipment stop](../setup/software/equipment_stop.md) or wake-up pin for this board. With the [Unified firmware](../setup/software/unified_firmware.md#ports) you can add them to the configuration file as you prefer, on the pins of the [40-pin header](https://wiki.dfrobot.com/dfr0886/docs/23040) that are free.

![dfrobot101_verto](../images/dfrobot-edge101-02.jpg){ height="461" }

## Purchase link
The hardware can be bought via sites like AliExpress, the [official store](https://www.dfrobot.com/product-2934.html) and [various distributors](https://octopart.com/de/part/dfrobot/DFR0886)

## See also

- [BOOT button](../setup/software/boot_button_functions.md) for special features to enable AP, wipe wifi settings or factory reset the device
- [CAN add-on MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) for an additional CAN interface
