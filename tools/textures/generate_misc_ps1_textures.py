#!/usr/bin/env python3
"""
Generates compact, crisp 64x64 / 128x128 Neo-PS1 pixel textures for supporting
props (sticky core ball, cheap particleboard wood, exposure bucks, ramen cup,
retro console plastic, shiny free-trial CD) to pair with AI-generated hero textures.
"""

from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT_DIR = Path(__file__).resolve().parents[2] / "godot" / "assets" / "textures"


def make_katamari_core() -> Image.Image:
    """Sticky duct-tape & neon-sticker Katamari core ball texture (64x64)."""
    img = Image.new("RGB", (64, 64), (218, 224, 210))
    d = ImageDraw.Draw(img)
    # Duct-tape silver stripes
    for y in range(0, 64, 8):
        col = (182, 189, 185) if (y // 8) % 2 == 0 else (204, 210, 206)
        d.rectangle([0, y, 63, y + 7], fill=col)
    # Diagonal hazard / neon 90s stripes & price-tag stickers
    for i in range(-64, 128, 16):
        d.line([(i, 0), (i + 64, 64)], fill=(255, 58, 146), width=3)
        d.line([(i + 6, 0), (i + 70, 64)], fill=(0, 224, 212), width=2)
    # Yellow clearance price-tag dots
    for cx, cy in [(14, 16), (44, 24), (24, 48), (52, 50)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 226, 54), outline=(40, 24, 12))
        d.rectangle([cx - 3, cy - 1, cx + 3, cy + 1], fill=(210, 32, 32))
    return img


def make_particleboard_wood() -> Image.Image:
    """Cheap 90s apartment faux-oak particleboard wood veneer (64x64)."""
    img = Image.new("RGB", (64, 64), (156, 102, 58))
    px = img.load()
    for y in range(64):
        for x in range(64):
            grain = math.sin((y * 0.45) + math.sin(x * 0.18) * 2.0)
            speck = ((x * 37 + y * 17) % 13) - 6
            delta = int(grain * 18 + speck * 1.5)
            r = max(40, min(230, 154 + delta))
            g = max(25, min(200, 100 + int(delta * 0.72)))
            b = max(15, min(160, 56 + int(delta * 0.45)))
            px[x, y] = (r, g, b)
    return img


def make_exposure_buck() -> Image.Image:
    """Satirical '$0 EXPOSURE BUCK' bill texture (64x64)."""
    img = Image.new("RGB", (64, 64), (186, 218, 166))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(42, 92, 48), width=3)
    d.rectangle([7, 7, 56, 56], outline=(78, 134, 78), width=1)
    # Center portrait oval
    d.ellipse([20, 16, 44, 48], fill=(154, 194, 138), outline=(42, 92, 48), width=2)
    # Big '$0' corners
    for x0, y0 in [(10, 10), (46, 10), (10, 44), (46, 44)]:
        d.rectangle([x0, y0, x0 + 7, y0 + 9], fill=(42, 92, 48))
        d.rectangle([x0 + 2, y0 + 2, x0 + 5, y0 + 7], fill=(186, 218, 166))
    # Smiley corporate mascot inside oval
    d.point([(28, 28), (36, 28)], fill=(30, 62, 34))
    d.arc([26, 30, 38, 40], start=10, end=170, fill=(30, 62, 34), width=2)
    return img


def make_trial_cd() -> Image.Image:
    """90s '1000 FREE HOURS' iridescent trial CD-ROM texture (64x64)."""
    img = Image.new("RGB", (64, 64), (210, 215, 224))
    px = img.load()
    cx, cy = 31.5, 31.5
    for y in range(64):
        for x in range(64):
            dx, dy = x - cx, y - cy
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            if r < 8:
                px[x, y] = (32, 32, 38)
            elif r < 12:
                px[x, y] = (176, 180, 188)
            elif r > 30:
                px[x, y] = (150, 156, 164)
            else:
                hue = (ang * 2.0 + r * 0.14)
                red = int(170 + 70 * math.sin(hue))
                grn = int(170 + 70 * math.sin(hue + 2.09))
                blu = int(185 + 65 * math.sin(hue + 4.18))
                px[x, y] = (max(0, min(255, red)), max(0, min(255, grn)), max(0, min(255, blu)))
    return img


