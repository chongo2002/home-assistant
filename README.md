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

Arn0 includes the local working copy and customizations from `arn0-tv`, derived from [NelsonEU/arn0-tv](https://github.com/NelsonEU/arn0-tv). Each project keeps its own attribution and licensing information. The CrowPanel and Arn0 MIT licenses apply to their respective folders; do not assume they cover the voice model or other imported assets.

## Ideas and references

### Cheap photo frame as a touch-screen dashboard

- **Source:** [r/homeassistant: "these cheap photo frames can make a nice touch screen display"](https://www.reddit.com/r/homeassistant/comments/1x1q5p6/these_cheap_photo_frames_can_make_a_nice_touch/) by u/wesbos (Wes Bos)
- **Repo:** [wesbos/photo-frame-dashboard](https://github.com/wesbos/photo-frame-dashboard)
- **What it is:** A $50 Amazon 10.1" Android photo frame, rooted and fitted with a modern web browser, used as a wall or counter touch screen. It can show the Home Assistant dashboard or a custom family dashboard: clock, weather, next calendar event countdown, per-person schedules, presence/ETA, chores, shopping list, and home status.
- **Hardware notes:**
  - The $50 frame is stuck on Android 6. Wes calls it "strictly a web view touch screen": good for displaying data, scrolling calendars, showing cameras, and handling button presses. It is too weak for a voice satellite or a Google Cast target.
  - It has a built-in motion sensor, which a plain tablet lacks.
  - One version is sold as Humblestead (likely rebadged under other names).
  - The same repo also covers a Skylight frame, which Wes got running Android 14 smoothly.
- **Setup:** Wes's suggested approach is to plug the frame in and point a coding agent (Claude, Codex, etc.) at the repo to work out the root and setup steps for your specific frame.
- **Caveats from the thread:**
  - Input lag on the $50 frame can be rough even after removing bloat.
  - Cheap frames can ship with malware. Pull the APKs and check them on VirusTotal, and keep the device on a segmented network with no internet access.
- **Alternatives mentioned in the thread:**
  - Rooted Echo Show 5/8 running LineageOS, which adds a speaker, mic, and camera.
  - Facebook Portal with a custom launcher via [openportal.cc](https://openportal.cc/).
  - Cheap used tablets, such as a Samsung Tab A7 with LineageOS, Lenovo tablets, or Fire 7, put in a 3D-printed frame.
  - Kiosk apps: Kiosk Satellite (lighter than Fully Kiosk and adds voice-satellite support) or Fully Kiosk.
  - Presence ETA: the Waze travel time integration can track a person to a location.
  - E-ink option: [usetrmnl/trmnl-home-assistant](https://github.com/usetrmnl/trmnl-home-assistant).

