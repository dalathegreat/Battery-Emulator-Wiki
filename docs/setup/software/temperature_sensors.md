---
title: "Temperature sensors"
---

Battery Emulator can read Analog Devices / Maxim Integrated / Dallas Semiconductor manufactured DS18B20, DS18S20 and DS1822 temperature sensors, for temperatures the battery can't report: the air in the battery environment, the enclosure surface, in the fuse box, the inverter, the room, etc. These are digital sensors on a **1-Wire bus**: you can connect up to 24 of them in parallel to a single GPIO on the board. Every sensor has an address of its own, fixed at the factory, that tells it from the others. The sensor is available in either TO-92 form factor or in a waterproof probe.

![DS18B20](../../images/temperature-sensors-02.png)

The temperatures show on the main page, and are sent over MQTT, to Home Assistant and to ESPNow receivers. A sensor can also give the inverter a temperature that [batteries don't report](#temperature-source).

!!! note "Unified firmware only"
    The bus and the sensors are ports of the board configuration file, [`one_wire`](unified_firmware.md#one_wire) and [`dallas_temp`](unified_firmware.md#dallas_temp), so this works with the [Unified firmware](unified_firmware.md) only.

## Where the temperatures show

On the [main page](webserver_guide.md#system-status), they are listed below the **Power status**, a line for each sensor under the name you give it, such as **Fuse box: 23.4 °C**. A sensor that gives no reading shows **Unknown**.

When these are enabled, the temperatures are also sent to:

| | What is sent | While there is no reading |
|---|---|---|
| [MQTT](mqtt.md#published-data) | The key `dallas_temp_<id>` on `.../info`, in °C, where `<id>` is the `id` of the sensor's port | The key is left out |
| [Home Assistant](mqtt.md#temperature-sensor-discovery), with autodiscovery | A temperature sensor with the name of the port. The default entity ID is `sensor.<hostname>_temp_<id>`, for example `sensor.battery_emulator_a1b2_temp_rack_top` | *Unknown* |
| [ESPNow](espnow.md#external-temperature-sensors-temperature) | A `TEMPERATURE` frame for each sensor every 5 seconds, with its id, name, address and temperature | The temperature is left out |

## Wiring

![Wiring DS18B20 temperature sensors to a Battery Emulator board](../../images/temperature-sensors-01.svg)

The DS18S20 and the DS1822 have the same pins as the DS18B20 in the drawing.

1. **VDD** of every sensor to a 3.3 V output of the board, and **GND** to GND.
2. **DQ**, the data pin, of every sensor to the same free GPIO.
3. A **4.7 kΩ resistor** between the data line and 3.3 V, one for the whole bus. Sensor modules on a small circuit board usually have it fitted.

!!! warning "Keep the sensors away from high voltage"
    The sensors are wired straight to the board, and neither the metal tube of a probe nor a layer of tape insulates against the voltage of the battery. Never attach a sensor to a busbar, a cell or a terminal of a contactor. Measure the air, a housing or a grounded heatsink instead.

- **Which GPIO**: any one that is free. Avoid IO45 and IO46: the resistor holds the pin high at reset, which on these two changes how the board starts. With IO45 high it may not start at all.
- **All three wires are needed.** Two-wire operation, with the sensor powered through the data line (*parasite power*), is not supported.
- **Long cables and many sensors**: run the three wires from one sensor to the next, rather than a cable to each sensor from the board. Beyond some 10 m of cable in all, or with more than a dozen sensors on the bus, use a lower resistor, such as 2.2 kΩ.

## Supported sensor types

| Sensor type | Accuracy between -10 and +85 °C |
|---|---|
| DS18B20 | ±0.5 °C |
| DS18S20 | ±0.5 °C |
| DS1822 | ±2 °C |

They are wired and set up in the same way, and may share a bus: Battery Emulator tells them apart by their address.

## Configuration

Both ports go into the `ports` list of the [configuration file](unified_firmware.md#the-configuration-file), which is uploaded on the [Hardware configuration page](unified_firmware.md#the-hardware-configuration-page).

### Finding the addresses

A single sensor on the bus needs no address: it's detected automatically. Where several share a bus, the port of each has to give its address, which Battery Emulator lists in the log at boot:

1. Add the bus to the configuration file, without any sensors yet, with the GPIO you wired:

    ```json
    {
      "type": "one_wire",
      "id": "one_wire_1",
      "name": "1-Wire bus",
      "enabled": true,
      "gpio": {
        "pin": 4
      }
    }
    ```

2. On the Settings page, tick **General logging via Webserver** under [Debug options](webserver_guide.md#debug-options) and save, so the log is on from the next boot.
3. Upload the file. Once the board has rebooted, look for the bus in the [log](webserver_guide.md#log):

    ```
    1-Wire bus one_wire_1 on IO4: 2 device(s) found
    1-Wire bus one_wire_1: 0x2200000b5a41c728 (DS18B20)
    1-Wire bus one_wire_1: 0x47000001c3a59e28 (DS18B20)
    ```

!!! tip "Which one is which?"
    Set up all of them, warm one in your hand, and see whose temperature rises on the main page. Then correct the names in the file if needed.

### Adding the sensors

Each sensor gets a port of its own that names the bus:

```json
{
  "type": "one_wire",
  "id": "one_wire_1",
  "name": "1-Wire bus",
  "enabled": true,
  "gpio": {
    "pin": 4
  }
},
{
  "type": "dallas_temp",
  "id": "battery_connector",
  "name": "Battery connector",
  "enabled": true,
  "one_wire_id": "one_wire_1",
  "address": "0x2200000b5a41c728"
},
{
  "type": "dallas_temp",
  "id": "fuse_box",
  "name": "Fuse box",
  "enabled": true,
  "one_wire_id": "one_wire_1",
  "address": "0x47000001c3a59e28",
  "resolution": 10,
  "update_interval": 30
}
```

- **`name`** is what the temperature is shown under: up to 32 characters, and you can change it as you like. **`id`** is what MQTT, Home Assistant, ESPNow receivers and the [settings](#temperature-source) know the sensor by, so it should stay the same.
- **`resolution`** is optional: 9, 10, 11 or 12 bits, for readings in steps of 0.5, 0.25, 0.125 or 0.0625 °C. 12 by default. How accurate the readings are depends on the [sensor](#supported-sensor-types), not on this.
- **`update_interval`** is optional too: the time between readings, 5 to 300 seconds. 60 by default.

Up to 24 sensors can be enabled, on one or more buses. After the upload, the Hardware configuration page lists the ports as **active**, or says what is wrong with them.

!!! note "Home Assistant"
    If the [autodiscovery](mqtt.md#temperature-sensor-discovery) was published before the sensors were added, tick **Publish at next boot** in the [MQTT settings](mqtt.md#enabling-mqtt) and save, so that the next boot adds them.

To replace a broken sensor, also by one of the other types, change the `address` and keep the `id`: Home Assistant then carries on with the same entity and its history. A sensor without an `address` in its port can even be swapped while the board is running, and is found at one of the next readings. The old one going missing raises [DALLAS_TEMP_ERROR](events.md#dallas_temp_error), which you can clear afterwards.

## Using a sensor as a temperature source { #temperature-source }

Some integrations ask for a temperature that batteries don't report, such as that of the air around them. By default they get one of the battery's own temperatures instead. Once a sensor is set up, you can pick it for that purpose on the [Settings page](webserver_guide.md#settings):

| Integration | Setting | First item, the default |
|---|---|---|
| **BYD HVS/HVM over Modbus** ([Fronius](../../inverter/fronius.md#other-settings)) | **Ambient temperature source** | Battery reported max. |
| **Growatt HV over CAN** ([Growatt HV](../../inverter/growatt_hv.md#growatt-hv)) | **Main control unit temperature source** | Battery reported max. |
| **Growatt WIT over CAN** ([Growatt WIT](../../inverter/growatt_hv.md#growatt-wit)) | **Environment temperature source** | Battery reported min. |
| **Ferroamp Pylon over CAN** ([Ferroamp](../../inverter/ferroamp.md)), **Pylontech HV over CAN**, **Pylontech LV over RS485**, **Solxpow over CAN** ([Solxpow](../../inverter/solxpow.md)) | **BMS temperature source** | Battery reported max. |
| **QNHCK2-16 Clamp** ([DC current clamp](../hardware/shunt_qnhck2_16.md#ambient-temperature-source)) | **Ambient temperature source** | Battery reported average |

The list offers all the sensors by their names. The setting is hidden while the configuration file has no sensor enabled. Save and reboot after changing it.

!!! note "If the sensor fails"
    Whenever the picked sensor has no reading, for whatever reason, the integration gets the battery's temperature from the table again, until the sensor works. The [log](#troubleshooting) tells what is wrong with it.

- Nothing else the inverter gets is replaced: the cell temperatures it protects the battery by are always the battery's.
- The setting stores the `id` of the sensor. If no enabled port has that `id` any more, the list shows it with **(missing)**, and the battery's temperature is used.
- A sensor is picked for one purpose, so when you select another inverter protocol, the list goes back to its first item.

## Troubleshooting

A reading that fails is repeated twice. After that the sensor shows **Unknown** until one of its next readings succeeds, and the log says why:

| In the log | What to check |
|---|---|
| `1-Wire bus ...: no devices found, check the wiring and the pull-up resistor`, `Temperature sensor ...: no device found on its bus` | No sensor on the bus answers. Check all three wires, the resistor, and that the data line is on the GPIO the port gives. |
| `1-Wire bus ...: held low, check for a short or a sensor connected the wrong way round`, `Temperature sensor ...: its bus is held low, check for a short or a sensor connected the wrong way round` | Something pulls the data line to 0 V. A sensor with VDD and GND swapped can do that, and gets hot: disconnect it at once. |
| `Temperature sensor ...: no answer, check its wiring and its address` | The sensor is not on the bus, or has another address than its port gives. Compare it with the ones listed at boot. |
| `Temperature sensor ...: it stopped answering, check its wiring` | The sensor has worked since boot, so its address is right. Look for a broken wire or a loose contact, or replace the sensor. |
| `Temperature sensor ...: several devices on its bus, so its port needs an address` | The port gives no `address`, but its sensor is not alone. Add the addresses that the log lists at boot. |
| `Temperature sensor ...: the device on its bus is not a supported sensor` | Only the [DS18B20, DS18S20 and DS1822](#supported-sensor-types) are supported. The list of devices at boot says `not supported` for any other. |
| `Temperature sensor ...: disturbed readings, check its wiring and the pull-up resistor` | The readings arrive with errors. Shorten the cable, keep it away from power cables, or use a lower resistor. |
| `Temperature sensor ...: it restarted while measuring, check its supply` | The sensor loses its 3.3 V for moments: look for a loose contact. |

Some of these also raise a warning on the [Events page](events.md), which a [Fronius](../../inverter/fronius.md#faults-in-the-inverter-event-log) inverter gets as `BYD2-47`:

- [ONEWIRE_BUS_ERROR](events.md#onewire_bus_error) when the bus is held low
- [DALLAS_TEMP_ERROR](events.md#dallas_temp_error) when a sensor that worked stops answering, for disturbed readings, and when the sensor restarted while measuring

The warnings stay when the sensors work again, until you press **Clear all events** or reboot the board.

### See also

- [Guidelines for Reliable Long Line 1-Wire Networks](https://www.analog.com/en/resources/technical-articles/guidelines-for-reliable-long-line-1wire-networks.html)
