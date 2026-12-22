---
title: "Sofar"
---

## Compatible Sofar inverters

* HYD 5KTL
* HYD 6KTL
* HYD 8KTL
* HYD 10KTL
* HYD 15KTL
* HYD 20KTL

The inverters started out development with using "Pylontech HV over CAN", but you can also use the new [SOFAR_CAN](sofar.md#sofar-can) if you have multiple batteries. At the moment it is recommended to use Sofar CAN!

## Communication wiring
The Sofar inverter works via CAN. With most batteries, you can have both a CAN battery and a CAN inverter connected on the same pins (when using Pylon protoocl). When the board is used with two CAN devices at the same time that have termination resistors in all ends, the terminating resistor needs to be removed from the board. Please measure CAN termination if you have issues. This is explained in [CAN-troubleshooting](../setup/can_related/can_wiring_practices_and_troubleshooting.md)

--8<-- "snippets/separate_can_batteries.md"

Note, if you use Sofar CAN protocol instead, the inverter will need to be on a dedicated CAN channel!

--8<-- "snippets/grounding_termination.md"

## Which protocol to use
For this inverter type, use the option called "Sofar BMS (extended) via CAN" under the "Inverter Protocol" setting.

![image](../images/sofar-03.png)

!!! info "IMPORTANT"
    If you try to use Pylon: The Pylon protocol is very versatile. By default we emulate a 4x96V Force H2 battery. Not all inverters like this setup, so please adjust the configuration if needed.

Note also that Sofar inverters need to have some special flags set in the Pylon. Send Group: 1 , Inverter Byteorder :heavy_check_mark: and 30k offset :heavy_check_mark:

![image](../images/sofar-04.png)

Due to this, it is better to use Sofar CAN instead! But Pylon is viable if you want the inverter/battery to be able to share the CAN channel.

## Inverter Wiring
Connect HV cables to battery terminals using OEM connectors. Highly advised to add ~32A DC fuse between.

!!! warning "CAUTION"
    Standard Staubli connectors don't fit SOFAR BAT ports, make sure to acquire proprietary SOFAR connectors.
    ![image](../images/sofar-05.png)

![bild](../images/sofar-01.png)

Connect CAN-H and CAN-L from the Battery-Emulator hardware to socket no.8.
CAN-H  -  PIN 7
CAN-L  -  PIN 8

![bild](../images/sofar-02.png)

## Inverter Configuration
In "Advanced Settings/Battery Parameters" choose `Pylontech` as battery type and set `01` as battery address (00 is default), save your settings. Check all fuses and everything else twice, then turn on the Battery-Emulator hardware, and voila!

### Sofar CAN
If you use Sofar CAN, select the "General" option

![image](../images/sofar-06.png)

## Sofar CAN
This inverter can also use the dedicated "Sofar BMS (extended) via CAN" protocol. The bonus of this protocol, is that it is compatible with multiple batteries, using separate IDs for each battery. 

In "Advanced Settings/Battery Parameters" choose `GENERAL` as battery type and set address accordingly to address set in Battery Emulator.
To run two separate batteries on two different DC terminals first you have to enable `BAT 1` and `BAT 2` in Input channel setting. Then, when setting parameters for each batteries use two different address for `BAT 1` and `BAT 2`. 

On the battery emulator side, have one battery configured as 0, and the next 1, etc. **You will need multiple Battery-Emulator hardwares with 2 CAN ports** to use this feature, one per battery.

( remember the inverter itself has also an address on the CAN bus , default 01. )

!!! note "NOTE"
    The Sofar inverter sends only now and then on CAN, so this protocol keeps the communication watchdog fed by itself. As a result Battery Emulator reports the inverter [detected](../setup/software/events.md#can_inverter_detected) right after boot, and never [missing](../setup/software/events.md#can_inverter_missing), whether it is connected or not.

![image](../images/sofar-03.png)

![image](../images/sofar-08.png){ width="933" height="697" }

See the attached .zip file for more info on this protocol
[SofarDocuments.zip](https://github.com/dalathegreat/BYD-Battery-Emulator-For-Gen24/files/13260240/SofarDocuments.zip)
