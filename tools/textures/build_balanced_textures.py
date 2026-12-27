#!/usr/bin/env python3
"""
Generates color-balanced, low-noise Neo-PS1 floor/wall textures for 3 distinct
maps AND crisp 64x64 pixel textures for 18 new late-stage-capitalism props.

Design principle for readability:
  - Floors & walls use calm, desaturated, low-contrast palettes so colorful
    low-poly props pop immediately with zero visual blur.
  - Props use bold silhouettes, strong value separation, and clean 15-bit hues.
"""

from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "raw_textures"
GODOT_TEX = ROOT / "godot" / "assets" / "textures"
DOCS_TEX = ROOT / "docs" / "assets" / "textures"


def save_both(name: str, img: Image.Image) -> None:
    GODOT_TEX.mkdir(parents=True, exist_ok=True)
    DOCS_TEX.mkdir(parents=True, exist_ok=True)
    img.save(GODOT_TEX / name, format="PNG", optimize=True)
    img.save(DOCS_TEX / name, format="PNG", optimize=True)


def calm_studio_carpet() -> Image.Image:
    """Muted warm slate-teal carpet with very subtle woven texture & soft flecks (low visual noise!)."""
    src = RAW_DIR / "room_carpet_90s.jpg"
    if src.exists():
        base = Image.open(src).convert("RGB").resize((128, 128), Image.Resampling.LANCZOS)
        # Heavily calm saturation & blend toward clean muted slate-navy so props POP
        base = ImageEnhance.Color(base).enhance(0.32)
        base = ImageEnhance.Contrast(base).enhance(0.55)
        calm_bg = Image.new("RGB", (128, 128), (54, 68, 76))
        img = Image.blend(calm_bg, base, 0.42)
    else:
        img = Image.new("RGB", (128, 128), (56, 70, 78))

    # Subtle 32px woven carpet tile grid for crisp speed/distance perception while rolling
    d = ImageDraw.Draw(img)
    for p in range(0, 128, 32):
        d.line([(p, 0), (p, 127)], fill=(46, 58, 66), width=1)
        d.line([(0, p), (127, p)], fill=(46, 58, 66), width=1)
    return img.quantize(colors=24, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")


def calm_studio_wall() -> Image.Image:
    """Clean warm cream apartment wall with subtle stripe & dark wood baseboard."""
    src = RAW_DIR / "room_wallpaper_90s.jpg"
    if src.exists():
        base = Image.open(src).convert("RGB").resize((128, 128), Image.Resampling.LANCZOS)
        base = ImageEnhance.Contrast(base).enhance(0.75)
        base = ImageEnhance.Brightness(base).enhance(1.04)
        return base.quantize(colors=24, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    img = Image.new("RGB", (128, 128), (208, 198, 174))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 114, 127, 127], fill=(102, 72, 48))
    return img


def make_kitchen_tile() -> Image.Image:
    """Calm 90s linoleum cream & sage-grey kitchenette checkerboard floor (64x64)."""
    img = Image.new("RGB", (64, 64), (176, 178, 166))
    d = ImageDraw.Draw(img)
    for gy in range(4):
        for gx in range(4):
            col = (182, 180, 166) if (gx + gy) % 2 == 0 else (148, 156, 148)
            d.rectangle([gx * 16, gy * 16, gx * 16 + 15, gy * 16 + 15], fill=col)
            d.rectangle([gx * 16, gy * 16, gx * 16 + 15, gy * 16 + 15], outline=(128, 132, 124))
    return img


def make_office_carpet() -> Image.Image:
    """Calm corporate grey-blue 90s cubicle carpet tiles (64x64)."""
    img = Image.new("RGB", (64, 64), (82, 92, 102))
    px = img.load()
    for y in range(64):
        for x in range(64):
            tile = ((x // 32) + (y // 32)) % 2
            base_r, base_g, base_b = (84, 94, 104) if tile == 0 else (76, 86, 96)
            weave = (((x * 3 + y * 5) % 5) - 2) * 2
            px[x, y] = (base_r + weave, base_g + weave, base_b + weave)
    d = ImageDraw.Draw(img)
    d.line([(0, 0), (63, 0)], fill=(64, 72, 82))
    d.line([(0, 32), (63, 32)], fill=(64, 72, 82))
    d.line([(0, 0), (0, 63)], fill=(64, 72, 82))
    d.line([(32, 0), (32, 63)], fill=(64, 72, 82))
    return img


def make_cubicle_wall() -> Image.Image:
    """Muted 90s oatmeal cubicle fabric divider with dark grey trim rail (64x64)."""
    img = Image.new("RGB", (64, 64), (168, 162, 148))
    px = img.load()
    for y in range(64):
        for x in range(64):
            n = ((x + y * 2) % 4) * 3 - 4
            px[x, y] = (168 + n, 162 + n, 148 + n)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 5], fill=(82, 86, 92))
    d.rectangle([0, 56, 63, 63], fill=(72, 76, 82))
    return img


