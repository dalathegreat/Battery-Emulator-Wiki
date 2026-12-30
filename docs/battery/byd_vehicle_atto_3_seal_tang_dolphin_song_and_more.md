---
title: "BYD Vehicle Batteries"
---

## Compatible BYD batteries

The code is compatible with a variety of BYD vehicle batteries. Check the product code sticker, and verify that the battery has already been tested with the Battery-Emulator, indicated by the ✅-mark that contactor closing works and the pack has been confirmed working.

Make sure no FAULT [events](../setup/software/events.md#severities) are active when trying to start, this will prevent contactor operation.

|  Product Type |  Byd Model  | Energy | Capacity | Nominal voltage | Approx. weight | Status |
| :-----------: | :---------: | :----: | :------: | :-------------: | :------------: | :----: |
| PV2 | ? | 40 kWh | 150Ah | 300.8V | 330 kg | ✅ 
| PK3 | Atto 3 (2026) | 49.92kWh | 150Ah | 332.8V | 330 kg | ✅
| P48 | Atto 3 | 60.48kWh | 150Ah | 403.2V | 402 kg | ✅ 
| P4S | ? | 74.8kWh | 150Ah | 499.2V | 520 kg | ✅ 
| VD6 | Seal U DM-i | 18,32kWh | 54Ah | 339.2V | 175-181 kg | ✅ ([DM pack](#dm-phev-packs), Type B LV connector)
| VF4 | ? | 26.59 kWh | 78.4Ah | 339.2V | ? | ? |
| PA4 | Tang | 86.4kWh  | 135Ah | 640V | 600 kg | ? (Type B LV connector, not yet tested on firmware 13.3.0 or later)
| PE2 | Han | 85.4kWh  | 150Ah | 569.6V | 600 kg | :x: (Type B LV connector)
| PE4 | Seal | 61.44kWh | 150Ah | 409.6V | 437kg | ✅
| PE5 | Seal   | 82.56kWh | 150Ah | 550.4V | 580 kg | ✅ 
| PE6 | Seal   | 82.56kWh | 150Ah | 550.4V | 580 kg | ✅ 
| P0B | Dolphin | 43.2kWh | 150Ah | 288V | 310 kg | -
| P07 | T3     | 50.37kWh | 115Ah | 438V | 390 kg | -
| P94 | Dolphin | 44.928kWh | 135Ah | 332.8V | ? | ✅ 
| P99 | ? | 44.928kWh | 135Ah | 320.0V | ? | -
| PC5B | Dolphin mini | 38.8kWh | 135Ah | 288V | ? | ⚠️ (Type B LV connector, contactor close reported on 13.5.0, native charging untested)
| ? | Song Plus | 82.56kWh | 150Ah | 550.4V | 580 kg | ✅ 
| PM6 | Song Plus | 87.04 kWh | 170Ah | 512.0V | 580 kg | ✅
| PM6B|? | 87.04 kWh | 170Ah | 512.0V | 580 kg | ✅
| PR2| Song Plus | 87.04 kWh | 170Ah | 512.0V | 580 kg | ?
| PF9| Song Plus | 87.04 kWh | 170Ah | 512.0V | 580 kg | ?
| PM7 | Seal U | 71.80 kWh | 170Ah | 422.4V | 488-513 kg | ✅ 
| VM7 | Sealion 8 DM-p (AU) | 35.62 kWh | 78.4Ah | 454.4V | 266 kg | ✅ ([DM pack](#dm-phev-packs), Type C LV connector)
| PW4 | Seal 7 | 91.392 kWh | 170Ah | 537.6V | 637 kg | ✅
| VG9 | Shark | 29.58 kWh | 81.1Ah | 364.8V | ? kg | ✅ ([DM pack](#dm-phev-packs), Type B LV connector)

Confirmed working BYD Seal 60kWh battery example sticker:

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-01.png)

!!! note "NOTE"
    If you intend to run two BYD batteries in [parallel](../setup/software/battery_2x.md), make sure they are both the same model!

    With two BYD batteries, the second battery's charge limit can stop the charge before the primary battery finishes, so native charging and balancing may never happen. Support for two batteries is in development.

## Software setup
Select **BYD Atto 3/Seal/Dolphin** under **Battery Protocol**.

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-06.png){ width="599" height="115" }

!!! note "IMPORTANT"
    The battery needs to be on its own CAN channel. It cannot share the same CAN channel as the solar inverter. LilyGo T-2CAN or similar double CAN hardware is recommended!

### DM (PHEV) packs

DM (plug-in hybrid) packs such as the VD6, VG9 and VM7 use the same **BYD Atto 3/Seal/Dolphin** protocol. Battery-Emulator detects a DM pack automatically from the BMS messages, so there is no extra setting.

On a DM pack:

- Contactor control over CAN works as on other BYD packs. Battery-Emulator sends the extra message these packs need before they will close.
- From firmware **13.6.0**, [native charging and balancing](#charging-and-soc-calibration) work on DM packs as on other BYD packs. This has been confirmed on a VG9, including a full charge, termination and balancing. It has not been confirmed on the VD6 or VM7 yet.
- The BMS does not support the [automatic insulation monitor disable](#insulation-monitor-and-native-charging), so Battery-Emulator does not attempt it. An insulation fault on a DM pack has to be cleared at its source, for example by isolating the pack case from earth.
- The VG9 and VM7 needed HV interlock pins 30 and 31 bridged. A floating collision signal input sets **P1A5100**, but this does not stop the contactors closing.

### Example battery install, Atto 3 P48 battery

The extended range nominal 60.48 kWh BYD Atto 3 blade battery pack is 1.2m wide by 2.1m long and 120mm high, weighing 402kg. 
The battery chemistry is LFP (LiFePO4). The battery configuration is 126s1p, estimated capacity of fully charged pack is 126 cells at nominal 3.2V x 150Ah connected in series = 60.48 kWh. Fully charged the pack produces total voltage of 441V max (3.5V/cell) and at 10% SOC, about 403V (3.2V/cell), as measured and monitored by OBD2 CarScanner during charging.

![](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-02.png)
 
Viewed from the front, left is the low voltage connector, central is two refrigerant lines and right is the HV connector, with +ve on RHS.
![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-05.png)

The front connectors end of the battery also includes the contactor block. There is a well-hidden 800V/350A fuse near the positive contactor(coil:12VDC/contactor:250A) on the RHS of the block, along with a mini pre-charge contactor (coil:12VDC/contactor:10A) and a pre-charge resistor, which is underneath the HV connector. There is no Tesla-like pyro fuse that blows when airbags are deployed; the system just opens the contactors.

## Video example
Here is a great video made by "Flying Tools" showcasing how to connect the BYD Atto 3 battery.

[youtube](https://www.youtube.com/watch?v=YBYWBapnnyM)

## Battery specifications

## LV Connector Type A
The connection diagram is derived from reverse engineering the pins. The following pinout is valid for, but not limited to, PE4, PE5, PE6 and P48 battery. It can be identified easily by seeing that there are 4 rows of pins, and three thicker pins on the side.
 
![BYD_Atto_BK51_pinout](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-07.png){ width="489" height="205" }
![BYD_Atto_BK51_wiring](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-08.png){ width="489" height="257" }

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-09.png)

## LV Connector Type B
This connector appears on newer battery types, such as the PA4. [DM (PHEV) packs](#dm-phev-packs) (VD6, VG9, and the Type C VM7 listed here) are supported. Other Type B batteries (PA4, PE2) have not been confirmed working yet. A PC5B has been reported to close its contactors on firmware 13.5.0; native charging has not been tested on it.
Pinout varies between different batteries despite the plug & socket being the same.

*Development ongoing, many details can be found in the Discord*

Firmware **13.2.0** added support for 200-cell packs such as the PA4. From **13.3.0**, Battery-Emulator can also read diagnostics from Type B packs that use a different diagnostic address. The PA4 has not been tested on these versions yet.

| Battery | Plug Image | Wiring Diagram | Pinout |
|---|---|---|---|
| **PA4** | ![PA4 plug](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-10.png){ width="280" } | — | Not yet documented |
| **PC5B** (upside down compared to PA4) | ![PC5B plug](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-11.png){ width="280" } | ![PC5B wiring diagram](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-12.png){ width="280" } | [See below](#pinout-comparison) |
| **VD6** | ![VD6 plug](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-13.png){ width="280" } | ![VD6 wiring diagram](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-14.png){ width="280" } | [See below](#pinout-comparison) |
| **VM7** | ![VM7 plug](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-15.png){ width="280" } | — | Mostly unknown at the moment, derived from in car measurements and comparison to VD6 |
| **VG9** | — | — | [See below](#pinout-comparison), from the BYD Shark 6 circuit diagram manual (connector BK51) |

### Pinout comparison

| Pin | PC5B | VD6 | VM7 | VG9 |
|---|---|---|---|---|
| 1 | — | — | — | — |
| 2 | — | — | — | — |
| 3 | — | — | — | — |
| 4 | Constant 12V power | Constant power supply | Constant 12V | Constant power supply |
| 5 | Ignition 12V power | Power network CAN-H | Power network CAN-H | Energy network CAN-H |
| 6 | — | Power network CAN-L | Power network CAN-L | Energy network CAN-L |
| 7 | — | — | GND (CAN twisted pair shield) | — |
| 8 | Charging Subnet CAN-L | IG3 | ? (maybe IG, based on VD6) | IG3 power supply |
| 9 | — | Vehicle battery GND | GND | GND |
| 10 | Energy Subnet CAN-L | Vehicle battery GND | GND | GND |
| 11 | — | Charging connection signal | ? | Charging connection signal |
| 12 | DC charging pos/neg power supply (12V in) | — | ? | — |
| 13 | HV interlock signal 1 | Collision signal | ? | Collision signal |
| 14 | DC+ temp sensor signal | — | ? | — |
| 15 | Charging Subnet CAN-H | — | — | — |
| 16 | GND | — | — | — |
| 17 | Energy Subnet CAN-H | Charging CAN-H | Charging CAN-H | DC charging CAN-H |
| 18 | HV interlock signal 2 | Charging CAN-L | Charging CAN-L | DC charging CAN-L |
| 19 | — | Temperature test 1+ | ? | Temperature detection point 1+ |
| 20 | DC- temp sensor signal | Temperature test 2+ | ? | Temperature detection point 2+ |
| 21 | DC charging port temp sensor GND | Fast-charging pos/neg contactor GND | — | — |
| 22 | Collision signal | Fast-charging positive contactor 1 | — | — |
| 23 | GND | Fast-charging negative contactor 1 | — | — |
| 24 | DC charging pos contactor control signal | — | — | — |
| 25 | Charging connection confirmation CC | CC contactor burn-detection point | — | — |
| 26 | DC charging aux power supply wakeup A+ | DC charging port voltage status signal CC+ | — | — |
| 27 | — | Temperature detection GND | ? | Temperature detection GND |
| 28 | — | — | — | — |
| 29 | Ignition 12V power | — | — | — |
| 30 | On board charging connection signal | HV interlock input signal 1 | ? (Interlock +?) | HV interlock input signal 1 |
| 31 | DC charging negative contactor control signal | HV interlock output signal 1 | ? (Interlock -?) | HV interlock output signal 1 |
| 32 | DC charging sensor signal | — | — | GND |
| 33 | Charging connection confirmation CC2 | CC contactor burn-detection GND | — | — |

## HV Connectors
High voltage connectors vary a bit between the different BYD variants. Due to this, it is best to try and source the high voltage cable from the same type of vehicle that the battery came from.

## Contactor control over CAN (software — no teardown)

Battery-Emulator can control the battery's original contactors over CAN. On a supported, unlocked pack, there is no need to open the battery or add relays for contactor control. This is available from firmware **10.11.0**.

### Behaviour

- The contactors close automatically when the inverter gives permission and there is no active fault.
- Before opening, Battery-Emulator requests zero power and waits for the current to fall. A normal open request can still proceed after a timeout. If the current does not fall below 2.5 A within 10 seconds, Battery-Emulator skips the [balancing contactor cycle](#cell-balancing) and leaves the battery connected. 
- You can also use **Open Contactors** and **Close Contactors** on the **More Battery Info** page.

### Safety interlocks

Battery-Emulator requests the contactors open when equipment stop is active, the inverter withdraws permission to close, or the system enters a **FAULT** state. This includes communication faults after a loss of battery or inverter CAN messages.

### Notes

- Losing the web UI or VPN connection does not request a shutdown. The battery remains under the control of the equipment-stop, fault and inverter interlocks.
- Firmware **12.5.0** corrects the link voltage reported to the BMS during precharge. Earlier versions could report full pack voltage too early and cause the BMS to store **P1A3400 Pre-charge Failure**. Firmware **12.6.0** refines this: Battery-Emulator waits for the BMS to start precharging, and if the battery has not closed within 15 seconds it stops and reports a contactor mismatch.

## Contactor Block Modification
In the event of the battery being locked, the pre-charge and two contactors can be wired to manually switch on, or preferably to automatically activate via 3 SSRs with the GPIO pins on the Lilygo board (see [Contactor control via GPIO pins](../setup/software/contactor_control_via_gpio_pins.md)).
When accessing the internals of the battery, wear the appropriate safety gloves and follow safe procedures to avoid shorting across HV terminals. To access the contactor block, first remove the top cover, which fortunately is not sealed down; ~ 76 screws and 2 central top bolts require removal. In the pictorial description that follows, details of the full removal of the contactor block is shown, to identify the various parts. With connection points identified, it is now not necessary to remove the block as these 12V connection points are accessible from the top of the block. This current protocol involved connecting 3 circuits individually to the precharge and two contactor relays. This was achieved merely by wiring in extra lines on top of existing wiring connector points. With hindsight, a more effective alternative is included in the discussion below (Unlocking a crashed battery).
[github/juancruz1953](https://github.com/juancruz1953/Images/blob/main/Atto3ContactorBlockRewire.pdf)

## Parts list
Here are some of the part numbers and purchase links, incase your battery came without them:

|  Part |  Product Link | Notes |
| :--------: | :---------: | :---------: |
| LV connector |  [AliExpress](https://a.aliexpress.com/_EugRLIo)   | 19pin 1192800MB 1192800FB BYD
| LV connector Pre-wired  | [aliexpress](https://a.aliexpress.com/_EHMKS3i) | ----
| HV cable | ---- | OEM numbers: 1364774600 & SC2EM215300A or SC2EM-2105300
| HV cable PE5/PE6 | ---- | OEM numbers: EKEA2105300Y / 13568667-00

Example, high voltage cable for P48 Pack # 1364774600

![](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-03.jpg)

Example, high voltage cable for PE5/PE6 Pack # EKEA2105300Y / 13568667-00

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-16.jpg)

### Note on reusing HV cable :zap: 
If you are using the HV cable that came with the battery, and plan to cut off the ends to crimp on new terminals, be aware that the cables contain an outer shield layer. It is very important to properly insulate this, so you do not short high voltage to protective earth accidentally.

When preparing the cable, special attention must be taken the cable's shielding:

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-17.png)

First make sure to leave at least 8mm space:

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-18.png)

Then apply hot glue or other insulation adhesive:

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-19.png)

Final insulation layer applied:

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-20.png)

It is recommended to check your handiwork, by performing an insulation test on the cable after completing the work.

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-21.png)

## Events

Besides the [checks done on every battery](../setup/software/events.md#checks-on-every-battery), this integration raises [events](../setup/software/events.md#byd-atto-3-contactors-and-soc-calibration) of its own, about the [contactor control](#contactor-control-over-can-software-no-teardown) and the [SOC calibration](#charging-and-soc-calibration). It also raises [CAN_CORRUPTED_WARNING](../setup/software/events.md#can_corrupted_warning) when many of its messages fail their checks.

## Reading fault codes (DTCs)

**More Battery Info** has **Read DTC** and **Erase DTC** buttons. Read DTC lists the fault codes stored in the BMS, with a description of each.

Codes that come up often:

| Code | Meaning |
| :--- | :--- |
| P1A0000 | Serious electric leakage (insulation) fault. See [Insulation monitor and native charging](#insulation-monitor-and-native-charging). |
| P1A3400 | Pre-charge failure. Too large capacitance, or HV shorted to ground. Check cable |
| P1AC000 | Collision alarm from the airbag ECU: the pack is crash-locked. See [How do I unlock a crashed battery?](#how-do-i-unlock-a-crashed-battery) |
| P1A5100 | Collision signal fault. Seen on DM packs with the collision input left floating; it does not stop the contactors closing. |
| P1AC400 | Serious cell imbalance. |

The BMS keeps a code marked active until it next restarts, even after the fault has cleared. To see what is failing right now, press **Erase DTC** (it reads the codes again automatically), wait a few minutes, then press **Read DTC**. On a pack out of a car, communication codes for car modules that are not there, such as U014100 and U02A200, come back straight away. This is expected.

## How do I know if I have a crashed & locked battery?

Contactors failing to close does not, by itself, confirm that the battery is crash-locked. Check the startup order, CAN communication, active faults and inverter permission first. The **More Battery Info** page shows the contactor state reported by the BMS.

A BMS SOC reading that stays fixed while the battery is charging or discharging can also be a sign of a locked pack. Use this alongside the other checks rather than treating it as proof on its own. A stored **P1AC000** code (see [Reading fault codes](#reading-fault-codes-dtcs)) is a strong sign that the pack is crash-locked.

## Charging and SOC calibration

From firmware **12.5.0**, Battery-Emulator lets the BYD BMS finish charging itself, as it would in the car. This gives the BMS the full-charge event it needs to recalibrate its own SOC and SOH.

Native charging is **enabled by default**. You can find it on **More Battery Info**, under **Native SOC calibration, charge termination & balancing**.

Once the BMS finishes charging, Battery-Emulator stops requesting charge. With balancing disabled, the contactors stay closed and the battery remains available for discharge. Another charge session is allowed after the battery has been discharged.

The panel shows the charge session state and the highest cell voltage and cell spread recorded at the last native charge termination.

!!! note "Primary battery only"
    Native charging and the automatic balancing contactor cycle are available on the primary battery only. They are not available on the second battery.

### Cell balancing

From firmware **12.5.0**, Battery-Emulator can briefly disconnect the battery after a native full charge to trigger the BMS to start balancing.

To use this, leave native charging enabled and turn on **Balancing enabled** in the same panel. Balancing is **off by default**. **Hold for** sets how long the contactors stay open, with a default of **30 minutes**. Use at least **5 minutes**. A 2-minute hold did not start balancing in testing; 5 minutes and longer have worked every time. Press **Save** after changing the hold time.

During this hold, the battery cannot supply or accept power. Once the hold ends, Battery-Emulator closes the contactors again. The BMS then continues balancing with the contactors closed, whether the battery is charging, discharging or idle; it does not need to remain disconnected for the whole balancing period. The panel shows the hold state and remaining time while the battery is held open.

Testing so far shows that the BMS selects the highest-voltage cells at the moment charging ends (between 5 and 27 cells have been seen) and balances each of them for around **17 hours**, then stops. The next full charge selects the next-highest cells, so an uneven pack works through its cells over several cycles. How far the battery is discharged between charges makes no difference. The open time is what triggers the BMS to start balancing; it is not the total balancing time. No balancing happens while the contactors are open; it starts once they close again.

If the battery will not close again, Battery-Emulator makes a limited number of retries, then leaves it open and reports a contactor mismatch for you to investigate.

!!! note "Off grid"
    With the [Unified firmware](../setup/software/unified_firmware.md) and an inverter that reports running off grid on an [off grid input](../setup/software/inverter_offgrid.md), the battery is all the house has during an outage. With **Keep battery available when inverter goes off grid** on, the default, a full charge during the outage skips the cycle, and the next full charge after it gets one. A hold that is under way when the inverter goes off grid ends at once, and the battery closes again.

### Cell spread at full charge

The panel and the balance timers page show the cell spread (**Delta at Full**) at the moment charging ended. A spread of 300 mV or more here is normal for LFP cells: in the last few percent of a charge, small differences between cells turn into large voltage differences. The same pack measured 7-10 mV mid-charge.

BYD's own imbalance check (code **P1AC400** in the Atto 3 diagnostic manual) measures the spread at 40-60% SOC and flags it above 90 mV. Judge the pack's balance there, not at full charge.

### Full charge with SOC scaling

With **SOC scaling** enabled (for example 20-80%), the inverter sees 100% before the battery is actually full, so the BMS never finishes a native charge. It then never recalibrates its SOC and SOH, and never starts balancing.

**Full charge every** in the same panel fixes this. Enter how many days (1-30) to allow between native full charges and press **Save**. **0** turns it off, which is the default.

Battery-Emulator counts the time since the last native charge termination. Once the set number of days has passed, it raises the top of the SOC scaling window to 100% until the BMS finishes a native charge, then puts your normal window back. The bottom of the window does not change, so the inverter still cannot discharge below your minimum. Any native termination resets the count, including one that happens without the schedule. With **Balancing enabled**, the contactor cycle runs after the termination as normal.

The panel shows one of:

- **Due in Xd Yh**: time left until the window is raised.
- **Window lifted to 100%, waiting for termination**: the next charge will run to full.
- **Needs SOC scaling and native termination**: the setting has no effect until both are on.

Things to be aware of:

- When the window is raised, the SOC the inverter sees drops. With a 20-80% window at 80% real SOC, it goes from 100% to 75%. Inverter or home automation rules that react to SOC may act on this.
- While the window is raised, the [Settings page](../setup/software/webserver_guide.md#rescale-soc) shows **SOC max percentage** as *100.0 (battery override, saved 80.0)*.
- If there is not enough charge to reach full, for example on a cloudy day, the window stays raised and the next charge carries on.
- After the termination, the inverter shows 100% until the real SOC falls back below your maximum. The lower your maximum, the longer this lasts.
- The count is kept in memory only, to avoid regular flash writes, so it starts again from zero whenever Battery-Emulator restarts. If it restarts more often than the set number of days, the window is never raised.
- A maximum set over [MQTT](../setup/software/mqtt.md#set_scalesoc) while the window is raised takes effect once the full charge has ended. A minimum applies immediately.
- Primary battery only, like native charging.

### Checking the balance timers

Open **More Battery Info → Cell Balance Timers**. The page reads the total balancing hours the BMS has recorded for each cell. These are lifetime counters: they show that balancing happened between two readings, not which cells are balancing right now.

- **Read Timers** takes a reading now.
- **Automatic readings** (off by default) takes a reading after each completed charge, so you can see which cells the BMS balanced after each one.
- **By Charge** shows the cells balanced after a chosen charge, **Since Last Read** compares with your previous reading, and **Lifetime** shows the totals.
- The summary shows the number of completed charges, the cell spread at full charge, and how many cells were balanced.
- **Charge history** lists each completed charge, and **Export CSV** saves it.

History is kept in your browser. Battery-Emulator itself keeps the last three charges until it restarts.

### Insulation monitor and native charging

The BMS will refuse a native charge session while it reports an insulation fault. The **Isolation resistance monitor** section on More Battery Info shows the monitor status and controls.

Automatic monitor disable is **on by default**. Firmware **12.5.0** reapplies it when the BMS turns monitoring back on after the contactors open. This also covers the contactor cycle used for balancing. Disabling the monitor does not repair an insulation fault. DM packs do not support disabling the monitor.

On a stationary install, the most common cause of an insulation fault (**P1A0000**) is the pack case being earthed, for example through a metal mounting frame, while the inverter runs its own isolation test. The BMS's monitor is more sensitive than the inverter's and reports the inverter's test as a fault. The BMS then limits discharge to around 20 kW and ends charge sessions early. Keeping the monitor disabled avoids this. Otherwise, isolate the pack case from earth.

Once the fault has been stored, erasing DTCs or restarting Battery-Emulator does not remove the power limit. Switch the battery's 12 V supply off and on again.

If you isolate the case, treat it as live until you have measured it. A floating case has been measured at around 50 V to earth.

<span id="soc-drift-overtime"></span>

## SOC drift and older calibration options

The BMS's reported SOC can drift over time, particularly if it does not get a chance to complete a full charge. With native charging enabled, the BMS can correct its own SOC when it finishes charging.

The older **Artificial SOC auto-calibration** section is greyed out while native charging is enabled, because the BMS is handling calibration itself. If native charging is disabled, Battery-Emulator's older automatic calibration method is still available. Manual SOC and capacity calibration also remains available.

<span id="automatic-soc-calibration"></span>

### Artificial SOC auto-calibration

This method has been available since firmware **10.10.1**. When enabled and not overridden by native charging, Battery-Emulator waits for a settled full charge, then writes a 100% SOC calibration to the BMS using the same procedure as the manual calibration button. The correction persists across reboots.

The following conditions apply to this older method, not to native charging:

- Automatic calibration is enabled.
- The charge taper has reached its final stage, with cells near full and the current limit down to about 1 A.
- The BMS reports that the main contactors are closed.
- Current is between roughly 0.5 A discharge and 3 A charge.
- This condition has held for at least 10 minutes. A brief current excursion of up to 60 seconds is tolerated without resetting the timer.
- SOC is below 100% by more than the configured drift threshold.
- At least one hour has passed since the last calibration.

On **More Battery Info**, use **Enabled** and **Trigger drift** in the **Artificial SOC auto-calibration** panel to configure it. The status rows show which conditions have been met and what it is still waiting for.

### Manual SOC and capacity calibration

Manual calibration has been available on **More Battery Info** since firmware **10.3.0**. In the **Manual SOC & capacity calibration** panel:

1. Set **Target SOC** to the SOC you want to write to the BMS.
2. Check **Target capacity**. This defaults to the capacity read from the BMS, and changing it affects the reported SOH.
3. Press **Calibrate SOC** to write the values.

A native full charge recalibrates the capacity as well as the SOC, so a capacity you write here is replaced by the BMS's own figure at the next native charge termination.

The screenshot below shows the controls in an older firmware version; the labels and layout have since changed.

![Manual SOC calibration controls in an older firmware version](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-22.png){ width="493" height="199" }

## How do I unlock a crashed battery?
There are two methods to try and unlock the battery. The methods are via More Battery Info page (easy), and alternatively via CAN Replay (harder)

!!! info "IMPORTANT"
    To be able to unlock, you need separate control over B+ and IGN pin going towards battery (The two 12V pins on the battery). These need to be powered on/off in a specific sequence.

- On the Type A connector:
    - Pin 4 12v+ BMS
    - Pin 5 12v+ ignition
- On Type B connectors the ignition pin is different: pins 5 and 29 on the PC5B, pin 8 on the VD6 and VG9. Pin 4 is the constant 12V on all of them. See the [pinout comparison](#pinout-comparison).
- Also make sure 12V supply has at least 12.8V and 2A available before starting the unlock procedure

### More Battery Info Unlock
There is a button in the "More Battery Info" page in the webserver, that when pressed will attempt to unlock the crashed battery.

![image](../images/byd-vehicle-atto-3-seal-tang-dolphin-song-and-more-04.png)

### CAN replay
One user reported success by manually sending the CAN log file while the battery 

[resetLockedBYD_v1.txt](https://github.com/user-attachments/files/20038227/resetLockedBYD_v1.txt)

User 1: About the power cycle and how I did it:

- Battery-Emulator compiled with only TEST_FAKE_BATTERY and no inverter selected
- Started with no power to either 12V constant or 12V ignition. I have separate switches for them though.
- So first Battery-Emulator hardware is powered on.
- Then 12V constant switch on, wait a few seconds and ignition on.
- At this point no communication is present on CAN, complete radio silence.
- Run unlock commands, upload resetLockedBYD_v1.txt in the CAN replay page in Battery-Emulator, and transmit it towards the battery
- Once again radio silence.
- Switch off 12V ignition.
- Wait a few seconds and then switch off 12V constant.

User 2 success story:

- I have B+ and the 2 ignition wires on separate switches.
- I turn on B+ first then ignition.
- Software was setup for BYD ATTO 3, v8.13.0
- Then I ran unlock procedure via "More Battery Info" page
- After the unlock I turned off ignition then B+ and the Liligo together then reverse process turning back on.
- Contactors closed after.

