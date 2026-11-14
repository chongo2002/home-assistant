# Home Assistant projects

Personal Home Assistant, ESPHome, and home-media projects collected in one repository.

| Project | Description | Documentation |
| --- | --- | --- |
| CrowPanel | ESPHome driver and dashboard rendering for the Elecrow 5.79-inch e-paper display | [crowe-panel/README.md](crowe-panel/README.md) |
| Arn0 | Customized Samsung Tizen TV launcher, including local Q60R work | [arn0/README.md](arn0/README.md) |
| Real Jarvis | English Jarvis voice model and configuration for Piper-compatible text to speech | [real-jarvis/README.md](real-jarvis/README.md) |
| Water Softener Levely | ESPHome salt-level monitor using an ESP32-S3 and VL53L1X distance sensor | [water-softener-levely/README.md](water-softener-levely/README.md) |

## Working with the projects

Clone this repository, then work from the relevant project directory. There is no shared build or installation step.

```sh
git clone https://github.com/chongo2002/home-assistant.git
cd home-assistant
```

ESPHome configurations use project-local component directories. Run ESPHome from `crowe-panel/` or `water-softener-levely/` as appropriate. Store credentials in each project's ignored `secrets.yaml`. Arn0's per-TV overrides belong in its ignored `src/js/config.local.js`.

The CrowPanel project was previously at `chongo2002/esphome-crowpanel-579`; its files now live under `crowe-panel/`. Arn0 includes the local working copy and pending customizations from `arn0-tv`, derived from [NelsonEU/arn0-tv](https://github.com/NelsonEU/arn0-tv). Each project keeps its own attribution and licensing information. The CrowPanel and Arn0 MIT licenses apply to their respective folders; do not assume they cover the voice model or other imported assets.

Generated ESPHome caches, firmware build output, TV signing material, and local secrets are excluded from version control.
