---
title: "SSD1306 Display"
---

## Hardwired screem

Battery Eulator supports a 128x64 SSD1306/SSD1309-compatible I2C OLED display attached to the [compatible boards](../../hardware/), that will display battery status, events and WiFi info:

![Status](https://raw.githubusercontent.com/matvey83/BYD-Battery-Emulator-For-Gen24/pr-assets/oled_display_modes_v2/status.png)

You need two free GPIO pins that will expose an I2C bus for the screen, a GND and a 3.3V power source from the board.

!!! note "OLED burn-in"
    The display is operational 24/7. That will drastically reduce the lifespan of the active OLED pixels, which will degrade over time, making the picture inconsistently bright. You may want to prevent this by adding a switch to the display's 3.3V power input, to turn it on only when you need it.

### Screen types 

The screens are available in several sizes. Some are monochrome, others are two-tone (each pixel can only show one color, but different regions are different colors). 

|  Product |  Purchase Link |
| :--------: | :---------: |
| Display |  [0.96 inch](https://a.aliexpress.com/_EInVnDS)   |
| Display |  [1.54 inch](https://www.aliexpress.com/item/1005009313931934.html) |
| Display |  [2.42 inch](https://a.aliexpress.com/_EIVtGmY)   |

### Example connection

On Lilygo T-2CAN, using the second QWIIC connector, you have SDA as GPIO1 and SCL as GPIO2:

<img alt="image" src="https://github.com/user-attachments/assets/49c7223d-9697-4668-aa17-b516a4b594ed" />

|  Product |  Purchase Link |
| :--------: | :---------: |
| QWIIC 4pin |  [Aliexpress](https://a.aliexpress.com/_EugpEKC)   |

The same 4-pin SH-1.0mm 'QWIIC' cable from LilyGo can be used, also available from AliExpress. Pay close attention to the pin connections, since the color code is not consistent between cables.

![image](https://github.com/user-attachments/assets/81e2a575-3e7e-4eb6-8b55-5f4b32c618cf)
