# Q60R (2019) — device notes

Working notes for installing and running this launcher on a 2019 Samsung Q60R. These are
specific to one set; treat the numbers and commands as a starting point and verify on your own.

> Device identifiers and local network addresses are placeholders; substitute your own values when following these notes.

## The TV

| | |
| --- | --- |
| Model | QN75Q60RAFXZA (Q60R, 2019, 75") |
| OS | Tizen 5.0 |
| Web engine | Chromium 63 |
| CPU | armv7, 4 cores |
| App id (this launcher) | `Arn0Lnchr0.Launcher` |
| DUID | `<TV-DUID>` |
| sdb address | `<TV-IP>:26101` |
| Host PC IP (set on the TV) | `<PC-IP>` |

sdb connects only after the TV's **Host PC IP** is set to the laptop's address, followed by a
TV restart.

## Signing

Built and signed with a Samsung signing profile (Public privilege). The profile lives under the
Tizen Studio data keystore. The certificate password is entered by the owner at the prompt and
is never stored in this repo or handled by any tooling here.

## Shell is locked down

This set has `intershell_support: disabled` and `rootonoff_support: disabled`. A plain
`sdb shell` returns `closed`. Only vendor commands through the TV launcher work:

```sh
sdb shell 0 getduid              # read the DUID
sdb shell 0 debug <app-id>       # start the app with the inspector, returns a port
sdb shell 0 was_execute <app-id> # launch the app
sdb shell 0 vd_appinstall <app-id> <path-to-wgt-on-tv>
```

`sdb shell 0 vd_appuninstall ...` returns `closed`, which is why `tz install` fails on a
**reinstall** (it tries to uninstall first). There is no root and no general shell.

## Build and install path that works

1. Build the `.wgt` with the Samsung profile. Build from a long path — an 8.3 short path
   (`DANIEL~1`) produced an empty 22-byte package.
2. Push and install directly rather than `tz install`:

   ```sh
   # MSYS_NO_PATHCONV=1 stops Git Bash from mangling the TV-side path
   MSYS_NO_PATHCONV=1 sdb push dist/arn0-launcher.wgt \
     /home/owner/share/tmp/sdk_tools/tmp/Launcher.wgt
   sdb shell 0 vd_appinstall Arn0Lnchr0.Launcher \
     /home/owner/share/tmp/sdk_tools/tmp/Launcher.wgt
   sdb shell 0 was_execute Arn0Lnchr0.Launcher
   ```

3. Inspect a running build over CDP: `sdb shell 0 debug Arn0Lnchr0.Launcher` returns a port;
   forward it (`sdb forward tcp:9333 tcp:<port>`) and attach Chrome DevTools / a CDP client.

### Gotcha that cost real time

A blank Home (all tiles missing, headings in place) came from an over-broad `.settings/*`
exclude in the build config that also dropped `js/settings.js`, so `Settings is not defined`
threw at startup. Don't exclude `js/settings.js`.

## Power-on and Home

- **Power-on** opens the launcher because the TV's own **Autorun Last App** setting is on, and
  the launcher was the last app. No native change was made for this.
- **The Home button is left as Samsung's.** The native Home-redirect helper in this repo is
  guarded to a specific Q70B firmware and needs a shell this TV doesn't offer, so it was not
  used here.

## Rendering (Lab probe)

| Stage | Result |
| --- | --- |
| Baseline focus walk, 8 tiles | ~60 fps |
| Blurred `box-shadow`, 8 tiles | ~45.7 fps |
| 3 live radial-gradient layers | ~36.7 fps |

Keep live blur and gradients out of the runtime UI; bake gradients into the wallpaper at build
time. The everyday UI uses only solid focus rings and stays at panel rate.

## CSS: this is Chromium 63

Older than the Q70B's Chromium 85. When editing `src/css/style.css`, avoid:

- flex/grid `gap` — use margins, and the `grid-gap` fallbacks already in the file
- `clamp()`
- `inset` shorthand
- `aspect-ratio`

## APIs

- **Absent:** TV Power API, `productinfo`
- **Present:** `tvaudiocontrol`, `tvdisplaycontrol`

## This TV's app ids

| App | Id |
| --- | --- |
| YouTube | `9Ur5IzDKqV.TizenYouTube` |
| Prime Video | `evKhCgZelL.AmazonIgnitionLauncher2` |
| Samsung TV Plus | `com.samsung.tv.tvPlusDeeplinker` |
| Netflix | `org.tizen.netflix-app` |

`config.js` matches TV Plus, YouTube and Prime Video by exact name rather than id, because the
Prime Video id above was not the one in the original sample config and this set also carries
near-name apps ("YouTube TV", etc.). Netflix is matched by its stable id.
