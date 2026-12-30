---
title: "BMW i3 60/94/120AH"
---

# BMW i3 60/94/120AH

## Compatible BMW / Mini batteries

All i3 batteries have the following length/width/height 1660mm x 964mm x 174mm.

- BMW i3 60 Ah, 18.2 kWh, 233kg, 2013+
- BMW i3 94 Ah, 27.2 kWh, 256kg, 2017+
- BMW i3 120 Ah, 37.9 kWh, 273kg 2019+
- Mini Cooper Electric (F56) 94Ah, 32.6kWh 2019+

Mini Cooper on the left, BMW i3 on the right:

![image](../images/bmw-i3-24.jpg)

## Word of caution when buying i3 batteries ⚠️

!!! info "IMPORTANT"
    The BMS (SME) inside the i3 battery will store crash data. If the battery comes from a really hard crash that triggered enough airbags, there is a possibility that the SME has entered a locked state, and will never engage the contactors. The only way to unlock the battery is with an expensive BMW tool called "EoS Tester" that costs 10k€. **Update:** According to a user you can swap the SME board with one from eBay or other places online and it will work with battery emulator, though not with a BMW i3 since it will need to be EoS tested.

<a name="CAUTIONCONTACTORSWELDED"></a>
!!! warning "CAUTION"
    When shutting down a working i3 battery system, no load can be present on the HV circuit. First shut down inverter before shutting off the battery, OR use the PAUSE button in the Webserver to ensure that 0A of current before shutting down the battery. The i3 has extremely sensitive welding detection. If there is over a few A of current during opening of contactors, it will set the "Contactors Welded" state and lock the battery permanently.