def make_console_plastic() -> Image.Image:
    """Chunky 90s grey 'PlayDebt 1' game console shell texture (64x64)."""
    img = Image.new("RGB", (64, 64), (174, 174, 166))
    d = ImageDraw.Draw(img)
    # Disc lid circle
    d.ellipse([14, 14, 50, 50], fill=(158, 158, 150), outline=(92, 92, 88), width=2)
    # Power / Reset buttons + green LED
    d.ellipse([4, 46, 14, 56], fill=(120, 120, 114), outline=(72, 72, 68))
    d.ellipse([50, 46, 60, 56], fill=(120, 120, 114), outline=(72, 72, 68))
    d.rectangle([7, 38, 11, 41], fill=(42, 232, 86))
    # Vent slots along top
    for x in range(6, 58, 4):
        d.line([(x, 4), (x, 10)], fill=(86, 86, 82), width=1)
    # Retro tricolor badge on lid
    d.rectangle([26, 28, 30, 36], fill=(224, 48, 56))
    d.rectangle([30, 28, 34, 36], fill=(246, 212, 46))
    d.rectangle([34, 28, 38, 36], fill=(40, 144, 224))
    return img


def make_ramen_cup() -> Image.Image:
    """3AM Instant Ramen Styrofoam Cup label texture (64x64)."""
    img = Image.new("RGB", (64, 64), (242, 236, 222))
    d = ImageDraw.Draw(img)
    # Red & gold cup bands
    d.rectangle([0, 0, 63, 12], fill=(214, 38, 32))
    d.rectangle([0, 13, 63, 16], fill=(242, 198, 42))
    d.rectangle([0, 48, 63, 52], fill=(242, 198, 42))
    d.rectangle([0, 53, 63, 63], fill=(214, 38, 32))
    # Pixelated noodle bowl emblem
    d.ellipse([18, 22, 46, 44], fill=(214, 38, 32), outline=(64, 22, 18))
    d.rectangle([22, 26, 42, 34], fill=(248, 214, 92))
    return img


def make_textbook_cover() -> Image.Image:
    """'$399 Edition 14' college textbook cover texture (64x64)."""
    img = Image.new("RGB", (64, 64), (36, 62, 138))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 8, 63], fill=(22, 38, 92))  # spine shadow
    d.rectangle([12, 8, 58, 26], fill=(244, 206, 44))  # title band
    d.rectangle([16, 12, 54, 15], fill=(24, 36, 78))
    d.rectangle([16, 19, 46, 22], fill=(24, 36, 78))
    # Huge red sticker "$399!"
    d.ellipse([36, 36, 60, 60], fill=(226, 42, 42), outline=(255, 255, 255))
    d.rectangle([42, 46, 54, 50], fill=(255, 240, 96))
    # Geometric textbook diagram
    d.polygon([(16, 54), (26, 34), (36, 54)], fill=(64, 210, 196), outline=(255, 255, 255))
    return img


def make_sneaker_fabric() -> Image.Image:
    """90s chunky neon skate sneaker texture (64x64)."""
    img = Image.new("RGB", (64, 64), (236, 232, 224))
    d = ImageDraw.Draw(img)
    # Chunky midsole + gum bottom
    d.rectangle([0, 48, 63, 57], fill=(248, 248, 242))
    d.rectangle([0, 58, 63, 63], fill=(168, 114, 58))
    # Purple/teal 90s panels
    d.polygon([(0, 16), (36, 16), (48, 48), (0, 48)], fill=(86, 44, 146))
    d.polygon([(14, 28), (54, 22), (63, 32), (24, 42)], fill=(24, 208, 196))
    # Neon laces
    for y in range(6, 22, 4):
        d.line([(16, y), (44, y)], fill=(255, 226, 42), width=2)
    return img


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    builders = {
        "katamari_core.png": make_katamari_core,
        "prop_wood_veneer.png": make_particleboard_wood,
        "prop_exposure_buck.png": make_exposure_buck,
        "prop_trial_cd.png": make_trial_cd,
        "prop_console_plastic.png": make_console_plastic,
        "prop_ramen_cup.png": make_ramen_cup,
        "prop_textbook_cover.png": make_textbook_cover,
        "prop_sneaker_90s.png": make_sneaker_fabric,
    }
    for name, fn in builders.items():
        path = OUT_DIR / name
        fn().save(path, format="PNG", optimize=True)
        print(f"[MISC] Generated {path.name} (64x64)")


if __name__ == "__main__":
    main()
