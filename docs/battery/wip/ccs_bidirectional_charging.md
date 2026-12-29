---
title: "CCS bidirectional charging"
---

!!! warning "Work in progress"
    The CCS bidirectional charging integration (Chargebyte CCS V2X) is experimental and incomplete: it can be selected in the Settings, but it is untested and not meant for regular use. Can you help? See [data needed for a new battery integration](../../setup/contributing/data_needed_for_new_battery_integration.md).

--8<-- "snippets/small_flash.md"

TODO fill this wiki page with a step by step guide in order to build a bidi CCS charging station.

The integration switches these outputs itself. In the [Unified firmware](../../setup/software/unified_firmware.md), the `active_low` option of the two ports applies to them:

| Output | Port | Switches |
|---|---|---|
| Positive contactor | [`contactor_control`](../../setup/software/unified_firmware.md#contactor_control) | Precharge contactor |
| Negative contactor | [`contactor_control`](../../setup/software/unified_firmware.md#contactor_control) | Main contactor |
| BMS power | [`bms_power`](../../setup/software/unified_firmware.md#bms_power) | Disconnects CP and PP for 2 s, one minute after charging stopped |

Initial PR for software compatibility:
[Battery-Emulator](https://github.com/dalathegreat/Battery-Emulator/pull/2460)

Pictures from initial prototype tests at a german university:
![](../../images/ccs-bidirectional-charging-01.jpg)
![](../../images/ccs-bidirectional-charging-02.jpg)
