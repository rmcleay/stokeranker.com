"""Frame an App Store screenshot as a phone for assets/images/devices/: rounded screen, dark bezel with a light rim,
transparent background, like the existing device pictures (iphone-map.png is 760 px wide).

  uv run --with pillow python scripts/frame_device.py SHOT.png assets/images/devices/NAME.png [--width 760]
"""
from __future__ import annotations

import argparse

from PIL import Image, ImageDraw

BEZEL = (17, 17, 19, 255)       # the phone's black border
RIM = (92, 96, 104, 255)        # the thin metal edge around it


def frame(shot: Image.Image, width: int) -> Image.Image:
    bezel = round(width * 0.04)                 # border each side, as a share of the whole width
    rim = max(2, round(width * 0.004))
    inner_w = width - 2 * (bezel + rim)
    inner_h = round(shot.height * inner_w / shot.width)
    height = inner_h + 2 * (bezel + rim)
    outer_r = round(width * 0.155)
    inner_r = outer_r - bezel - rim
    scale = 3                                    # draw large and shrink, for smooth corners
    W, H = width * scale, height * scale
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=outer_r * scale, fill=RIM)
    r = rim * scale
    d.rounded_rectangle((r, r, W - 1 - r, H - 1 - r), radius=(outer_r - rim) * scale, fill=BEZEL)
    screen = shot.convert("RGBA").resize((inner_w * scale, inner_h * scale), Image.LANCZOS)
    mask = Image.new("L", screen.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, screen.width - 1, screen.height - 1), radius=inner_r * scale, fill=255)
    off = (bezel + rim) * scale
    out.paste(screen, (off, off), mask)
    return out.resize((width, height), Image.LANCZOS)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("shot")
    ap.add_argument("out")
    ap.add_argument("--width", type=int, default=760)
    a = ap.parse_args()
    framed = frame(Image.open(a.shot), a.width)
    framed.save(a.out, optimize=True)
    print(f"{a.out}: {framed.width}x{framed.height}")


if __name__ == "__main__":
    main()
