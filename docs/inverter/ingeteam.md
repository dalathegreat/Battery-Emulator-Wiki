---
title: "Ingeteam"
---

## Compatible Ingeteam inverters

* Ingeteam STORAGE 1Play TL M (3-6 kW)

## Communication wiring

The Ingeteam inverter works via CAN. With most batteries, a board with a single CAN channel, such as the LilyGo T-CAN485, can have both a CAN battery and a CAN inverter connected on the same pins. When the board is used with two CAN devices at the same time that have termination resistors in all ends, the terminating resistor needs to be removed from the board. Please measure CAN termination if you have issues. This is explained in [CAN-troubleshooting](../setup/can_related/can_wiring_practices_and_troubleshooting.md)

--8<-- "snippets/separate_can_batteries.md"

!!! danger "Attention" 
    Always check the termination resistance of the system! That way you know if resistor needs to be removed or not.

    Grounding is extremely important. Make sure the battery case is connected to protective earth, and the shield part of the twisted pair CAN is connected to PE also! Failing to do this will result in CAN errors.

## Which protocol to use
For this inverter type, use the option called "BYD HVS/HVM over CAN" under the "Inverter Protocol" setting.

![image](../images/afore-01.png){ width="484" height="68" }

## Installation examples
A completed integration using LEAF battery and an Ingeteam inverter:
![bild](../images/ingeteam-01.png)

