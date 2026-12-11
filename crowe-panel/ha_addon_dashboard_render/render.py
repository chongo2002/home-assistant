#!/usr/bin/env python3
"""Screenshot a Home Assistant Lovelace view and save it as a 1-bit PNG.

Rendered at 2x resolution and downscaled with a sharp filter so text/icon
edges anti-alias cleanly, then reduced to pure black/white with a hard
luminance threshold (matching what ESPHome's online_image does at runtime).
Floyd-Steinberg dithering was tried here first but scatters the anti-aliased
edges of small text into black/white noise, which reads as fuzzy on a
text-heavy dashboard -- dithering suits photographic gradients, not UI chrome.

The dashboard itself should use the "epaper" theme (see epaper_theme.yaml)
so text/icons are already pure black on white going into this threshold --
that leaves only true anti-aliasing (a pixel or two at each edge) for the
threshold to resolve, rather than HA's default muted secondary-text gray.
"""
import argparse
import io
import os
import sys
import tempfile

from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright


SUPERSAMPLE = 2
THRESHOLD = 150

# How long to let the page settle after the network goes idle. Frontend
# plugins such as card-mod restyle cards *after* they first draw, and on a
# small HA host that can take several seconds -- a fixed short wait captured
# the unstyled card. Instead, wait at least SETTLE_MIN_MS, then keep taking
# screenshots until two in a row are identical (or SETTLE_MAX_MS passes).
SETTLE_MIN_MS = 4000
SETTLE_STEP_MS = 1000
SETTLE_MAX_MS = 20000


def log(message: str) -> None:
    print(f"[render.py] {message}", file=sys.stderr, flush=True)


def render(url: str, width: int, height: int, output_path: str) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page(
            viewport={"width": width, "height": height},
            device_scale_factor=SUPERSAMPLE,
        )
        # Surface frontend problems (e.g. a plugin failing to load) in the
        # add-on log instead of silently screenshotting a half-styled page.
        page.on(
            "console",
            lambda msg: log(f"console {msg.type}: {msg.text}")
            if msg.type in ("error", "warning") or "CARD-MOD" in msg.text
            else None,
        )
        page.on("pageerror", lambda exc: log(f"page error: {exc}"))

        page.goto(url, wait_until="networkidle", timeout=30000)
        page.wait_for_timeout(SETTLE_MIN_MS)
        waited = SETTLE_MIN_MS
        png_bytes = page.screenshot(type="png")
        while waited < SETTLE_MAX_MS:
            page.wait_for_timeout(SETTLE_STEP_MS)
            waited += SETTLE_STEP_MS
            latest = page.screenshot(type="png")
            if latest == png_bytes:
                break
            png_bytes = latest
        else:
            log(f"page still changing after {SETTLE_MAX_MS} ms; using last frame")
        log(f"captured after {waited} ms")
        browser.close()

    image = Image.open(io.BytesIO(png_bytes)).convert("L")
    # Thicken thin glyph/icon strokes before downscaling, or a single-pixel-wide
    # stroke at 2x can get averaged away to near-white by the LANCZOS resize below.
    image = image.filter(ImageFilter.MinFilter(3))
    if image.size != (width, height):
        image = image.resize((width, height), Image.LANCZOS)
    bw = image.point(lambda p: 255 if p >= THRESHOLD else 0, mode="L").convert(
        "1", dither=Image.NONE
    )

    directory = os.path.dirname(output_path) or "."
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".png")
    try:
        with os.fdopen(fd, "wb") as f:
            bw.save(f, format="PNG")
        os.replace(tmp_path, output_path)  # atomic so ESPHome never reads a partial file
    except Exception:
        os.unlink(tmp_path)
        raise


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    try:
        render(args.url, args.width, args.height, args.output)
    except Exception as exc:  # noqa: BLE001 - top-level render failure, log and let run.sh retry
        print(f"[render.py] render failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