def make_mall_floor() -> Image.Image:
    """Clean 90s dead-mall terrazzo cream & muted teal border tiles (64x64)."""
    img = Image.new("RGB", (64, 64), (174, 170, 162))
    d = ImageDraw.Draw(img)
    for gy in range(2):
        for gx in range(2):
            c = (178, 174, 164) if (gx + gy) % 2 == 0 else (160, 164, 162)
            d.rectangle([gx * 32, gy * 32, gx * 32 + 31, gy * 32 + 31], fill=c, outline=(132, 134, 132))
    # Subtle muted teal accent diamond at intersection
    d.polygon([(32, 26), (38, 32), (32, 38), (26, 32)], fill=(96, 138, 138))
    return img


def make_mall_wall() -> Image.Image:
    """90s pastel-muted atrium wall with coral/teal architectural stripe (64x64)."""
    img = Image.new("RGB", (64, 64), (198, 192, 184))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 18, 63, 23], fill=(92, 152, 148))
    d.rectangle([0, 24, 63, 27], fill=(198, 114, 126))
    d.rectangle([0, 54, 63, 63], fill=(116, 114, 118))
    return img


# --- 18 NEW CRISP PROP TEXTURES (64x64) ---

def make_penny() -> Image.Image:
    img = Image.new("RGB", (64, 64), (198, 118, 68))
    d = ImageDraw.Draw(img)
    d.ellipse([2, 2, 61, 61], fill=(214, 128, 72), outline=(128, 68, 34), width=4)
    d.ellipse([10, 10, 53, 53], outline=(242, 176, 114), width=2)
    d.rectangle([26, 18, 38, 46], fill=(142, 74, 36))
    return img


def make_sticky_note() -> Image.Image:
    img = Image.new("RGB", (64, 64), (255, 234, 78))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 12], fill=(238, 206, 48))
    d.rectangle([2, 2, 61, 61], outline=(188, 156, 32), width=2)
    for y in (20, 30, 40, 50):
        d.line([(10, y), (52 - (y % 12), y)], fill=(54, 48, 42), width=3)
    return img


def make_arcade_token() -> Image.Image:
    img = Image.new("RGB", (64, 64), (244, 198, 52))
    d = ImageDraw.Draw(img)
    d.ellipse([2, 2, 61, 61], fill=(252, 210, 62), outline=(168, 116, 18), width=4)
    d.polygon([(32, 12), (38, 26), (52, 26), (40, 35), (44, 49), (32, 40), (20, 49), (24, 35), (12, 26), (26, 26)], fill=(182, 126, 20))
    return img


def make_battery() -> Image.Image:
    img = Image.new("RGB", (64, 64), (36, 38, 46))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 20], fill=(218, 134, 38))
    d.rectangle([0, 20, 63, 24], fill=(250, 224, 92))
    d.rectangle([10, 32, 54, 42], fill=(246, 246, 242))
    d.rectangle([28, 6, 36, 14], fill=(255, 255, 255))
    return img


def make_floppy() -> Image.Image:
    img = Image.new("RGB", (64, 64), (42, 74, 168))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(24, 42, 102), width=2)
    # Silver shutter
    d.rectangle([16, 2, 48, 24], fill=(198, 204, 212), outline=(112, 118, 128), width=2)
    d.rectangle([34, 6, 42, 20], fill=(42, 74, 168))
    # Paper label
    d.rectangle([10, 32, 54, 60], fill=(244, 240, 226), outline=(140, 136, 124))
    d.rectangle([10, 32, 54, 38], fill=(224, 52, 58))
    for y in (44, 51):
        d.line([(14, y), (48, y)], fill=(48, 48, 56), width=2)
    return img


def make_coffee_mug() -> Image.Image:
    img = Image.new("RGB", (64, 64), (242, 240, 234))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 8], fill=(44, 152, 146))
    d.rectangle([0, 56, 63, 63], fill=(44, 152, 146))
    d.rectangle([10, 18, 54, 46], fill=(255, 226, 66), outline=(42, 42, 48), width=2)
    d.rectangle([16, 24, 48, 30], fill=(214, 44, 62))
    d.rectangle([18, 34, 46, 40], fill=(38, 38, 46))
    return img