The EoS tester can be rented from some places, a great i3 expert is available in CZ, [i3upgrade](https://www.i3upgrade.cz/)
Another alternative when dealing with a locked battery, is to open up the battery and bypass the contactors. Nobody has reported if this works yet (feel free to edit this wiki!), worst case you could also replace the i3 BMS with an [RJXZS](bms/rjxzs_bms.md)

An indicator if the battery is not in lock state is the range indicator of the crashed car. If it displays battery range/percentage, the battery is *probably* not in lock state even if a few airbags have gone off.

Crashed BMW i3 battery being reset with an EoS tester:

[![](../images/bmw-i3-01.png){ width="300" }](../images/bmw-i3-01.png)

## Software configuration
For this battery type, use the option called "BMW i3" under the "Battery Protocol" setting.

![image](../images/bmw-i3-02.png){ width="487" height="90" }

### SOC Havrla (voltage-based SOC)

--8<-- "snippets/small_flash.md"

The SOC reported by the i3 BMS can drift a long way from the real state of charge, especially if the battery is not balanced regularly. SOC Havrla is an alternative SOC that the Battery-Emulator calculates itself from the cell voltages. It is selected with the **SOC Havrla** setting, which is shown on the Settings page when "BMW i3" is the selected battery:

| Mode | What the emulator reports as SOC |
| ---- | -------------------------------- |
| **Disable (use BMS SOC)** | The SOC from the BMS, as before. This is the default. |
| **Auto (use Havrla if >3% difference)** | The BMS SOC, unless SOC Havrla differs from it by more than 3 percentage points. Then SOC Havrla is used. |
| **Enable (always use Havrla)** | Always SOC Havrla. |

How it is calculated:

- Above an average cell voltage of 3.8 V the highest cell voltage is used, below it the lowest. A full pack is then judged by its highest cell, and an empty pack by its lowest.
- The cell voltage is corrected for the voltage drop over the pack's internal resistance at the present current. Charging raises the measured voltage, so the correction is subtracted while charging and added while discharging. Over the last 0.5 % near empty and near full the correction is faded out.
- The emulator estimates the internal resistance itself. When the current steps by at least 1 A, it compares the voltage before the step with the voltage 1 s after it, and then waits 5 s before the next measurement. Results outside 5-500 mΩ are ignored. The estimate starts at 80 mΩ and every measurement only moves it a little, so it settles over many load changes.
- The corrected voltage is looked up in a voltage/SOC table for the detected pack size (60, 94 or 120 Ah).
- Smoothing: when the result is within 5 percentage points of the SOC shown, the shown SOC moves at most 1 % per minute. It does not move against the current, so it does not rise while discharging or fall while charging (above 1 A). Bigger differences, for example right after start-up, are followed faster.

When the setting is on **Auto** or **Enable**, the SOC is sent to the inverter in whole percent, with 1 % hysteresis so it does not flip between two values. For example, 100 % is only shown once SOC Havrla reaches 100.00 %, and it stays at 100 % until SOC Havrla has dropped to 99.00 %.

The internal resistance estimate and SOC Havrla are shown on the **More Battery Info** page as "Internal resistance" and "SOC Havrla". Even with the setting on Disable, you can compare them with the BMS SOC there before you switch modes.

#### Charge and discharge limits near full and empty

The emulator adds charge and discharge current limits of its own close to full and close to empty. They can only lower the limits that the BMS sends, never raise them. A limit is tightened right away, but it is only released again by 1 A per minute (2 A per minute for discharge on the 120 Ah pack).

| Pack | Charge limit (highest cell) | Discharge limit (lowest cell) |
| ---- | --------------------------- | ----------------------------- |
| 60 Ah | 15 A at the 97 % cell voltage, down to the end-of-charge power at 99.8 % | 30 A at the 12 % cell voltage, down to 1 A at 10 % |
| 94 Ah | 25 A at the 97.5 % cell voltage, down to the end-of-charge power at 99.8 % | 30 A at the 11 % cell voltage, down to 5 A at 9 % |
| 120 Ah | 30 A at the 98 % cell voltage, down to the end-of-charge power at 99.8 % | 30 A at the 11 % cell voltage, down to 1 A at 5 % |

- The charge limit from the highest cell voltage works in every SOC Havrla mode, **Disable** included, so it still limits the end of charging when the BMS SOC drifts. The discharge limit only works on **Auto** or **Enable**.
- The cell voltages are taken from the voltage/SOC table of the detected pack. For a 60 Ah pack, for example, the charge current is limited from a highest cell of 4.068 V and is down to the end-of-charge power at 4.083 V. Charging then stays at that power until the pack is full, which gives a short settling phase before balancing.
- If the [Max charge current](../setup/software/webserver_guide.md#battery-chargedischarge-limit) set on the Settings page is higher than the start current in the table, the charge limit starts from the Max charge current instead. The ramp keeps its slope and its end and starts at a lower cell voltage, so the limit falls smoothly from the Max charge current rather than jumping down to the start current in the table.
- On **Auto** or **Enable**, charging is also limited from 30 A at 98.0 % SOC Havrla down to 1 A at 99.8 %, on all pack sizes, and then held at 1 A.

Two settings, shown on the Settings page under **SOC Havrla** when "BMW i3" is the selected battery, adjust the end of the charge limit:

| Setting | Default | What it does |
| ------- | ------- | ------------ |
| **End-of-charge power, watt** | 400 W | The charge power the highest cell voltage ramp ends at, and holds until the pack is full. 400 W is about 1 A, the fixed end current before this setting existed. 100-5000 W can be set. The power is turned into a current at the present pack voltage, and kept between 0.1 A and just below the start current in the table. On **Auto** or **Enable**, the SOC Havrla based limit still brings charging down to 1 A from 99.8 %. |
| **Charge ramp shift, mV** | 0 mV | Moves the whole highest cell voltage ramp, its start and its end, up by this many millivolts, so full power is kept a little longer. 0-10 mV can be set. The end of the ramp is never moved above the max cell voltage of the pack (4.110 V, 4.150 V and 4.210 V for 60, 94 and 120 Ah) minus 10 mV, so the shift is at most 8 mV on the 120 Ah pack, and has no effect on the 94 Ah pack, where the ramp already ends there. |

On the small flash boards none of this is done: the BMS SOC and the power limits of the BMS are always used.

### Diagnostic Trouble Codes (DTC)

--8<-- "snippets/small_flash.md"

The **Read DTC** button on the **More Battery Info** page reads the fault codes from the BMS (SME) that are active now or confirmed. They are shown in the DTC table with a description, when the code is known. **Erase DTC** erases the fault codes in the battery, and then reads them again after 2 s, so the table shows what is left.

Once after startup the emulator also reads the DTCs, only to look for 21F0A3, the SME crash flag. If it is set, the battery status starts with a red warning: "SME crash flag active (DTC 21F0A3): the high voltage battery stays disabled until the flag is cleared". See "Word of caution when buying i3 batteries" at the top of this page for what this means.

### Balancing panel

--8<-- "snippets/small_flash.md"

Offline balancing gives no feedback while it runs. The **Balancing** panel above the balancing button on the **More Battery Info** page shows what the battery has logged about it:

| Line | What it shows |
| ---- | ------------- |
| **Cell delta now** | The difference between the highest and the lowest cell voltage. |
| **Last balancing session** | The result of the last offline balancing since the emulator started. See below. |
| **Balancing status** | The balancing status the battery reports. |
| **Last balancing durations** | How long the battery balanced the last 5 times it logged a balancing, newest first. |
| **Balancings in pack life** | How many balancings the battery has logged in its life. |
| **Max SOC delta last 5 trips** | The largest SOC difference the battery logged for each of the last 5 trips, newest first. |

The last three lines are read from the battery after startup and after an offline balancing is stopped. When the balancing is stopped, **Last balancing session** shows:

- **successful, balanced 24 min / 4 mV** when the battery logged a new balancing. The time is how long it balanced, and the mV is how much the cell delta fell.
- **not recorded by the battery, cell delta 12 → 8 mV** when it did not. The battery does not log every balancing: a 4 hour offline balancing on a test pack left no record, while the cell delta fell. The cell delta before and after is then shown, when it fell.
- **checking...** until the history has been read again after the stop.

On a test pack the battery rested about 14 minutes after it went to sleep before it started balancing, so a short session may not balance at all. The result is kept until the emulator restarts.

### SOC calibration

--8<-- "snippets/small_flash.md"

After a power cut, the SOC from the BMS (SME) can end up far from the real state of charge. For example, it can show 0 % on a pack whose cell voltages say it is at about 60 %. The **SOC Calibration** button on the **More Battery Info** page asks the SME to set its SOC again from the cell rest voltage.

Use it only when the SOC clearly does not match the cell voltages. It is not meant for differences of a few percent.

When the button is pressed, the emulator:

1. Sets the charge and discharge power to 0 W, and waits until the current is below 1 A (at most 10 s).
2. Opens the contactors, and waits until the SME reports them open (at most 30 s).
3. Waits 5 s for the cell voltages to settle, reads the SOC and sends the recalibration request to the SME.
4. Waits 30 s for the SME to recalibrate, and reads the SOC again. Then the contactors may close again.

The whole calibration takes about a minute. The **SOC calibration** card shows the progress and the result, with the SOC before and after, for example `done: 2.0 % → 95.5 %`. The SOC shown is the dash SOC, the BMS SOC that the emulator uses. The calibration cannot be started while a balancing is active.

!!! tip "TIP"
    For the best result, let the battery rest without charging or discharging for a while before you press the button. The cell voltage is not accurate right after high power.

## Connection diagram

### High voltage connector
Right beside the HV connector there is a plug with 2 small pins, these need to be bridged either with the original plug, or shorted with a jumper for the battery to be able to turn on (Interlock detection)

[![](../images/bmw-i3-03.png){ width="300" }](../images/bmw-i3-03.png)

![image](../images/bmw-i3-04.png){ width="550" height="726" }

### High voltage connector (E196*1B)
* Pin 1 = HV+
* Pin 2 = HV-
The HV connector has + and - marked on it.

#### HVIL part of high voltage connector (E196*01B)
* Pin 1 HVIL (loop to 2)
* Pin 2 HVIL (loop to 1)
Can also be bridged with jumper wires.

!!! tip "TIP"
    Check out our [High Voltage wiring](../setup/hardware/wiring_tips_hv.md) page with examples on how to make the connections safely.

### Low voltage connector (A191*1B)
The LV connector is located on the back of the battery pack, next to the A/C cooling port. A/C connector is not required for operation.

[![](../images/bmw-i3-14.png){ width="300" }](../images/bmw-i3-14.png)

It has the following pinout:

[![](../images/bmw-i3-15.png){ width="500" }](../images/bmw-i3-15.png)

Connect the wiring as follow:

* Pin 1 30C - Connect to 12V, 10A fuse optional
* Pin 9 15WUP-Signal (Green/GreenRed) - Connect to 12V, 5A fuse optional. Control this pin with ASR-10DD relay or a Pololu Power Switch controlled by the WUP GPIO pin of your board (see the list below).
* Pin 7 (Red) - Connect to 12V, 5A fuse optional
* Pin 2 Ground (BrownBlack) - Connect to Ground
* Pin 4 CAN-H (WhiteYellow) - Connect to CAN-H on the board - twist with CAN-L cable and put a 120Ω resistor across to CAN-L.
* PIN 10 CAN-L (WhiteBlue) - Connect to CAN-L on the board
* Pin 6 I_LOCK (BlueRed) (connect to Pin 12 with a 33Ω resistor in between)
* Pin 12 I_LOCK (BlueRed) (connect to Pin 6 with a 33Ω resistor in between)
* Pin 3 Refrigerant valve (NOT USED)
* Pin 8 Refrigerant valve (NOT USED)

#### 15WUP-Signal

The GPIO that controls the WUP signal depends on your BE hardware:

- LilyGo T-CAN485: GPIO 25 (For double bat GPIO 32 is used for secondary BMW i3 battery)
- Stark CMR: GPIO 25 (For double bat GPIO 32 is used for secondary BMW i3 battery)
- LilyGo T-2CAN: GPIO 40 (For double bat GPIO 38 is used for secondary BMW i3 battery) 
-Since a recent update WUP has been moved to GPIO 1! This requires you to buy qwic wires or jst sh 1.0. These can be found on Amazon or AliExpress with a few cm or wire crimped to them.

The wakeup signal needs to be actuated by the Battery-Emulator, and as soon as messages start to come through from the battery we reply. This ensures a reliable startup. Same goes for rebooting/shutting down the battery. The Battery-Emulator sets WUP to low incase we need to command the BMS off.

Since the board has 3.3V logic on the GPIO pins, we need to use a solid state relay in order to boost the 3.3V -> 12V. Example connection using 1x ASR-10DD solid state relay:

!!! warning "CAUTION"
    To avoid [welded contacts](#CAUTIONCONTACTORSWELDED) Ensure you have a 12V backup system to avoid unwanted contact closings under load in case of a blackout.

[![](../images/bmw-i3-16.png){ width="700" }](../images/bmw-i3-16.png)

!!! tip "TIP"
    Check out our [Low Voltage wiring](../setup/hardware/wiring_tips_lv.md) page on how to make the connections in practice.

#### Example wiring diagram
Below an example wiring diagram:

[![](../images/bmw-i3-17.png){ width="700" }](../images/bmw-i3-17.png)

##### Stark Box + i3 battery + Fronius Gen24
![image](../images/bmw-i3-18.png)

##### Stark Box + 2x i3 battery + Fronius Gen24
![image](../images/bmw-i3-19.png)

##### SMA Sunny Tripower to Liligo and BMW i3
[![SMA i3](../images/sma-06.png){ width="700" }](../images/sma-06.png)

## Parts list

* BMW i3 battery
   * 60Ah
       * 61252353679 / 140116 / 7625051 / ​2353644 / ​728838
   * 94Ah
       * 61252412020 / 72883817 / 8647909 / 14191812
   * 120Ah
       * 2412116 / 2412117 / 7933745 / 7933746 / 7933747
* BMW HV cable
       * 61129346573
       * 61126809274
       * 761978102
* BMW CAN Connector
       * 61139165781 (also known as 9165781).
       * Note: equivalent part from Kostal is # 9411204.
       * [Pigtail, easy: Link to Aliexpress](https://a.aliexpress.com/_EIWvMyk)
       * [Pin your own: Link to Alibaba, You can order a sample instead of multiple connectors](https://www.alibaba.com/product-detail/12-Pin-9165781-01-76616-9_1601400196256.html)
           * This includes MQS bushing contacts, no wires attached
       * Search suggestion "12 Pin 9165781-01/76616-9"
* HV Capacitor 470µF or higher and more than 500V.
       * Consider a capacitor with screw connection to avoid the need of soldering iron
* 33Ω resistor, ¼ watt or similar is fine.
* 12V power supply (When Grid-backup is not available)
       * with UPS to avoid [welded contacts](#CAUTIONCONTACTORSWELDED))
           * E.G: a [power supply with UPS function](../setup/software/power_supply_monitoring.md) with a 12v 1.2ah battery
* BMW HVIL bridge (can be use a piece of copper wire)
       * 12527630408
* 8x BMW Bushing contact MQS with cable for CAN connector (optional)
       * 61130030859 / 61130005197 (they are all the same color though, recommend to mark them)
       * Or get a free wiring harness from your scrap dealer and reuse the cables


### Note on capacitor
Capacitors are high voltage, so they need to be inside an IP enclosure to prevent anyone from touching or water getting onto it and shorting it out. Most either mount the capacitor next to the battery, or next to the inverter, at either end of the HV bus. The most popular solution is to install fuses and the capacitor right at the start where HV comes out of the battery, sort of an add-on box that gets mounted on the original HV cable coming out of the battery. This is also a good place to step down the batteries thick DC cabling (35mm² in case of the i3), down to a more manageable 10mm². Check out our [High Voltage wiring](../setup/hardware/wiring_tips_hv.md) page with examples on how to make the connections safely.

Example of capacitor integrated at point where wire gauge is reduced, inside exclosure:

[![](../images/bmw-i3-21.png){ width="300" }](../images/bmw-i3-21.png)

### Note on Balancing :b: 
The BMW i3 battery needs periodic cell-balancing to be able to operate at full capacity. To start this balancing procedure, charge the battery to 100%, and go to the "More Battery Info" page on the Webserver. There is a button called "Start balancing". When balancing is started via this page, the battery will power off the wakeup(WUP) pin towards the battery, stop CAN communication, and the battery can then start to balance, just as it would in a car.

Perform this balancing as often as necessary to keep cell mV delta low. Failure to balance will longterm lead to much capacity being unavailable due to voltage diff, along with wildly incorrect SOC% readings.

## Important info when used with BYD CAN inverter
!!! note "NOTE"
    If you intend on using BYD-CAN with the BMW i3, the battery needs to be on a separate CAN bus. The BMW i3 is using the same CAN IDs as BYD do, so if you try to run them both on the same bus the IDs will collide and values get interpreted wrong.

## Events

Besides the [checks done on every battery](../setup/software/events.md#checks-on-every-battery), this integration raises these [events](../setup/software/events.md):

- [HVIL_FAILURE](../setup/software/events.md#hvil_failure) when the battery reports its HVIL open, see [HVIL part of high voltage connector](#hvil-part-of-high-voltage-connector-e19601b).
- [CONTACTOR_WELDED](../setup/software/events.md#contactor_welded) when the battery reports a fault of its contactors.
- [CONTACTOR_WATCHDOG_ACTIVE](../setup/software/events.md#contactor_watchdog_active) and [CONTACTOR_WATCHDOG_FAILED](../setup/software/events.md#contactor_watchdog_failed) when the battery does not engage its contactors after a close command, and Battery Emulator tries to recover it.
- [BALANCING_START](../setup/software/events.md#balancing_start) and [BALANCING_END](../setup/software/events.md#balancing_end) around the [balancing procedure](#note-on-balancing).
- [CAN_CORRUPTED_WARNING](../setup/software/events.md#can_corrupted_warning) when many of its messages fail their checks.

## Troubleshooting tips

| Problem | Suggested fix |
| :-----: | :---: |
| Contactors not closing | Check that the capacitor is seated between HV+ and HV-. Check that negative and positive are not accidentally shorted together. Worst case scenario HV fuse inside battery is blown and requires replacing |
| Event [HVIL_FAILURE](../setup/software/events.md#hvil_failure) "Battery interlock loop broken. Check that high voltage / low voltage connectors are seated"  | Check that both interlocks are OK. 1. The High Voltage needs to have the two small HVIL wires joined together near the orange connector. 2. The Low Voltage connector also needs to have pin 6 and 12 connected via a 33 Ohm resistor. If you are doing the pins yourself, make sure they are seated all the way. |

## Example completed setup
Fronius Gen24 with 2x BMW i3 batteries in [double battery mode](../setup/software/battery_2x.md)

[![](../images/bmw-i3-22.png){ width="300" }](../images/bmw-i3-22.png)

i3 94Ah with Sofar inverter

[![](../images/bmw-i3-23.png){ width="300" }](../images/bmw-i3-23.png)
