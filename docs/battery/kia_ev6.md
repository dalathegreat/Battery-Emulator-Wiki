---
title: "Kia EV6"
---

!!! info "IMPORTANT"
    The EGMP battery platform cannot communicate over CAN. It is only compatible with CAN FD!

Similar to [E-GMP platform](hyundai_e_gmp_platform_58_2_77_4_kwh.md), see there also for the [events](hyundai_e_gmp_platform_58_2_77_4_kwh.md#events) it raises.
    
## Pinout on battery

![image](../images/kia-ev6-01.png)
![image](../images/kia-ev6-02.png)

![image](../images/kia-ev6-03.png)
![image](../images/kia-ev6-04.png)
![image](../images/kia-ev6-05.png)

## Battery Data (from Kia/Hyundai Service Manual)

![image](../images/kia-ev6-06.png)

## Battery BMU/CMU Info

![image](../images/kia-ev6-07.png)
![image](../images/kia-ev6-08.png)
![image](../images/kia-ev6-09.png)
![image](../images/kia-ev6-10.png)
![image](../images/kia-ev6-11.png)
![Zrzut_ekranu_2025-07-16_111425-1](../images/kia-ev6-12.png)
![Zrzut_ekranu_2025-07-16_111419](../images/kia-ev6-13.png)

## Pin connection

 1,2,12 - 12v / 
 3+14 - shunt / 
 7+8 - resistor / 
 10+11 - can-fd (to MCP board) / 
 13 - 5v / 
 24+25 - shunt / 
 27+28 - resistor / 
 29+30 - resistor / 
 31+32+33 - gnd / 
 
You also need to shunt the 3 interconnect in the 3 HV connectors. You can measure if the shunt is connected correctly with a voltmeter. If closed correctly the shunt should measure 2.5V