def make_stapler() -> Image.Image:
    img = Image.new("RGB", (64, 64), (214, 34, 38))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 44, 63, 63], fill=(44, 46, 52))
    d.rectangle([0, 38, 63, 44], fill=(186, 192, 198))
    d.rectangle([6, 8, 58, 16], fill=(246, 86, 78))
    return img


def make_mouse_ball() -> Image.Image:
    img = Image.new("RGB", (64, 64), (218, 212, 194))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(142, 136, 120), width=2)
    d.line([(32, 2), (32, 28)], fill=(122, 118, 106), width=3)
    d.line([(2, 28), (61, 28)], fill=(122, 118, 106), width=3)
    return img


def make_keyboard() -> Image.Image:
    img = Image.new("RGB", (64, 64), (212, 206, 188))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(136, 132, 118), width=2)
    for row in range(5):
        for col in range(8):
            x0, y0 = 6 + col * 7, 10 + row * 9
            fill = (164, 160, 146) if col in (0, 7) else (238, 234, 222)
            d.rectangle([x0, y0, x0 + 5, y0 + 7], fill=fill, outline=(112, 108, 98))
    # Green Caps Lock LED
    d.rectangle([50, 4, 54, 7], fill=(46, 226, 88))
    return img


def make_cardboard_box() -> Image.Image:
    img = Image.new("RGB", (64, 64), (186, 138, 86))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 63], outline=(126, 88, 48), width=3)
    # Packing tape strip across center
    d.rectangle([26, 0, 38, 63], fill=(218, 196, 146))
    # Bold red FRAGILE / EVICTION stamp
    d.rectangle([6, 10, 24, 24], fill=(210, 44, 42))
    d.rectangle([9, 14, 21, 20], fill=(250, 236, 210))
    # Up arrows
    d.polygon([(50, 42), (56, 52), (44, 52)], fill=(64, 44, 26))
    return img


def make_crt_monitor() -> Image.Image:
    img = Image.new("RGB", (64, 64), (216, 210, 188))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(138, 132, 114), width=3)
    # Win95 teal desktop + BSOD/spreadsheet window
    d.rectangle([8, 8, 55, 48], fill=(0, 128, 128), outline=(44, 48, 52), width=2)
    d.rectangle([14, 14, 48, 38], fill=(212, 212, 212), outline=(44, 44, 52))
    d.rectangle([14, 14, 48, 20], fill=(22, 46, 152))
    d.rectangle([18, 24, 44, 34], fill=(255, 255, 255))
    # Power LED
    d.rectangle([48, 53, 54, 57], fill=(42, 236, 82))
    return img


def make_office_chair() -> Image.Image:
    img = Image.new("RGB", (64, 64), (54, 72, 118))
    px = img.load()
    for y in range(64):
        for x in range(64):
            n = ((x * 5 + y * 3) % 4) * 4 - 6
            px[x, y] = (54 + n, 72 + n, 118 + n)
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(32, 36, 44), width=4)
    return img


def make_microwave() -> Image.Image:
    img = Image.new("RGB", (64, 64), (226, 224, 214))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(126, 124, 116), width=3)
    # Dark oven door window
    d.rectangle([6, 10, 42, 54], fill=(32, 36, 42), outline=(88, 92, 98), width=2)
    # Green digital clock + keypad
    d.rectangle([46, 10, 58, 20], fill=(18, 36, 22))
    d.rectangle([48, 13, 56, 17], fill=(64, 246, 112))
    for r in range(3):
        for c in range(2):
            d.rectangle([47 + c * 6, 26 + r * 8, 51 + c * 6, 31 + r * 8], fill=(132, 136, 142))
    return img


def make_water_cooler() -> Image.Image:
    img = Image.new("RGB", (64, 64), (228, 232, 236))
    d = ImageDraw.Draw(img)
    # Blue water jug upper half, white dispenser lower half
    d.rectangle([0, 0, 63, 30], fill=(92, 188, 244))
    d.rectangle([0, 12, 63, 18], fill=(142, 218, 255))
    d.rectangle([0, 31, 63, 63], fill=(232, 234, 238))
    # Hot (red) & Cold (blue) spigots
    d.rectangle([18, 38, 26, 46], fill=(224, 48, 48))
    d.rectangle([38, 38, 46, 46], fill=(42, 116, 232))
    return img


