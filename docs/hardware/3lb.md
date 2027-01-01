---
title: "3LB"
---

**MCU / flash:** ESP32-WROOM-32E (Xtensa LX6 dual-core, 240 MHz), 16 MB flash.

!!! warning "Unified firmware"
    This board is supported through the [Unified firmware](../setup/software/unified_firmware.md). Install the `UnifiedESP32_8M` image together with the board's configuration file, [`3lb.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/3lb.json).

The **3LB** ("3 Lonely Boys") is an open source board designed by malcolmputer for the Battery-Emulator project. The KiCad project, the schematic and the Gerber files are published in the [3LB repository on GitHub](https://github.com/malcolmputer/3lb) under the CERN-OHL-S license, so you can have the board made from them.

- 3 isolated CAN interfaces, two of them with CAN FD, each with a jumper for the 120 Ω termination
- 12 relays for the contactors and the BMS power, each with its own LED
- RS485 (not isolated)
- Enable input for SMA inverters
- Status LED, BOOT and reset buttons
- Two supply inputs for 5-16 V, ideally 12 V: one for the electronics and one for the relays
- DIN rail mount

## Pin layout of board v0.1

This pin layout has been tested and confirmed working on a v0.1 board. The configuration file sets it up, and it can be changed at any time as described on the [Unified firmware](../setup/software/unified_firmware.md#the-hardware-configuration-page) page.

| GPIO | Function |
|---|---|
| 0 | BOOT button (SW2) — [long-press options available](../setup/software/boot_button_functions.md), disabled by default |
| 1 | RS485 TX, disabled by default; shared with the serial header |
| 2 | Relay RL12: [BMS Power](../setup/hardware/periodic_bms_reset.md) output, in use once one of the BMS Power reset settings is enabled |
| 3 | RS485 RX, disabled by default; shared with the serial header |
| 4 | [Status LED](index.md#status-led) |
| 13 | Relay RL5: [second battery](../setup/software/battery_2x.md) contactors output, for its positive and negative contactor together |
| 16 | Relay RL6: precharge [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 17 | CAN1 and CAN2 (MCP2517FD): SCK |
| 19 | Relay RL8: negative [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 21 | CAN1 (MCP2517FD): CS |
| 22 | CAN2 (MCP2517FD): CS |
| 23 | CAN1 and CAN2 (MCP2517FD): SDI |
| 26 | CAN0 (native CAN) RX |
| 27 | CAN0 (native CAN) TX |
| 32 | Relay RL1: positive [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 34 | CAN1 (MCP2517FD): INT |
| 35 | CAN2 (MCP2517FD): INT |
| 36 | SMA inverter contactor enable input |
| 39 | CAN1 and CAN2 (MCP2517FD): SDO |

!!! note "NOTE"
    There are no predefined other pin for this board. With the [Unified firmware](../setup/software/unified_firmware.md#ports) you can add them to the configuration file as you prefer, on the pins that are free.

!!! danger "CAUTION"
    Wire the contactors by this table. The schematic of the board suggests a different order for the relays, and a contactor on the wrong relay closes at the wrong moment, in the worst case without precharge.

!!! note "CAN1 and CAN2"
    In the published design of board v0.1 the two SPI data lines of the CAN FD controllers are crossed: their SDI is on GPIO39, which can only be an input. CAN1 and CAN2 work once these two lines have been swapped on the board, as in the table above. CAN0 is not affected.

The relays are mechanical, so leave the [PWM contactor control](../setup/software/contactor_control_via_gpio_pins.md#pwm-control-for-lower-power-draw) option off.

Board v0.2 is a different design, with CAN, CAN FD, RS485 and the relays on other pins. This configuration file does not fit it.

## Installing the software

The board has no USB port. For the first installation, connect a USB-to-serial adapter with **3.3 V** signals to the serial header J1, and power the board from its supply input:

| J1 pin | Adapter |
|---|---|
| 1 | GND |
| 4 | TX |
| 5 | RX |

Leave the other pins unconnected. Pin 3 is the board's own 3.3 V supply, where many adapters put out 5 V.

To start the bootloader, hold the BOOT button (SW2), press and release the reset button (SW1), then release BOOT. Now follow the steps for the [web installer](../setup/software/software_installation.md#flashing-over-usb-with-the-web-installer), and choose the image **UnifiedESP32_8M** with the board configuration **3LB - Default**. Press the reset button when it is done.

After that, the board can be updated [over the air](../setup/software/ota_update.md), with `BE_vX.Y.Z_UnifiedESP32_8M.ota.bin`.

## See also

- [BOOT button](../setup/software/boot_button_functions.md) for special features to enable AP, wipe wifi settings or factory reset the device
- [Contactor control via GPIO](../setup/software/contactor_control_via_gpio_pins.md) for the settings that go with the relays
- [Double battery](../setup/software/battery_2x.md) for running two packs
