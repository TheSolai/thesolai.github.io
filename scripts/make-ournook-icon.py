#!/usr/bin/env python3
"""Build the OurNook app icon.

OurNook was shipping Locket's icon: the two apps had byte-identical
icon.icns files. Locket keeps the heart. This is OurNook's own mark: the
nook itself, a warm gold arch with the companion's glow inside it, in the
amber and cyan of OurNook's artwork.

Writes:
    images/ournook/icon/icon-1024.png
    images/ournook/icon/icon.icns    for macOS
    images/ournook/icon/icon.ico     for Windows
"""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "ournook" / "icon"
SIZE = 1024

SKY_TOP = (26, 18, 48)
SKY_BOTTOM = (122, 62, 48)
ARCH_GOLD = (240, 180, 106)
ARCH_GOLD_DARK = (186, 118, 62)
GLOW_CYAN = (104, 226, 248)
GLOW_WHITE = (150, 240, 252)
STAR = (255, 226, 170)


def gradient(width: int, height: int, top, bottom) -> Image.Image:
    image = Image.new("RGB", (1, height))
    draw = ImageDraw.Draw(image)
    for y in range(height):
        ratio = y / max(height - 1, 1)
        colour = tuple(int(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.point((0, y), fill=colour)
    return image.resize((width, height), Image.Resampling.BILINEAR)


def squircle_mask(size: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.225), fill=255)
    return mask


ARCH_WIDTH = 0.46
ARCH_HEIGHT = 0.62


def arch_mask(size: int) -> Image.Image:
    """The nook: an arch, the shape of an alcove.

    A semicircle on top of straight sides. The sides are square, so the
    shape is an arch and not a keyhole.
    """
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    width = int(size * ARCH_WIDTH)
    height = int(size * ARCH_HEIGHT)
    left = (size - width) // 2
    top = (size - height) // 2
    draw.rectangle([left, top + width // 2, left + width - 1, top + height - 1], fill=255)
    draw.ellipse([left, top, left + width - 1, top + width - 1], fill=255)
    return mask


def ring_mask(size: int, inner: float) -> Image.Image:
    """The arch outline, with the inside cut out."""
    outer = arch_mask(size)
    hole = arch_mask(int(size * inner))
    offset = (size - hole.width) // 2
    canvas = Image.new("L", (size, size), 0)
    canvas.paste(hole, (offset, offset))
    return Image.composite(Image.new("L", (size, size), 0), outer, canvas)


def radial_glow(size: int, inner, outer) -> Image.Image:
    """A soft light, brightest low in the arch where the companion sits.

    Built with numpy rather than a stack of ellipses, which leaves visible
    rings in the falloff.
    """
    import numpy as np
    centre_x = size / 2.0
    centre_y = size * 0.60
    radius = size * 0.34
    ys, xs = np.mgrid[0:size, 0:size]
    distance = np.sqrt((xs - centre_x) ** 2 + (ys - centre_y) ** 2) / radius
    falloff = np.clip(1.0 - distance, 0.0, 1.0) ** 2.2
    alpha = (falloff * 205).astype(np.uint8)
    rgb = np.zeros((size, size, 3), dtype=np.float32)
    for channel in range(3):
        rgb[:, :, channel] = outer[channel] + (inner[channel] - outer[channel]) * falloff
    image = Image.fromarray(
        np.dstack([rgb.astype(np.uint8), alpha]).astype(np.uint8), "RGBA")
    # The light stays inside the nook.
    inside = arch_mask(size)
    image.putalpha(Image.composite(image.split()[3], Image.new("L", (size, size), 0), inside))
    return image


def sparkle(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, colour) -> None:
    draw.polygon([
        (x, y - size), (x + size // 5, y - size // 5), (x + size, y),
        (x + size // 5, y + size // 5), (x, y + size),
        (x - size // 5, y + size // 5), (x - size, y),
        (x - size // 5, y - size // 5),
    ], fill=colour)


def build() -> Image.Image:
    mask = squircle_mask(SIZE)
    base = gradient(SIZE, SIZE, SKY_TOP, SKY_BOTTOM).convert("RGBA")
    base.putalpha(mask)

    canvas = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    canvas.alpha_composite(base)

    # The warm light inside the nook.
    glow = radial_glow(SIZE, GLOW_WHITE, GLOW_CYAN)
    canvas.alpha_composite(glow)

    # The arch itself, in gold.
    gold = Image.new("RGBA", (SIZE, SIZE), ARCH_GOLD + (255,))
    gold.putalpha(ring_mask(SIZE, 0.80))
    canvas.alpha_composite(gold, (0, 0))

    # A plinth under the arch, so it reads as standing on something.
    draw = ImageDraw.Draw(canvas)
    plinth_y = int(SIZE * (0.19 + ARCH_HEIGHT))
    draw.rectangle([int(SIZE * 0.235), plinth_y, int(SIZE * 0.765),
                    plinth_y + int(SIZE * 0.032)],
                   fill=ARCH_GOLD_DARK + (255,))

    # A star in the night above it.
    sparkle(draw, int(SIZE * 0.815), int(SIZE * 0.185), 32, STAR + (255,))
    sparkle(draw, int(SIZE * 0.885), int(SIZE * 0.265), 15, STAR + (255,))

    result = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    result.alpha_composite(canvas)
    result.putalpha(Image.composite(result.split()[3], Image.new("L", (SIZE, SIZE), 0), mask))
    return result


def write_iconset(image: Image.Image) -> pathlib.Path:
    iconset = OUT / "icon.iconset"
    if iconset.exists():
        shutil.rmtree(iconset)
    iconset.mkdir(parents=True)
    sizes = {
        "icon_16x16.png": 16, "icon_16x16@2x.png": 32,
        "icon_32x32.png": 32, "icon_32x32@2x.png": 64,
        "icon_128x128.png": 128, "icon_128x128@2x.png": 256,
        "icon_256x256.png": 256, "icon_256x256@2x.png": 512,
        "icon_512x512.png": 512, "icon_512x512@2x.png": 1024,
    }
    for name, size in sizes.items():
        image.resize((size, size), Image.Resampling.LANCZOS).save(iconset / name)
    return iconset


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    image = build()
    image.save(OUT / "icon-1024.png")

    iconset = write_iconset(image)
    icns = OUT / "icon.icns"
    if icns.exists():
        icns.unlink()
    result = subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(icns)],
                            capture_output=True, text=True)
    if result.returncode != 0:
        print(f"iconutil failed: {result.stderr.strip()}", file=sys.stderr)
        return 1
    shutil.rmtree(iconset, ignore_errors=True)

    # The Windows icon, if Pillow can write one.
    try:
        image.save(OUT / "icon.ico",
                   sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    except Exception as error:  # noqa: BLE001 - the ico is a bonus, not a requirement
        print(f"could not write the ico: {error}")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