def make_arcade_cabinet() -> Image.Image:
    img = Image.new("RGB", (64, 64), (36, 22, 68))
    d = ImageDraw.Draw(img)
    # Neon marquee header
    d.rectangle([4, 4, 59, 14], fill=(255, 48, 136), outline=(255, 228, 52), width=2)
    # Glowing CRT playfield
    d.rectangle([8, 18, 55, 42], fill=(16, 22, 48), outline=(0, 228, 218), width=2)
    d.rectangle([14, 24, 22, 30], fill=(255, 228, 52))
    d.rectangle([34, 28, 46, 36], fill=(64, 255, 118))
    # Joystick & arcade buttons panel
    d.rectangle([6, 46, 57, 58], fill=(72, 34, 118), outline=(255, 228, 52))
    d.ellipse([12, 48, 20, 56], fill=(238, 42, 54))
    d.ellipse([34, 49, 40, 55], fill=(0, 232, 224))
    d.ellipse([44, 49, 50, 55], fill=(255, 228, 52))
    return img


def make_vending_machine() -> Image.Image:
    img = Image.new("RGB", (64, 64), (206, 36, 48))
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 61, 61], outline=(118, 18, 26), width=3)
    # Snack glass display window with colorful rows
    d.rectangle([6, 6, 44, 44], fill=(28, 36, 48), outline=(218, 222, 228), width=2)
    snack_cols = [(255, 220, 48), (0, 224, 204), (255, 76, 142), (96, 232, 88)]
    for row in range(4):
        for col in range(4):
            c = snack_cols[(row + col) % 4]
            d.rectangle([10 + col * 8, 10 + row * 8, 16 + col * 8, 15 + row * 8], fill=c)
    # Coin slot & pickup chute
    d.rectangle([48, 14, 57, 36], fill=(44, 46, 52))
    d.rectangle([8, 49, 46, 58], fill=(22, 24, 30), outline=(180, 184, 190))
    return img


def make_executive_desk() -> Image.Image:
    img = Image.new("RGB", (64, 64), (112, 52, 32))
    px = img.load()
    for y in range(64):
        for x in range(64):
            g = int(math.sin(y * 0.4 + math.sin(x * 0.2)) * 12)
            px[x, y] = (max(40, min(180, 114 + g)), max(20, min(120, 52 + int(g * 0.6))), max(12, min(90, 32 + int(g * 0.4))))
    d = ImageDraw.Draw(img)
    # Green leather executive desk blotter & gold brass trim
    d.rectangle([12, 12, 52, 48], fill=(28, 92, 56), outline=(228, 186, 64), width=2)
    return img


def make_retro_sedan() -> Image.Image:
    img = Image.new("RGB", (64, 64), (48, 146, 158))
    d = ImageDraw.Draw(img)
    # Teal 90s sedan paint + sky-blue windshield + headlights + bumper
    d.rectangle([0, 0, 63, 24], fill=(116, 184, 212))  # windshield / windows
    d.rectangle([0, 24, 63, 48], fill=(44, 148, 158))   # teal body
    d.rectangle([0, 48, 63, 63], fill=(48, 52, 58))     # plastic bumper
    # Headlights & grille
    d.rectangle([6, 30, 18, 39], fill=(255, 244, 168))
    d.rectangle([46, 30, 58, 39], fill=(255, 244, 168))
    d.rectangle([22, 32, 42, 40], fill=(32, 36, 40))
    return img


def main() -> None:
    textures = {
        # Re-balanced calm environment floors & walls
        "room_carpet_90s.png": calm_studio_carpet(),
        "room_wallpaper_90s.png": calm_studio_wall(),
        "floor_kitchen_90s.png": make_kitchen_tile(),
        "floor_office_90s.png": make_office_carpet(),
        "wall_cubicle_90s.png": make_cubicle_wall(),
        "floor_mall_90s.png": make_mall_floor(),
        "wall_mall_90s.png": make_mall_wall(),
        # 18 new crisp Neo-PS1 props
        "prop_penny.png": make_penny(),
        "prop_sticky_note.png": make_sticky_note(),
        "prop_arcade_token.png": make_arcade_token(),
        "prop_battery.png": make_battery(),
        "prop_floppy.png": make_floppy(),
        "prop_coffee_mug.png": make_coffee_mug(),
        "prop_stapler.png": make_stapler(),
        "prop_mouse_ball.png": make_mouse_ball(),
        "prop_keyboard.png": make_keyboard(),
        "prop_cardboard_box.png": make_cardboard_box(),
        "prop_crt_monitor.png": make_crt_monitor(),
        "prop_office_chair.png": make_office_chair(),
        "prop_microwave.png": make_microwave(),
        "prop_water_cooler.png": make_water_cooler(),
        "prop_arcade_cabinet.png": make_arcade_cabinet(),
        "prop_vending_machine.png": make_vending_machine(),
        "prop_executive_desk.png": make_executive_desk(),
        "prop_retro_sedan.png": make_retro_sedan(),
    }
    for name, img in textures.items():
        save_both(name, img)
        print(f"[TEX] {name:28s} {img.size}")


if __name__ == "__main__":
    main()
