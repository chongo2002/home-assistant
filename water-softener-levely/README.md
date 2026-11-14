# Water Softener Levely

An ESPHome salt-level monitor for Home Assistant. An ESP32-S3 reads a VL53L1X time-of-flight sensor mounted above the salt and converts the measured distance into a percentage.

## Hardware and configuration

- Board: `esp32-s3-devkitc-1`, using ESP-IDF.
- I2C: SDA GPIO2, SCL GPIO1; the component uses address `0x29`.
- Sensor: VL53L1X in long-distance mode, sampled every 2 seconds.
- Home Assistant connection: ESPHome native API, with ESPHome OTA enabled.

The local driver lives in [components/vl53l1x/](components/vl53l1x/). Device configuration is in [water-softener-levely.yaml](water-softener-levely.yaml).

## Setup

Create an ignored `secrets.yaml` in this folder:

```yaml
wifi_ssid: "your Wi-Fi name"
wifi_password: "your Wi-Fi password"
```

Run from this folder using an ESPHome environment compatible with the configuration and local component:

```sh
esphome config water-softener-levely.yaml
esphome compile water-softener-levely.yaml
esphome run water-softener-levely.yaml
```

The final command builds and uploads firmware; select the appropriate USB device or OTA target. Add the device through the ESPHome integration in Home Assistant after it connects.

## Calibration

`Salt Distance` reports millimeters. The `Salt Full Distance` and `Salt Empty Distance` number entities set the full and empty reference distances and restore their values across restarts. Their initial values are 178 mm and 726 mm; measure your own installation.

`Salt Level` updates every 5 seconds using:

```text
percent = (empty_distance - measured_distance) / (empty_distance - full_distance) * 100
```

The result is limited to 0–100%. Invalid measurements or an empty distance no greater than the full distance produce no valid percentage. Check readings at known salt levels and adjust the reference distances before relying on an alert.

The imported local component did not include a separate license or provenance document. The other projects' licenses do not automatically apply to it.
