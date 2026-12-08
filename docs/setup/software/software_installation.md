---
title: "Software installation"
---

## Installing for the first time

Follow these instructions if you have a compatible device that doesn't yet have Battery emulator installed.

### Flashing over USB with the web installer

The easiest way to install Battery Emulator is via the Web Installer, using a compatible browser (Firefox/Chrome/Edge).

The [BE-Web-Installer](../installer.md) writes the firmware and your board's configuration file in a single step, so the board starts with all its hardware in use right away.

1. Connect the board to the computer with a USB cable. Some boards only take a new firmware with their BOOT button held down: hold it while plugging in, and release it once flashing has started.
2. Open the BE-Web-Installer and choose a release.
3. Choose your board to flash a dedicated binary image, or choose the image **UnifiedESP32-S3_16M (for any ESP32-S3 board)** - in that case a **Choose a board configuration** selector appears below it.
4. (optional) Choose your board configuration for the [Unified firmware](unified_firmware.md). The list shows the [compatible boards](unified_firmware.md#compatible-boards) as they were at that release, those with the flash size the image is built for, by name and pin layout. The other choices, which work either way, are:
    - **None, configure later in the web UI** flashes the firmware alone. The board then starts in minimal mode, and you upload a configuration on its [Hardware configuration page](unified_firmware.md#the-hardware-configuration-page).
    - **Custom configuration file from disk...** flashes a file of your own, such as one adapted from a compatible board. The installer briefly checks that it is a valid configuration file. The board checks it in full when it starts, and lists what it finds on the Hardware configuration page.
5. Press **Connect**, select the board's serial port, and install. Select **Erase device** when asked, for a clean start: it clears every setting stored on the board, the Wi-Fi credentials included. Without erasing, the settings are kept, and so is a configuration stored by an earlier installation - unless you chose a new one in step 4, which always replaces it.
6. When flashing is done, the board starts with the configuration you chose. Connect it to your network as the installer describes; the Hardware configuration page then shows the configuration in use.

### Flashing over USB from a terminal

If you are unable to use the Web Installer, you can download and flash a factory image yourself.

1. Find and download the appropriate image (filename containing `factory`) for your device from [BE-Web-Installer](https://github.com/dalathegreat/BE-Web-Installer/tree/main/images)
2. Open up a terminal and `cd` to the folder you downloaded the factory image to.
3. Plug in your device over USB and run `esptool` to flash the factory image. This will involve installing `esptool` first.

  - If you have Python3 and `pip` available:
    ```sh
    pip install esptool
    esptool write-flash -e 0 BE_v13.7.0_LilygoT-2CAN.factory.bin 
    ```
  - Or by installing `uv` (see [astral](https://docs.astral.sh/uv/getting-started/installation/)) and using that:
    ```sh
    uv tool run --from=esptool esptool write-flash -e 0 BE_v13.7.0_LilygoT-2CAN.factory.bin factory
    ```
    (change the filename above to match the file you downloaded).
4. Reset or unplug/replug the device so that it starts up.
5. Connect to the `BatteryEmulator` WiFi SSID, password 123456789
6. Go to [192.168.4.1](http://192.168.4.1) and configure the device (connecting it to your own WiFi, and/or changing the AP WiFi password).

!!! note "Unified firmware"
    Flash the `UnifiedESP32-S3_16M.factory.bin` image as described above. This writes the firmware only, and the `-e` option used there erases the board first, so it starts in [minimal mode](unified_firmware.md#minimal-mode). Upload your board's configuration file on the [Hardware configuration page](unified_firmware.md#the-hardware-configuration-page), and the board reboots with all its hardware in use.

# Upgrading

Here we assume you already have Battery emulator running on your device with access to the web interface. 

1. Download the appropriate **update** image (filename containing `ota`) for your hardware from [release assets](https://github.com/dalathegreat/Battery-Emulator/releases)
2. Navigate to Battery emulator's OTA update page.
3. Select the update image file you downloaded.
4. OTA update page should update the firmware and reboot the device.

Any settings you have saved will be preserved.
