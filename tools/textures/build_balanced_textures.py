#!/usr/bin/env python3
"""
Generates color-balanced, low-noise Neo-PS1 floor/wall textures for 3 distinct
maps AND crisp 64x64 pixel textures for props, climbable furniture, ramps,
and patrolling security hazards.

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
        # Heavily calm saturation & blend toward clean muted slate-navy so small props POP
        base = ImageEnhance.Color(base).enhance(0.24)
        base = ImageEnhance.Contrast(base).enhance(0.45)
        calm_bg = Image.new("RGB", (128, 128), (56, 70, 78))
        img = Image.blend(calm_bg, base, 0.28)
    else:
        img = Image.new("RGB", (128, 128), (56, 70, 78))

    # Subtle 32px woven carpet tile grid for crisp speed/distance perception while rolling
    d = ImageDraw.Draw(img)
    for p in range(0, 128, 32):
        d.line([(p, 0), (p, 127)], fill=(50, 62, 70), width=1)
        d.line([(0, p), (127, p)], fill=(50, 62, 70), width=1)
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
    img = Image.new("RGB", (64, 64), (174, 174, 164))
    d = ImageDraw.Draw(img)
    for gy in range(4):
        for gx in range(4):
            col = (180, 178, 166) if (gx + gy) % 2 == 0 else (158, 164, 156)
            d.rectangle([gx * 16, gy * 16, gx * 16 + 15, gy * 16 + 15], fill=col)
    # Single 1px soft grout seams (no harsh 2px double outlines)
    grout = (146, 148, 140)
    for p in range(0, 64, 16):
        d.line([(p, 0), (p, 63)], fill=grout)
        d.line([(0, p), (63, p)], fill=grout)
    return img


def make_office_carpet() -> Image.Image:
    """Calm corporate grey-blue 90s cubicle carpet tiles (64x64)."""
    img = Image.new("RGB", (64, 64), (82, 92, 102))
    px = img.load()
    for y in range(64):
        for x in range(64):
            tile = ((x // 32) + (y // 32)) % 2
            base_r, base_g, base_b = (84, 94, 104) if tile == 0 else (78, 88, 98)
            # Ultra-subtle matte micro-grain (no pinstripe moire)
            weave = (((x * 7 + y * 13) % 3) - 1)
            px[x, y] = (base_r + weave, base_g + weave, base_b + weave)
    d = ImageDraw.Draw(img)
    seam = (71, 80, 90)
    d.line([(0, 0), (63, 0)], fill=seam)
    d.line([(0, 32), (63, 32)], fill=seam)
    d.line([(0, 0), (0, 63)], fill=seam)
    d.line([(32, 0), (32, 63)], fill=seam)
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
            c = (178, 174, 166) if (gx + gy) % 2 == 0 else (166, 168, 166)
            d.rectangle([gx * 32, gy * 32, gx * 32 + 31, gy * 32 + 31], fill=c)
    # Soft 1px terrazzo seams
    grout = (150, 150, 146)
    for p in (0, 32):
        d.line([(p, 0), (p, 63)], fill=grout)
        d.line([(0, p), (63, p)], fill=grout)
    # Calm muted teal accent diamond at intersection
    d.polygon([(32, 28), (36, 32), (32, 36), (28, 32)], fill=(120, 152, 150))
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


# --- 5 NEW CLIMBABLE FURNITURE, RAMP & PATROL HAZARD ATLAS TEXTURES (64x64) ---


def make_furniture_wood() -> Image.Image:
    """90s oak/particleboard wood atlas for study_desk & coffee_table (64x64).
    Top half (y=0..31): warm oak tabletop with subtle horizontal grain & crisp bevel.
    Bottom half (y=32..63): recessed darker oak desk drawer fronts with brass/black handles.
    """
    img = Image.new("RGB", (64, 64), (176, 128, 76))
    px = img.load()

    # Top half (y=0..31): clean warm 90s oak tabletop with subtle horizontal wood grain
    for y in range(32):
        for x in range(64):
            grain = int(math.sin(y * 0.65 + math.sin(x * 0.12) * 1.4) * 6 + math.sin(y * 1.9) * 2)
            r = max(110, min(220, 176 + grain))
            g = max(76, min(176, 128 + int(grain * 0.78)))
            b = max(42, min(124, 76 + int(grain * 0.55)))
            px[x, y] = (r, g, b)

    # Bottom half (y=32..63): slightly darker oak wood base for drawer bank
    for y in range(32, 64):
        for x in range(64):
            grain = int(math.sin((y - 32) * 0.7 + math.sin(x * 0.14) * 1.2) * 5)
            r = max(92, min(190, 146 + grain))
            g = max(60, min(144, 100 + int(grain * 0.75)))
            b = max(32, min(96, 56 + int(grain * 0.55)))
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)
    # Crisp bevel border on top half (y=0..31)
    d.rectangle([0, 0, 63, 31], outline=(114, 76, 40))
    d.line([(1, 1), (62, 1)], fill=(204, 156, 100))
    d.line([(1, 1), (1, 30)], fill=(204, 156, 100))
    d.line([(1, 30), (62, 30)], fill=(138, 94, 52))
    d.line([(62, 1), (62, 30)], fill=(138, 94, 52))

    # Crisp frame & two recessed stacked drawer panels in bottom half (y=32..63)
    d.rectangle([0, 32, 63, 63], outline=(86, 54, 28))
    d.line([(1, 47), (62, 47)], fill=(72, 44, 22))
    d.line([(1, 48), (62, 48)], fill=(168, 120, 72))

    for y0, y1 in ((34, 46), (49, 61)):
        # Outer drawer lip bevel
        d.rectangle([3, y0, 60, y1], outline=(98, 62, 32))
        d.line([(4, y0), (59, y0)], fill=(172, 124, 74))
        d.line([(4, y0), (4, y1 - 1)], fill=(166, 118, 70))
        # Recessed inner drawer panel in slightly darker oak
        d.rectangle([6, y0 + 2, 57, y1 - 2], fill=(132, 88, 48))
        d.line([(6, y0 + 2), (57, y0 + 2)], fill=(96, 60, 30))
        d.line([(6, y0 + 2), (6, y1 - 2)], fill=(96, 60, 30))
        d.line([(6, y1 - 2), (57, y1 - 2)], fill=(156, 110, 64))
        d.line([(57, y0 + 2), (57, y1 - 2)], fill=(156, 110, 64))
        # Chunky dark brass/black drawer pull handle centered cleanly
        cy = (y0 + y1) // 2
        d.line([(22, cy + 2), (41, cy + 2)], fill=(74, 46, 22))
        d.rectangle([22, cy - 1, 41, cy + 1], fill=(34, 30, 26))
        d.line([(24, cy - 1), (39, cy - 1)], fill=(178, 142, 68))
        d.line([(27, cy - 1), (36, cy - 1)], fill=(210, 176, 96))

    return img


def make_counter_top() -> Image.Image:
    """90s kitchen counter & dining table atlas (64x64).
    Top half (y=0..31): speckled cream/beige Formica countertop with dark edge trim.
    Bottom-left (x=0..31, y=32..63): off-white/beige apartment cabinet doors & dark handles.
    Bottom-right (x=32..63, y=32..63): brushed stainless-steel / chrome finish.
    """
    img = Image.new("RGB", (64, 64), (224, 214, 194))
    px = img.load()

    # Top half (y=0..31): 90s speckled formica cream/beige with subtle muted teal/grey flecks
    for y in range(32):
        for x in range(64):
            h = (x * 37 + y * 73 + (x ^ y) * 19) % 41
            if h == 0:
                px[x, y] = (138, 168, 164)  # muted 90s teal fleck
            elif h in (7, 23):
                px[x, y] = (176, 172, 164)  # subtle warm grey fleck
            elif h in (14, 31):
                px[x, y] = (204, 192, 170)  # soft tan fleck
            else:
                px[x, y] = (224, 214, 194)

    d = ImageDraw.Draw(img)
    # Crisp dark edge trim around formica countertop
    d.rectangle([0, 0, 63, 31], outline=(92, 86, 78))
    d.line([(1, 1), (62, 1)], fill=(240, 234, 218))
    d.line([(1, 30), (62, 30)], fill=(194, 184, 166))

    # Bottom-left quadrant (x=0..31, y=32..63): off-white/beige cabinet doors
    d.rectangle([0, 32, 31, 63], fill=(216, 208, 190), outline=(116, 110, 100))
    # Center seam dividing left & right cabinet doors
    d.line([(15, 33), (15, 62)], fill=(104, 98, 88))
    d.line([(16, 33), (16, 62)], fill=(134, 128, 116))
    for dx0, dx1, hx in ((3, 12, 11), (19, 28, 19)):
        # Recessed cabinet door panel
        d.rectangle([dx0, 36, dx1, 59], fill=(204, 196, 178))
        d.line([(dx0, 36), (dx1, 36)], fill=(164, 156, 140))
        d.line([(dx0, 36), (dx0, 59)], fill=(164, 156, 140))
        d.line([(dx0, 59), (dx1, 59)], fill=(234, 228, 214))
        d.line([(dx1, 36), (dx1, 59)], fill=(234, 228, 214))
        # Dark metallic vertical cabinet pull handle
        d.line([(hx + 2, 43), (hx + 2, 51)], fill=(154, 148, 134))
        d.rectangle([hx, 42, hx + 1, 50], fill=(48, 52, 58))
        d.line([(hx, 43), (hx, 48)], fill=(142, 148, 156))

    # Bottom-right quadrant (x=32..63, y=32..63): brushed stainless-steel / chrome finish
    for y in range(32, 64):
        for x in range(32, 64):
            lx = x - 32
            ly = y - 32
            diag = lx * 0.72 + ly * 0.88
            sheen = math.sin(diag * 0.24) * 24 + math.sin(diag * 0.55) * 8
            brush = (((y * 11 + x * 3) % 3) - 1) * 3
            val = int(178 + sheen + brush)
            # Crisp subtle diagonal specular sheen line
            if 17 <= (lx + ly) <= 19:
                val += 28
            elif 38 <= (lx + ly) <= 39:
                val += 18
            r = max(124, min(238, val - 4))
            g = max(130, min(242, val))
            b = max(138, min(248, val + 6))
            px[x, y] = (r, g, b)
    d.rectangle([32, 32, 63, 63], outline=(118, 126, 136))

    return img


def make_vhs_rack() -> Image.Image:
    """90s video-store VHS rack atlas for vhs_shelf (64x64).
    Top-left (x=0..10, y=0..10): solid deep video-store navy-slate (28, 34, 62).
    Top header band (y=0..13): deep navy with bold neon-yellow/cyan marquee blocks & stripe.
    Lower area (y=14..63): 3 shelves packed with colorful high-contrast 90s VHS tape spines.
    """
    navy = (28, 34, 62)
    img = Image.new("RGB", (64, 64), navy)
    d = ImageDraw.Draw(img)

    # Top header band (y=0..13): keep x=0..10, y=0..10 strictly solid (28, 34, 62)!
    # Bold neon-yellow pixel-text blocks & cyan accent badge at x=13..60, y=3..8
    d.polygon([(13, 3), (17, 5), (13, 8)], fill=(32, 226, 224))
    # Stylized chunky pixel letter blocks ("NEW RELEASES" marquee rhythm)
    yellow = (255, 224, 52)
    shadow = (16, 20, 40)
    letter_spans = [
        (20, 23), (25, 27), (29, 32),  # "NEW"
        (35, 38), (40, 42), (44, 46), (48, 51), (53, 55), (57, 60),  # "RELEASES"
    ]
    for idx, (lx0, lx1) in enumerate(letter_spans):
        d.rectangle([lx0, 4, lx1, 9], fill=shadow)
        d.rectangle([lx0, 3, lx1, 8], fill=yellow)
        # Cut interior pixel notches so blocks read as crisp pixel typography
        if (lx1 - lx0) >= 3:
            d.point((lx0 + 1, 5 + (idx % 2)), fill=navy)
            d.point((lx0 + 2, 4 + ((idx + 1) % 2)), fill=navy)
        else:
            d.point((lx0 + 1, 5), fill=navy)

    # Full-width neon cyan & yellow marquee underline below y=10
    d.line([(0, 11), (63, 11)], fill=(32, 226, 224))
    d.line([(0, 12), (63, 12)], fill=(255, 224, 52))
    d.line([(0, 13), (63, 13)], fill=(14, 18, 36))

    # Lower area (y=14..63): dark cabinet interior + 3 neat horizontal VHS shelves
    d.rectangle([0, 14, 63, 63], fill=(16, 18, 32))
    # Side cabinet posts
    d.line([(0, 14), (0, 63)], fill=navy)
    d.line([(63, 14), (63, 63)], fill=navy)

    spine_palette = [
        ((216, 36, 52), (244, 98, 106), (248, 238, 212)),   # crimson + cream label
        ((242, 198, 42), (255, 232, 108), (28, 34, 62)),    # mustard yellow + navy label
        ((24, 196, 188), (94, 236, 228), (255, 232, 82)),   # electric teal + yellow label
        ((44, 96, 218), (104, 152, 248), (246, 242, 228)),  # cobalt blue + white label
        ((236, 228, 204), (252, 248, 236), (214, 42, 54)),  # retro cream + crimson label
        ((142, 64, 196), (192, 122, 236), (255, 222, 56)),  # violet + yellow label
    ]

    shelf_rows = [(15, 28, 29), (31, 44, 45), (47, 60, 61)]
    for row_idx, (ty0, ty1, bar_y) in enumerate(shelf_rows):
        prev_idx = -1
        for slot in range(12):
            sx0 = 2 + slot * 5
            sx1 = sx0 + 3  # 4px spine + 1px dark gap at sx0 + 4
            color_idx = (slot * 5 + row_idx * 7 + (slot // 3)) % len(spine_palette)
            if color_idx == prev_idx:
                color_idx = (color_idx + 2) % len(spine_palette)
            prev_idx = color_idx
            base_c, hi_c, lbl_c = spine_palette[color_idx]
            top_drop = 1 if (slot + row_idx * 2) % 4 == 0 else 0
            y_top = ty0 + top_drop
            d.rectangle([sx0, y_top, sx1, ty1], fill=base_c)
            d.line([(sx0, y_top), (sx0, ty1)], fill=hi_c)
            # Crisp contrasting title label block & bottom studio pip
            lbl_y = y_top + 2 + ((slot + row_idx) % 2)
            d.rectangle([sx0 + 1, lbl_y, sx1 - 1, lbl_y + 4], fill=lbl_c)
            d.rectangle([sx0 + 1, ty1 - 2, sx1 - 1, ty1 - 1], fill=lbl_c)
        # Horizontal shelf divider bar
        d.line([(1, bar_y), (62, bar_y)], fill=(58, 72, 118))
        d.line([(1, bar_y + 1), (62, bar_y + 1)], fill=navy)
    d.line([(0, 63), (63, 63)], fill=(18, 22, 42))

    # Guarantee top-left corner x=0..10, y=0..10 is strictly solid (28, 34, 62)
    d.rectangle([0, 0, 10, 10], fill=navy)
    return img


def make_ramp_cardboard() -> Image.Image:
    """Corrugated cardboard ramp with caution borders & upward chevrons (64x64).
    Chevrons point toward y=0 (v=0), matching uphill -Z on ramp_wedge.glb.
    """
    img = Image.new("RGB", (64, 64), (188, 142, 88))
    px = img.load()

    # Warm corrugated cardboard base with subtle horizontal ribs
    for y in range(64):
        rib = 6 if (y % 3 == 0) else (-4 if (y % 3 == 2) else 0)
        for x in range(64):
            grain = ((x * 5 + y * 11) % 3 - 1) * 2
            r = max(120, min(225, 188 + rib + grain))
            g = max(84, min(180, 142 + rib + grain))
            b = max(46, min(124, 88 + int((rib + grain) * 0.8)))
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)
    # Packing tape strips along top & bottom edges of cardboard deck
    for ty0, ty1 in ((0, 3), (60, 63)):
        d.rectangle([8, ty0, 55, ty1], fill=(214, 188, 138))
        d.line([(8, ty0), (55, ty0)], fill=(162, 122, 74))
        d.line([(8, ty1), (55, ty1)], fill=(162, 122, 74))

    # Yellow-and-black diagonal hazard/caution borders along left (x=0..6) & right (x=57..63)
    for y in range(64):
        for x in (*range(0, 7), *range(57, 64)):
            px[x, y] = (248, 206, 32) if ((x + y) // 4) % 2 == 0 else (26, 28, 32)
    d.line([(7, 0), (7, 63)], fill=(42, 32, 22))
    d.line([(56, 0), (56, 63)], fill=(42, 32, 22))

    # 3 bold UPWARD-pointing bright yellow/orange chevrons (pointing toward y=0 / v=0)
    outline_col = (34, 24, 16)
    orange_col = (248, 146, 24)
    yellow_col = (255, 228, 54)
    for ay in (7, 25, 43):
        # Dark outline silhouette
        outer_poly = [
            (31, ay - 2), (32, ay - 2),
            (51, ay + 10), (51, ay + 16),
            (32, ay + 5), (31, ay + 5),
            (12, ay + 16), (12, ay + 10),
        ]
        d.polygon(outer_poly, fill=outline_col)
        # Vibrant orange outer chevron body
        mid_poly = [
            (31, ay), (32, ay),
            (49, ay + 10), (49, ay + 14),
            (32, ay + 4), (31, ay + 4),
            (14, ay + 14), (14, ay + 10),
        ]
        d.polygon(mid_poly, fill=orange_col)
        # Bright sunlit yellow upper chevron crest
        inner_poly = [
            (31, ay), (32, ay),
            (48, ay + 10), (48, ay + 12),
            (32, ay + 2), (31, ay + 2),
            (15, ay + 12), (15, ay + 10),
        ]
        d.polygon(inner_poly, fill=yellow_col)

    return img


def make_patrol_bot() -> Image.Image:
    """90s security patrol-bot atlas for patrol_hazard (64x64).
    Top-left (x=0..31, y=0..31): glowing warning-red alert dome with specular highlight & dark crimson rim.
    Top-right (x=32..63, y=0..31): dark charcoal rubber bumper & chunky treaded wheel texture.
    Bottom half (x=0..63, y=32..63): industrial beige/steel chassis, dark optical visor/grill & hazard stripes.
    """
    img = Image.new("RGB", (64, 64), (188, 184, 168))
    px = img.load()
    d = ImageDraw.Draw(img)

    # Top-left quadrant (x=0..31, y=0..31): glowing warning-red alert dome
    d.rectangle([0, 0, 31, 31], fill=(238, 34, 42))
    d.rectangle([0, 4, 31, 20], fill=(255, 86, 68))
    # Subtle beacon lens vertical fresnel ribs
    for rx in range(2, 31, 5):
        d.line([(rx, 1), (rx, 25)], fill=(208, 28, 36))
    # Crisp hot-white & pink specular highlight cluster
    d.rectangle([6, 5, 14, 13], fill=(255, 164, 168))
    d.rectangle([7, 6, 12, 11], fill=(255, 248, 244))
    d.rectangle([18, 6, 20, 11], fill=(255, 178, 178))
    d.line([(19, 7), (19, 10)], fill=(255, 246, 242))
    # Dark crimson base rim along bottom edge of dome
    d.rectangle([0, 26, 31, 31], fill=(124, 16, 22))
    d.line([(0, 26), (31, 26)], fill=(184, 28, 34))
    d.line([(0, 31), (31, 31)], fill=(86, 12, 18))

    # Top-right quadrant (x=32..63, y=0..31): charcoal rubber bumper & chunky treaded wheels
    d.rectangle([32, 0, 63, 31], fill=(36, 38, 44))
    for ty in range(2, 29, 5):
        # Left tread column
        d.rectangle([33, ty, 45, ty + 2], fill=(58, 62, 68))
        d.line([(33, ty), (45, ty)], fill=(74, 78, 86))
        d.line([(33, ty + 3), (45, ty + 3)], fill=(22, 24, 28))
        # Staggered right tread column (+2px vertical offset)
        ry = ty + 2
        if ry + 2 <= 30:
            d.rectangle([49, ry, 62, ry + 2], fill=(58, 62, 68))
            d.line([(49, ry), (62, ry)], fill=(74, 78, 86))
            if ry + 3 <= 30:
                d.line([(49, ry + 3), (62, ry + 3)], fill=(22, 24, 28))
    # Center rubber channel & seam guard
    d.line([(47, 0), (47, 31)], fill=(24, 26, 30))
    d.line([(32, 0), (32, 31)], fill=(26, 28, 32))
    d.line([(32, 31), (63, 31)], fill=(26, 28, 32))

    # Bottom half (x=0..63, y=32..63): chunky 90s industrial beige/steel chassis
    d.rectangle([0, 32, 63, 54], fill=(188, 184, 168))
    # Top steel bevel trim
    d.line([(0, 32), (63, 32)], fill=(116, 120, 128))
    d.line([(0, 33), (63, 33)], fill=(154, 158, 166))
    d.line([(0, 34), (63, 34)], fill=(214, 210, 196))
    # Panel seams, corner rivets, and side cooling vents
    d.line([(10, 34), (10, 53)], fill=(138, 134, 122))
    d.line([(53, 34), (53, 53)], fill=(138, 134, 122))
    for rx, ry in ((3, 36), (3, 50), (59, 36), (59, 50)):
        d.rectangle([rx, ry, rx + 1, ry + 1], fill=(92, 90, 84))
    for vy in (40, 43, 46):
        d.line([(3, vy), (8, vy)], fill=(72, 74, 80))
        d.line([(55, vy), (60, vy)], fill=(72, 74, 80))

    # Dark front optical sensor visor & audio/vent grill
    d.rectangle([13, 36, 50, 45], fill=(54, 58, 66), outline=(34, 38, 44))
    d.rectangle([15, 38, 48, 43], fill=(20, 24, 32))
    # Glowing red security optical scanner eye/bar inside visor
    d.rectangle([22, 40, 41, 41], fill=(242, 38, 46))
    d.rectangle([28, 40, 35, 40], fill=(255, 166, 150))
    # Subtle glass glint
    d.line([(16, 38), (18, 38)], fill=(88, 106, 126))
    # Lower front speaker/sensor grill slats
    for gy in (47, 49, 51):
        d.line([(16, gy), (47, gy)], fill=(42, 46, 52))
        d.line([(16, gy + 1), (47, gy + 1)], fill=(152, 150, 140))

    # Bold yellow-and-black diagonal hazard caution stripe band across lower edge (y=54..63)
    d.line([(0, 54), (63, 54)], fill=(26, 28, 32))
    for y in range(55, 64):
        for x in range(64):
            px[x, y] = (248, 204, 32) if ((x + y) // 5) % 2 == 0 else (26, 28, 32)

    return img


# --- 8 NEW NEO-PS1 ENVIRONMENT PROP & ACCENT RUG TEXTURES ---


def _clamp8(v: int) -> int:
    return max(0, min(255, v))


def make_bookshelf() -> Image.Image:
    """90s oak/walnut bookshelf atlas (64x64).
    y=0..25: warm oak/walnut wood grain panel with crisp highlight/shadow bevel.
    y=26..31: slightly darker shaded wood tone for recessed shelf back panel.
    y=32..56: vibrant row of chunky 90s book spines across x=0..63 with title bands.
    y=57..63: warm cream paper page edges strip with subtle horizontal page lines.
    """
    img = Image.new("RGB", (64, 64), (154, 102, 58))
    px = img.load()

    # y=0..25: Warm 90s oak/walnut wood grain panel
    for y in range(26):
        for x in range(64):
            grain = int(
                math.sin(y * 0.68 + math.sin(x * 0.14) * 1.5) * 7
                + math.sin(y * 1.85 + x * 0.05) * 2
            )
            pore = -5 if ((x * 13 + y * 29) % 37 == 0) else 0
            r = _clamp8(154 + grain + pore)
            g = _clamp8(102 + int((grain + pore) * 0.76))
            b = _clamp8(58 + int((grain + pore) * 0.52))
            px[x, y] = (r, g, b)

    # y=26..31: Slightly darker shaded wood tone for recessed shelf back panel
    for y in range(26, 32):
        for x in range(64):
            grain = int(math.sin((y - 26) * 0.9 + math.sin(x * 0.16) * 1.1) * 4)
            r = _clamp8(104 + grain)
            g = _clamp8(66 + int(grain * 0.75))
            b = _clamp8(36 + int(grain * 0.55))
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)
    # Crisp edge highlight/shadow bevel on bookcase frame & shelf panel (y=0..25)
    d.rectangle([0, 0, 63, 25], outline=(92, 56, 28))
    d.line([(1, 1), (62, 1)], fill=(190, 138, 86))
    d.line([(1, 1), (1, 24)], fill=(184, 132, 82))
    d.line([(1, 24), (62, 24)], fill=(116, 72, 36))
    d.line([(62, 1), (62, 24)], fill=(116, 72, 36))

    # Subtle recessed shadow edges on back panel (y=26..31)
    d.line([(0, 26), (63, 26)], fill=(74, 46, 24))
    d.line([(0, 31), (63, 31)], fill=(80, 50, 26))

    # y=32..56: Dark shelf interior behind vibrant chunky 90s book spines
    d.rectangle([0, 32, 63, 56], fill=(24, 16, 12))

    # 12 books spanning x=0..63 with widths 3..6px and 1px dark separator gaps
    # (width, top_drop, base_rgb, hi_rgb, shade_rgb, band_rgb)
    books = [
        (5, 0, (196, 38, 46), (232, 84, 86), (144, 24, 30), (244, 206, 86)),    # crimson + gold
        (4, 2, (34, 58, 128), (78, 106, 182), (22, 38, 88), (244, 236, 210)),   # navy + cream
        (5, 1, (222, 174, 42), (248, 212, 94), (170, 128, 26), (34, 48, 92)),   # mustard + navy
        (4, 0, (36, 114, 62), (76, 158, 100), (24, 78, 42), (244, 208, 88)),    # forest green + gold
        (3, 2, (234, 224, 196), (250, 246, 230), (192, 180, 152), (194, 40, 46)),  # cream + crimson
        (6, 0, (118, 46, 114), (164, 88, 160), (80, 28, 78), (246, 208, 92)),   # plum + gold
        (4, 1, (34, 134, 136), (78, 180, 180), (22, 92, 96), (246, 238, 214)),  # teal + cream
        (5, 2, (196, 92, 54), (232, 134, 90), (144, 62, 34), (246, 236, 208)),  # terracotta + cream
        (4, 0, (38, 66, 138), (82, 114, 188), (24, 44, 96), (244, 208, 84)),    # navy + gold
        (5, 1, (186, 34, 52), (224, 78, 94), (134, 22, 36), (246, 238, 214)),   # crimson + cream
        (3, 2, (40, 122, 68), (82, 166, 108), (26, 84, 46), (244, 206, 86)),    # forest green + gold
        (4, 0, (216, 166, 42), (244, 204, 92), (164, 122, 26), (94, 36, 90)),   # mustard + plum
    ]
    cx = 0
    for idx, (w, drop, base_c, hi_c, sh_c, band_c) in enumerate(books):
        x0 = cx
        x1 = min(62, cx + w - 1)
        y0 = 32 + drop
        y1 = 56
        # Book spine body with crisp left highlight & right shadow edge
        d.rectangle([x0, y0, x1, y1], fill=base_c)
        d.line([(x0, y0), (x0, y1)], fill=hi_c)
        if w >= 4:
            d.line([(x1, y0), (x1, y1)], fill=sh_c)
        # Crisp top spine cap highlight
        d.line([(x0, y0), (x1, y0)], fill=hi_c)
        # Crisp gold/cream horizontal title bands on spines
        by1 = y0 + 3 + (idx % 2)
        d.line([(x0, by1), (x1, by1)], fill=band_c)
        if w >= 5:
            d.line([(x0, by1 + 2), (x1, by1 + 2)], fill=band_c)
            # Mid-spine decorative title plate
            d.rectangle([x0 + 1, by1 + 5, x1 - 1, by1 + 8], fill=band_c)
        elif w == 4:
            d.line([(x0, by1 + 2), (x1, by1 + 2)], fill=band_c)
            d.line([(x0 + 1, by1 + 6), (x1 - 1, by1 + 6)], fill=band_c)
        else:
            d.line([(x0, by1 + 3), (x1, by1 + 3)], fill=band_c)
        # Bottom publisher band
        d.line([(x0, y1 - 3), (x1, y1 - 3)], fill=band_c)
        cx = x1 + 2  # leaves 1px dark gap at x1 + 1

    # y=57..63: Warm cream paper page edges strip with subtle horizontal page lines
    page_rows = [
        (194, 182, 154),
        (236, 226, 198),
        (220, 208, 178),
        (240, 232, 204),
        (214, 202, 172),
        (236, 226, 198),
        (198, 186, 158),
    ]
    for offset, (pr, pg, pb) in enumerate(page_rows):
        y = 57 + offset
        for x in range(64):
            n = ((x * 7 + y * 11) % 3 - 1) * 2
            px[x, y] = (_clamp8(pr + n), _clamp8(pg + n), _clamp8(pb + n))

    return img


def make_file_cabinet() -> Image.Image:
    """90s industrial matte steel file cabinet atlas (64x64).
    Left half (x=0..31):
      y=0..31: putty-grey/warm-beige matte painted steel panel with bevel & seam.
      y=32..63: brushed dark chrome/gunmetal metallic strip for drawer handles.
    Right half (x=32..63):
      y=0..63: complete 3-drawer stack (y=0..20, 21..41, 42..63) with steel bevels,
               centered index-card label holders, and dark metallic pull handles.
    """
    img = Image.new("RGB", (64, 64), (176, 174, 164))
    px = img.load()

    # Top-left (x=0..31, y=0..31): Putty-grey/warm-beige matte painted steel panel
    for y in range(32):
        for x in range(32):
            grain = ((x * 11 + y * 17) % 3 - 1) * 2
            shade = int((16 - y) * 0.25)
            px[x, y] = (
                _clamp8(176 + grain + shade),
                _clamp8(174 + grain + shade),
                _clamp8(164 + grain + shade),
            )

    # Bottom-left (x=0..31, y=32..63): Brushed dark chrome/gunmetal metallic strip
    for y in range(32, 64):
        ly = y - 32
        # Horizontal metallic cylinder reflection profile
        if ly <= 4:
            base_v = 56 + ly * 7
        elif ly <= 10:
            base_v = 84 + (ly - 4) * 16
        elif ly <= 14:
            base_v = 180 - (ly - 10) * 14
        elif ly <= 22:
            base_v = 124 - (ly - 14) * 9
        else:
            base_v = 52 + (ly - 22) * 4
        for x in range(32):
            brush = (((x * 5 + y * 19) % 5) - 2) * 3
            v = base_v + brush
            px[x, y] = (_clamp8(v - 6), _clamp8(v - 2), _clamp8(v + 6))

    d = ImageDraw.Draw(img)

    # Crisp bevel & subtle industrial sheet-metal seam on top-left steel panel
    d.rectangle([0, 0, 31, 31], outline=(114, 114, 106))
    d.line([(1, 1), (30, 1)], fill=(208, 206, 196))
    d.line([(1, 1), (1, 30)], fill=(204, 202, 192))
    d.line([(1, 30), (30, 30)], fill=(142, 140, 132))
    d.line([(30, 1), (30, 30)], fill=(142, 140, 132))
    # Subtle stamped side seam
    d.line([(2, 15), (29, 15)], fill=(154, 152, 144))
    d.line([(2, 16), (29, 16)], fill=(192, 190, 180))

    # Crisp border on bottom-left brushed gunmetal handle texture
    d.rectangle([0, 32, 31, 63], outline=(36, 40, 48))
    d.line([(1, 33), (30, 33)], fill=(118, 126, 138))
    d.line([(1, 62), (30, 62)], fill=(44, 48, 56))

    # Right half (x=32..63, y=0..63): Complete 3-drawer steel front stack
    d.rectangle([32, 0, 63, 63], fill=(92, 92, 86))
    drawer_ranges = [(0, 20), (21, 41), (42, 63)]
    for idx, (y0, y1) in enumerate(drawer_ranges):
        # Outer cabinet channel / dark recessed seam at drawer bottom
        face_top = y0 + 1
        face_bot = y1 - 1 if idx < 2 else y1 - 2
        # Matte steel drawer face with subtle vertical shading
        for y in range(face_top, face_bot + 1):
            t = (y - face_top) / max(1, (face_bot - face_top))
            delta = int((0.5 - t) * 10)
            for x in range(34, 62):
                grain = ((x * 7 + y * 13) % 3 - 1) * 2
                px[x, y] = (
                    _clamp8(176 + delta + grain),
                    _clamp8(174 + delta + grain),
                    _clamp8(164 + delta + grain),
                )
        # Crisp steel bevel around each drawer front
        d.line([(34, face_top), (61, face_top)], fill=(210, 208, 198))
        d.line([(34, face_top), (34, face_bot)], fill=(202, 200, 190))
        d.line([(34, face_bot), (61, face_bot)], fill=(128, 126, 118))
        d.line([(61, face_top), (61, face_bot)], fill=(128, 126, 118))
        # Dark recessed drawer separator seam
        d.line([(33, y1), (62, y1)], fill=(46, 48, 52))
        if idx == 0:
            d.line([(33, 0), (62, 0)], fill=(72, 72, 68))

        # Centered metal index-card label holder (upper half of drawer)
        ly0 = face_top + 2
        ly1 = face_top + 7
        d.rectangle([41, ly0, 54, ly1], fill=(72, 76, 84))
        d.line([(41, ly1 + 1), (54, ly1 + 1)], fill=(196, 194, 184))
        d.rectangle([43, ly0 + 1, 52, ly1 - 1], fill=(244, 242, 232))
        # Tiny typed index lines on white card
        d.line([(44, ly0 + 2), (51, ly0 + 2)], fill=(96, 100, 110))
        d.line([(44, ly0 + 4), (49, ly0 + 4)], fill=(128, 132, 140))

        # Crisp dark metallic pull handle bar below label holder
        hy0 = face_top + 10
        hy1 = face_top + 13
        # Cast shadow underneath handle
        d.line([(39, hy1 + 1), (56, hy1 + 1)], fill=(104, 104, 98))
        # Handle brackets & gunmetal bar
        d.rectangle([38, hy0, 57, hy1], fill=(42, 46, 54))
        d.rectangle([38, hy0, 40, hy1], fill=(32, 36, 42))
        d.rectangle([55, hy0, 57, hy1], fill=(32, 36, 42))
        # Crisp chrome specular highlight along upper edge of handle bar
        d.line([(40, hy0 + 1), (55, hy0 + 1)], fill=(176, 184, 196))
        d.line([(42, hy0 + 1), (53, hy0 + 1)], fill=(208, 216, 226))
        d.line([(40, hy1 - 1), (55, hy1 - 1)], fill=(66, 72, 82))

    # Crisp dark outer side rails on drawer stack
    d.line([(32, 0), (32, 63)], fill=(64, 64, 60))
    d.line([(63, 0), (63, 63)], fill=(64, 64, 60))
    d.line([(32, 63), (63, 63)], fill=(54, 54, 50))
    return img


def make_plant_ficus() -> Image.Image:
    """90s potted ficus plant atlas (64x64).
    x=0..43, y=0..31: lush faceted retro green ficus foliage with pale-lime midrib & veins.
    x=44..63, y=0..31: warm woody bark-brown trunk with subtle vertical grain streaks.
    x=0..43, y=32..63: warm baked terracotta clay with rim highlight & shadow band (y=34..37).
    x=44..63, y=32..63: dark rich potting soil brown with tiny pale perlite specks.
    """
    img = Image.new("RGB", (64, 64), (24, 72, 40))
    px = img.load()
    d = ImageDraw.Draw(img)

    # Upper-left (x=0..43, y=0..31): Lush faceted retro green ficus foliage
    # Deep forest-green layered canopy background so every UV pixel has lush foliage depth
    for y in range(32):
        for x in range(44):
            edge_dist = min(x, 43 - x, y, 31 - y)
            mottle = ((x * 5 + y * 9) % 4 - 1) * 4
            if edge_dist <= 2:
                px[x, y] = (_clamp8(18 + mottle), _clamp8(56 + mottle), _clamp8(32 + mottle))
            else:
                px[x, y] = (_clamp8(26 + mottle), _clamp8(82 + mottle), _clamp8(44 + mottle))

    # Secondary overlapping background leaves in rich emerald/forest
    bg_leaves = [
        [(2, 8), (11, 2), (19, 10), (13, 21), (3, 18)],
        [(25, 9), (33, 2), (41, 8), (40, 19), (30, 21)],
        [(3, 29), (11, 19), (21, 24), (16, 30)],
        [(23, 24), (33, 19), (41, 29), (28, 30)],
    ]
    for poly in bg_leaves:
        d.polygon(poly, fill=(32, 106, 52), outline=(18, 56, 32))

    # Hero faceted central ficus leaf with rich emerald & bright jade halves
    left_half = [(21, 2), (12, 7), (7, 16), (11, 25), (21, 29)]
    right_half = [(22, 2), (31, 7), (36, 16), (32, 25), (22, 29)]
    d.polygon(left_half, fill=(52, 148, 72), outline=(18, 60, 34))
    d.polygon(right_half, fill=(38, 122, 58), outline=(18, 60, 34))
    # Bright jade upper-left sunlit facet
    d.polygon([(21, 4), (13, 8), (9, 15), (21, 14)], fill=(68, 168, 82))
    # Mid emerald right-upper highlight facet
    d.polygon([(22, 5), (30, 9), (33, 15), (22, 15)], fill=(48, 140, 68))

    # Crisp pale-lime central midrib vein + angled lateral veins
    midrib = (156, 218, 102)
    vein_hi = (118, 190, 86)
    vein_sh = (28, 92, 46)
    d.line([(21, 4), (21, 28)], fill=midrib)
    d.line([(22, 10), (22, 28)], fill=(124, 194, 88))
    for vy, span in ((9, 6), (14, 10), (19, 10), (24, 7)):
        # Left angled veins
        d.line([(20, vy), (20 - span, vy - 3)], fill=vein_hi)
        d.line([(20, vy + 1), (20 - span, vy - 2)], fill=vein_sh)
        # Right angled veins
        d.line([(23, vy), (23 + span, vy - 3)], fill=vein_hi)
        d.line([(23, vy + 1), (23 + span, vy - 2)], fill=vein_sh)
    # Flanking small midrib veins on side leaves
    d.line([(6, 14), (12, 6)], fill=(104, 174, 78))
    d.line([(37, 14), (32, 6)], fill=(104, 174, 78))

    # Upper-right (x=44..63, y=0..31): Warm woody bark-brown trunk texture
    for y in range(32):
        for x in range(44, 64):
            lx = x - 44
            ridge = math.sin(lx * 1.15 + math.sin(y * 0.28) * 1.1)
            streak = int(ridge * 16) + (((x * 13 + y * 5) % 5) - 2) * 3
            if (lx in (4, 11, 16)) and ((y + lx) % 4 != 0):
                streak -= 16  # deep vertical bark crevice
            r = _clamp8(106 + streak)
            g = _clamp8(72 + int(streak * 0.72))
            b = _clamp8(46 + int(streak * 0.52))
            px[x, y] = (r, g, b)

    # Lower-left (x=0..43, y=32..63): Warm baked terracotta clay (~198, 102, 62)
    for y in range(32, 64):
        for x in range(44):
            clay_n = (((x * 17 + y * 31) % 5) - 2) * 2
            speck = -10 if ((x * 23 + y * 41) % 37 == 0) else 0
            # Subtle cylindrical curvature shading across pot width
            curve = int(math.sin((x / 43.0) * math.pi) * 10) - 4
            r, g, b = 198, 102, 62
            if y == 32:
                # Warm sunlit top clay rim highlight
                r, g, b = 228, 138, 94
            elif y == 33:
                r, g, b = 214, 120, 78
            elif y == 34:
                # Crisp under-rim shadow band (y=34..37)
                r, g, b = 136, 62, 36
            elif y == 35:
                r, g, b = 148, 70, 42
            elif y == 36:
                r, g, b = 166, 82, 48
            elif y == 37:
                r, g, b = 182, 92, 54
            elif y >= 61:
                # Subtle grounded darker clay base
                r, g, b = 160, 78, 46
            px[x, y] = (
                _clamp8(r + curve + clay_n + speck),
                _clamp8(g + int(curve * 0.65) + clay_n + speck),
                _clamp8(b + int(curve * 0.45) + clay_n + speck),
            )

    # Lower-right (x=44..63, y=32..63): Dark rich potting soil brown (~58, 42, 30) + perlite specks
    for y in range(32, 64):
        for x in range(44, 64):
            clump = (((x * 19 + y * 29 + (x ^ y) * 7) % 7) - 3) * 4
            px[x, y] = (
                _clamp8(58 + clump),
                _clamp8(42 + int(clump * 0.78)),
                _clamp8(30 + int(clump * 0.62)),
            )
    # Tiny crisp pale perlite specks in soil
    perlite_pts = [
        (46, 35), (53, 34), (60, 37), (49, 40), (57, 42),
        (45, 46), (52, 47), (61, 45), (48, 52), (56, 51),
        (60, 56), (46, 58), (53, 59), (58, 61), (50, 36),
    ]
    for idx, (sx, sy) in enumerate(perlite_pts):
        col = (218, 210, 190) if idx % 2 == 0 else (182, 172, 152)
        px[sx, sy] = col
        if idx % 3 == 0 and sx + 1 <= 62:
            px[sx + 1, sy] = (164, 154, 134)

    return img


def make_floor_lamp() -> Image.Image:
    """90s standing floor lamp atlas (64x64).
    y=0..31: warm glowing cream/amber pleated fabric lampshade with 4px pleats & brown trim.
    x=0..31, y=32..63: warm antique brushed brass with vertical specular stripe.
    x=32..63, y=32..63: dark oiled bronze/espresso metal with soft brushed sheen.
    """
    img = Image.new("RGB", (64, 64), (248, 214, 128))
    px = img.load()

    # Upper half (y=0..31): Warm glowing cream/amber pleated fabric lampshade
    for y in range(3, 29):
        # Smooth sunlit honey-amber glow intensifying toward lower-middle (y=18..24)
        # Top (y=3): warm cream-ivory -> mid-lower (y=20): glowing honey-amber (255,228,152)->(246,194,96)
        t = (y - 3) / 25.0
        glow = math.exp(-((t - 0.68) ** 2) / 0.14)
        base_r = int(242 + 13 * glow - 6 * max(0.0, t - 0.85))
        base_g = int(226 - 32 * t + 18 * glow)
        base_b = int(172 - 76 * t + 16 * glow)
        for x in range(64):
            # Subtle vertical pleats every 4px
            p = x % 4
            if p == 0:
                dr, dg, db = -16, -20, -24
            elif p == 1:
                dr, dg, db = 2, 0, -2
            elif p == 2:
                dr, dg, db = 12, 10, 8
            else:
                dr, dg, db = -6, -8, -10
            weave = ((y % 2) * 2 - 1) * 2
            px[x, y] = (
                _clamp8(base_r + dr + weave),
                _clamp8(base_g + dg + weave),
                _clamp8(base_b + db + weave),
            )

    # Crisp warm brown fabric trim bands along y=0..2 and y=29..31
    for x in range(64):
        stitch = (x % 3 == 0)
        # Top trim y=0..2
        px[x, 0] = (94, 58, 32)
        px[x, 1] = (166, 118, 68) if stitch else (134, 88, 48)
        px[x, 2] = (108, 68, 36)
        # Bottom trim y=29..31
        px[x, 29] = (108, 68, 36)
        px[x, 30] = (166, 118, 68) if stitch else (134, 88, 48)
        px[x, 31] = (92, 56, 30)

    # Bottom-left (x=0..31, y=32..63): Warm antique brushed brass (~198, 162, 74)
    for y in range(32, 64):
        for x in range(32):
            # Cylindrical vertical metallic reflection with crisp specular highlight at x=10..13
            cyl = math.sin((x / 31.0) * math.pi)
            r = int(134 + cyl * 72)
            g = int(102 + cyl * 66)
            b = int(42 + cyl * 36)
            # Crisp vertical specular highlight stripe
            if x in (11, 12):
                r, g, b = 254, 240, 174
            elif x in (10, 13):
                r, g, b = 236, 208, 118
            elif x in (23, 24):
                r, g, b = _clamp8(r + 22), _clamp8(g + 20), _clamp8(b + 14)
            elif x in (4, 5):
                r, g, b = _clamp8(r - 20), _clamp8(g - 18), _clamp8(b - 10)
            brush = (((y * 13 + x * 3) % 3) - 1) * 3
            px[x, y] = (_clamp8(r + brush), _clamp8(g + brush), _clamp8(b + int(brush * 0.7)))

    # Bottom-right (x=32..63, y=32..63): Dark oiled bronze/espresso metal (~58, 48, 42)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            # Soft brushed metallic sheen wave
            sheen = math.sin((lx * 0.22 + ly * 0.14)) * 14 + math.cos((lx - ly) * 0.18) * 6
            # Subtle lathe-turned radial/horizontal brush grain
            brush = (((y * 11 + x * 5) % 3) - 1) * 2
            spec = 16 if 18 <= (lx + ly) <= 21 else 0
            r = _clamp8(int(58 + sheen + brush + spec))
            g = _clamp8(int(48 + sheen * 0.85 + brush + int(spec * 0.85)))
            b = _clamp8(int(42 + sheen * 0.75 + brush + int(spec * 0.72)))
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)
    # Subtle dark bevel rim on bronze base swatch
    d.rectangle([32, 32, 63, 63], outline=(38, 30, 26))
    return img


def make_trash_bin() -> Image.Image:
    """90s office wastebasket & crumpled notebook paper atlas (64x64).
    y=0..21: crumpled white/off-white lined notebook paper with angular crease facets & faint blue lines.
    y=22..63: dark charcoal-slate ribbed plastic wastebasket with top lip (y=22..26),
              vertical ribs every 6px, and darker base rim.
    """
    img = Image.new("RGB", (64, 64), (240, 238, 228))
    px = img.load()
    d = ImageDraw.Draw(img)

    # Top band (y=0..21): Crumpled white/off-white notebook paper with angular grey crease facets
    facets = [
        ([(0, 0), (15, 0), (10, 11), (0, 14)], (246, 244, 236)),
        ([(15, 0), (31, 0), (26, 9), (10, 11)], (216, 216, 210)),
        ([(31, 0), (47, 0), (42, 12), (26, 9)], (244, 242, 232)),
        ([(47, 0), (63, 0), (63, 11), (53, 13), (42, 12)], (206, 206, 200)),
        ([(0, 14), (10, 11), (19, 21), (0, 21)], (198, 200, 196)),
        ([(10, 11), (26, 9), (34, 21), (19, 21)], (242, 240, 230)),
        ([(26, 9), (42, 12), (48, 21), (34, 21)], (188, 190, 188)),
        ([(42, 12), (53, 13), (63, 21), (48, 21)], (246, 244, 234)),
        ([(53, 13), (63, 11), (63, 21)], (212, 212, 206)),
    ]
    for poly, col in facets:
        d.polygon(poly, fill=col)

    # Faint blue horizontal ruled notebook lines slightly offset per crease facet
    for y in range(22):
        for x in range(64):
            # Subtle vertical wave shift to mimic crumpled ruled paper
            shift = 1 if (14 <= x <= 28 or 44 <= x <= 56) else 0
            if (y + shift) % 4 == 2:
                r, g, b = px[x, y]
                px[x, y] = (_clamp8(r - 36), _clamp8(g - 14), _clamp8(b + 12))
            # Subtle faint pink/red notebook margin line fragment
            if x == 12 and y <= 14:
                r, g, b = px[x, y]
                px[x, y] = (_clamp8(r + 8), _clamp8(g - 28), _clamp8(b - 24))

    # Crisp angular fold crease edges on crumpled paper
    crease_edges = [
        ((15, 0), (10, 11)), ((10, 11), (0, 14)), ((10, 11), (19, 21)),
        ((26, 9), (10, 11)), ((31, 0), (26, 9)), ((26, 9), (34, 21)),
        ((26, 9), (42, 12)), ((47, 0), (42, 12)), ((42, 12), (48, 21)),
        ((42, 12), (53, 13)), ((53, 13), (63, 11)), ((53, 13), (63, 21)),
    ]
    for p0, p1 in crease_edges:
        d.line([p0, p1], fill=(146, 150, 154))

    # Lower body (y=22..63): Dark charcoal-slate ribbed plastic wastebasket (~52, 56, 64)
    for y in range(22, 64):
        for x in range(64):
            mottle = ((x * 7 + y * 13) % 3 - 1) * 2
            if y == 22:
                # Moulded top lip ridge highlight
                r, g, b = 98, 104, 116
            elif y == 23:
                r, g, b = 78, 84, 96
            elif y == 24:
                r, g, b = 66, 70, 80
            elif y == 25:
                r, g, b = 46, 50, 58
            elif y == 26:
                # Crisp under-lip shadow
                r, g, b = 28, 30, 36
            elif y == 60:
                # Subtle darker base rim transition
                r, g, b = 42, 46, 54
            elif y in (61, 62):
                r, g, b = 36, 40, 46
            elif y == 63:
                r, g, b = 26, 28, 34
            else:
                # Main charcoal-slate body with crisp vertical reinforcement ribs every 6px
                rib_pos = x % 6
                if rib_pos == 1:
                    r, g, b = 76, 82, 94   # crisp rib specular highlight
                elif rib_pos == 2:
                    r, g, b = 60, 64, 74   # rib crest body
                elif rib_pos == 3:
                    r, g, b = 34, 38, 44   # recessed rib shadow
                else:
                    r, g, b = 52, 56, 64   # matte plastic wall
                # Gentle darkening toward the base
                depth = int((y - 27) * 0.22)
                r -= depth
                g -= depth
                b -= depth
            px[x, y] = (_clamp8(r + mottle), _clamp8(g + mottle), _clamp8(b + mottle))

    return img


def make_sofa_teal() -> Image.Image:
    """90s vintage teal-plum corded fabric sofa & espresso feet atlas (64x64).
    y=0..47: deep retro teal (~46, 108, 112) fine vertical corduroy, plum flecks & stitched piping.
    x=0..31, y=48..63: deeper teal-plum corded base/skirt fabric with subtle piping line.
    x=32..63, y=48..63: dark espresso walnut wood grain for the 4 sofa stub feet.
    """
    img = Image.new("RGB", (64, 64), (46, 108, 112))
    px = img.load()

    # Main fabric (y=0..47): Cozy deep retro teal corduroy with woven plum/mauve accent flecks
    for y in range(48):
        for x in range(64):
            rib = x % 3
            if rib == 0:
                dr, dg, db = -10, -16, -16  # corduroy groove
            elif rib == 1:
                dr, dg, db = 8, 12, 12      # plush cord crest
            else:
                dr, dg, db = 2, 4, 4        # mid cord slope
            fuzz = ((x * 5 + y * 11) % 3 - 1) * 2
            # Subtle woven plum/mauve accent flecks
            h = (x * 29 + y * 47 + (x ^ y) * 13) % 31
            if h == 0 and rib != 0:
                r, g, b = 104, 68, 98
            elif h == 11 and rib == 2:
                r, g, b = 82, 74, 102
            else:
                r = 46 + dr + fuzz
                g = 108 + dg + fuzz
                b = 112 + db + fuzz
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)
    # Clean stitched seam/piping border on main cushion fabric (y=0..47)
    d.rectangle([0, 0, 63, 47], outline=(26, 62, 66))
    d.rectangle([1, 1, 62, 46], outline=(74, 142, 146))
    d.rectangle([2, 2, 61, 45], outline=(32, 74, 78))
    # Subtle top-stitch dashes inset along border
    stitch_col = (94, 148, 150)
    for sx in range(4, 60, 4):
        d.line([(sx, 4), (sx + 1, 4)], fill=stitch_col)
        d.line([(sx, 43), (sx + 1, 43)], fill=stitch_col)
    for sy in range(6, 42, 4):
        d.line([(4, sy), (4, sy + 1)], fill=stitch_col)
        d.line([(59, sy), (59, sy + 1)], fill=stitch_col)

    # Bottom-left (x=0..31, y=48..63): Deeper teal-plum corded base/skirt fabric with piping
    for y in range(48, 64):
        for x in range(32):
            rib = x % 3
            if rib == 0:
                dr, dg, db = -8, -12, -12
            elif rib == 1:
                dr, dg, db = 6, 10, 10
            else:
                dr, dg, db = 1, 3, 3
            h = (x * 23 + y * 41) % 27
            if h == 0 and rib != 0:
                r, g, b = 86, 56, 84
            else:
                r, g, b = 36 + dr, 82 + dg, 88 + db
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
    # Subtle piping cord along top of skirt & clean hem at bottom
    d.line([(0, 48), (31, 48)], fill=(22, 52, 58))
    d.line([(0, 49), (31, 49)], fill=(68, 126, 130))
    d.line([(0, 50), (31, 50)], fill=(26, 60, 66))
    d.line([(0, 62), (31, 62)], fill=(28, 64, 70))
    d.line([(0, 63), (31, 63)], fill=(20, 46, 52))

    # Bottom-right (x=32..63, y=48..63): Dark espresso walnut wood grain for 4 sofa stub feet
    for y in range(48, 64):
        for x in range(32, 64):
            lx = x - 32
            ly = y - 48
            grain = int(math.sin(lx * 0.72 + math.sin(ly * 0.35) * 1.4) * 10 + math.sin(lx * 1.9) * 3)
            r = _clamp8(58 + grain)
            g = _clamp8(36 + int(grain * 0.68))
            b = _clamp8(24 + int(grain * 0.50))
            px[x, y] = (r, g, b)
    d.rectangle([32, 48, 63, 63], outline=(32, 18, 12))
    d.line([(33, 49), (62, 49)], fill=(86, 56, 38))
    d.line([(33, 49), (33, 62)], fill=(80, 52, 34))

    return img


def make_magazine() -> Image.Image:
    """Bold 90s glossy gaming magazine cover atlas (64x64).
    x=0..55, y=0..63: electric cobalt-indigo glossy cover, neon-yellow masthead (y=3..14),
                      neon cyan/hot-pink 3D hero emblem (y=17..45), yellow/red starburst
                      callout badge, and tiny white barcode box bottom-left (y=50..60).
    x=56..63, y=0..63: stacked white/cream glossy paper edges with fine horizontal page lines.
    """
    img = Image.new("RGB", (64, 64), (24, 34, 114))
    px = img.load()

    # Cover glossy cobalt-indigo backdrop (x=0..55, y=0..63) with diagonal gloss sheen
    for y in range(64):
        for x in range(56):
            t = y / 63.0
            r = int(28 - 10 * t)
            g = int(42 - 18 * t)
            b = int(134 - 44 * t)
            # Subtle diagonal glossy magazine lamination sheen
            diag = x + y
            if 34 <= diag <= 41:
                r += 16
                g += 22
                b += 34
            elif 76 <= diag <= 80:
                r += 10
                g += 14
                b += 22
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)
    # Crisp magazine cover outer trim & electric-cyan accent frame
    d.rectangle([0, 0, 55, 63], outline=(12, 16, 54))
    d.line([(1, 1), (54, 1)], fill=(66, 128, 224))
    d.line([(1, 1), (1, 62)], fill=(66, 128, 224))

    # Bright neon-yellow bold masthead headline banner across top (y=3..14)
    d.rectangle([4, 4, 53, 15], fill=(12, 14, 42))  # drop shadow
    d.rectangle([3, 3, 52, 14], fill=(255, 226, 42))
    d.line([(3, 3), (52, 3)], fill=(255, 248, 158))  # top gloss edge
    d.line([(3, 14), (52, 14)], fill=(238, 42, 82))  # hot-red underline accent

    # Crisp chunky 5x7 pixel letter blocks inside masthead ("ZAP96!" / bold 90s blocks)
    glyphs = [
        # 5x7 bitmaps for "G A M E 9 6"
        ("11111", "10000", "10111", "10001", "11111"),
        ("01110", "10001", "11111", "10001", "10001"),
        ("10001", "11011", "10101", "10001", "10001"),
        ("11111", "10000", "11110", "10000", "11111"),
        ("11111", "10001", "11111", "00001", "11111"),
        ("11111", "10000", "11111", "10001", "11111"),
    ]
    gx_start = 6
    for idx, glyph in enumerate(glyphs):
        gx0 = gx_start + idx * 7 + (2 if idx >= 4 else 0)
        ink = (224, 28, 64) if idx >= 4 else (18, 20, 62)
        for row_i, row_str in enumerate(glyph):
            for col_i, ch in enumerate(row_str):
                if ch == "1":
                    px[gx0 + col_i, 6 + row_i] = ink
                    if row_i == 4:
                        px[gx0 + col_i, 11] = ink  # chunky bold 6px height feel

    # Subtle 90s retro perspective grid behind hero emblem (y=35..46)
    for gy in (37, 40, 43, 46):
        d.line([(3, gy), (52, gy)], fill=(38, 66, 162))
    for vx in (8, 18, 28, 38, 48):
        d.line([(27 + (vx - 27) // 2, 35), (vx, 46)], fill=(38, 66, 162))

    # Punchy neon cyan/hot-pink retro 3D-style hero graphic emblem in center (y=17..45)
    # Deep shadow backing
    d.polygon([(27, 17), (43, 30), (27, 45), (11, 30)], fill=(12, 14, 48))
    # Top-left hot-pink facet
    d.polygon([(27, 18), (13, 30), (27, 30)], fill=(255, 52, 146))
    # Top-right electric cyan facet
    d.polygon([(27, 18), (41, 30), (27, 30)], fill=(28, 236, 238))
    # Bottom-left deep magenta-plum facet
    d.polygon([(13, 30), (27, 44), (27, 30)], fill=(176, 28, 124))
    # Bottom-right rich cyan-cobalt facet
    d.polygon([(41, 30), (27, 44), (27, 30)], fill=(18, 148, 208))
    # Inner glowing white/ice-cyan 3D core diamond
    d.polygon([(27, 23), (33, 30), (27, 37), (21, 30)], fill=(255, 248, 252))
    d.polygon([(27, 25), (31, 30), (27, 35), (23, 30)], fill=(255, 224, 52))
    # Crisp 3D specular edge highlights
    d.line([(27, 18), (13, 30)], fill=(255, 164, 206))
    d.line([(27, 18), (41, 30)], fill=(186, 255, 255))
    d.line([(27, 18), (27, 44)], fill=(255, 255, 255))

    # Yellow/red star-burst callout badge on mid-right (x=35..53, y=32..49)
    cx_b, cy_b = 44, 41
    outer_star = []
    inner_star = []
    for i in range(16):
        ang = (i * math.pi) / 8.0
        r_out = 9.0 if i % 2 == 0 else 5.2
        r_in = 6.2 if i % 2 == 0 else 3.4
        outer_star.append((int(round(cx_b + math.cos(ang) * r_out)), int(round(cy_b + math.sin(ang) * r_out))))
        inner_star.append((int(round(cx_b + math.cos(ang) * r_in)), int(round(cy_b + math.sin(ang) * r_in))))
    d.polygon(outer_star, fill=(234, 34, 48))
    d.polygon(inner_star, fill=(255, 228, 48))
    # Crisp "!" pixel callout pip inside starburst
    d.line([(43, 38), (43, 41)], fill=(186, 20, 32))
    d.point((43, 43), fill=(186, 20, 32))
    d.line([(45, 38), (45, 41)], fill=(186, 20, 32))
    d.point((45, 43), fill=(186, 20, 32))

    # Tiny white barcode box in bottom-left (y=50..60)
    d.rectangle([4, 50, 18, 60], fill=(248, 248, 244), outline=(18, 20, 42))
    bar_cols = [6, 7, 9, 11, 12, 14, 16]
    for bx in bar_cols:
        d.line([(bx, 52), (bx, 58)], fill=(18, 20, 26))

    # Crisp bottom-right cover blurb lines
    d.rectangle([22, 51, 51, 53], fill=(28, 234, 236))
    d.rectangle([22, 55, 47, 56], fill=(248, 248, 244))
    d.rectangle([22, 58, 42, 59], fill=(255, 226, 48))

    # Right page-edge strip (x=56..63, y=0..63): Stacked white/cream glossy paper edges
    for y in range(64):
        is_line = (y % 2 == 1)
        for x in range(56, 64):
            if x == 56:
                # Spine/cover lip shadow seam
                px[x, y] = (156, 152, 140) if is_line else (182, 178, 166)
            else:
                depth = (x - 57) * 3
                if is_line:
                    px[x, y] = (_clamp8(212 - depth), _clamp8(208 - depth), _clamp8(196 - depth))
                else:
                    px[x, y] = (_clamp8(248 - depth), _clamp8(246 - depth), _clamp8(238 - depth))

    return img


def make_rug_90s_accent() -> Image.Image:
    """Cozy muted 90s retro bordered area rug (128x128).
    Warm burgundy/merlot CALM low-contrast center field (~92x92 interior) so props POP,
    framed by a muted navy outer border (~8px), warm ochre stepped 90s corner diamonds,
    thin inner pinstripe, and subtle 2px woven fringe edge.
    """
    img = Image.new("RGB", (128, 128), (104, 50, 56))
    px = img.load()

    # Palette (deliberately muted & cohesive so colorful props sitting on top pop clearly)
    navy_base = (38, 48, 72)
    navy_dark = (28, 36, 56)
    navy_mid = (46, 56, 80)
    ochre_base = (168, 134, 74)
    ochre_soft = (150, 118, 66)
    burg_base = (104, 50, 56)
    burg_stitch = (96, 46, 52)
    burg_rim = (84, 40, 46)

    for y in range(128):
        for x in range(128):
            d = min(x, y, 127 - x, 127 - y)
            # Ultra-subtle textile weave micro-grain (±2)
            weave = 2 if ((x + y) % 2 == 0) else -2
            cross = 1 if ((x * 5 + y * 9) % 4 == 0) else 0

            if d <= 1:
                # 2px subtle woven edge/fringe
                tuft = ((x if (y <= 1 or y >= 126) else y) % 2 == 0)
                if d == 0:
                    r, g, b = (164, 140, 102) if tuft else (112, 92, 68)
                else:
                    r, g, b = (138, 116, 84) if tuft else (82, 68, 54)
            elif d <= 10:
                # Muted navy outer frame (~9px)
                r, g, b = navy_base
                # Subtle warm-ochre stepped running dashes along middle of frame (d=5..7)
                pos = x if (y <= 10 or y >= 117) else y
                if 18 <= pos <= 109:
                    mod = pos % 12
                    if d == 6 and mod in (3, 4, 5, 6, 7):
                        r, g, b = ochre_soft
                    elif d in (5, 7) and mod in (4, 5, 6):
                        r, g, b = ochre_soft
                    elif d == 6 and mod == 5:
                        r, g, b = burg_base
                r += weave
                g += weave
                b += weave
            elif d == 11:
                # Crisp dark navy frame inner edge
                r, g, b = navy_dark
            elif d in (12, 13):
                # Thin warm ochre inner pinstripe
                r = ochre_base[0] + weave
                g = ochre_base[1] + weave
                b = ochre_base[2] + weave
            elif d in (14, 15):
                # Narrow muted navy spacer band
                r = navy_mid[0] + weave
                g = navy_mid[1] + weave
                b = navy_mid[2] + weave
            elif d == 16:
                # Hairline muted ochre accent
                r, g, b = ochre_soft
            elif d == 17:
                # Soft merlot transition edge into center field
                r, g, b = burg_rim
            else:
                # d >= 18 -> 92x92 CALM, low-contrast muted burgundy/warm-merlot center field
                r = burg_base[0] + weave + cross
                g = burg_base[1] + int(weave * 0.7) + cross
                b = burg_base[2] + int(weave * 0.7) + cross
                # Whisper-soft inset woven frame stitch at d == 21
                if d == 21 and ((x + y) % 3 != 0):
                    r, g, b = burg_stitch

            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # Warm ochre stepped 90s corner diamonds anchored cleanly in all 4 corners
    corners = [(8, 8), (119, 8), (8, 119), (119, 119)]
    for cx, cy in corners:
        for dy in range(-5, 6):
            for dx in range(-5, 6):
                xx, yy = cx + dx, cy + dy
                if not (2 <= xx <= 125 and 2 <= yy <= 125):
                    continue
                m = abs(dx) + abs(dy)
                if m <= 1:
                    px[xx, yy] = (114, 56, 62)   # muted burgundy diamond center
                elif m == 2:
                    px[xx, yy] = navy_base       # navy step ring
                elif m in (3, 4):
                    px[xx, yy] = ochre_base      # warm ochre stepped diamond
                elif m == 5:
                    px[xx, yy] = navy_dark       # crisp dark navy outline

    return img


# --- 6 NEW PHASE 2 RESEARCHED SCULPTED PROP & LANDMARK TEXTURES (64x64) ---


def make_desk_phone() -> Image.Image:
    """90s corporate office desk phone atlas (64x64).
    Top-left (x=0..31, y=0..31): putty-beige matte plastic w/ crisp bevel & speaker pinholes.
    Top-right (x=32..63, y=0..31): angled keypad — greenish-grey LCD (y=2..8), 3x4 grey/white
                                   buttons (y=11..28), bold red HOLD button accent.
    Bottom-left (x=0..31, y=32..63): cream-beige handset w/ acoustic ear/mouth pinhole grids.
    Bottom-right (x=32..63, y=32..63): dark charcoal ribbed coiled phone cord texture.
    """
    img = Image.new("RGB", (64, 64), (216, 208, 188))
    px = img.load()

    # Top-left (x=0..31, y=0..31): 90s putty-beige matte plastic (~216, 208, 188)
    for y in range(32):
        for x in range(32):
            grain = ((x * 11 + y * 17) % 3 - 1) * 2
            shade = int((15 - y) * 0.25)
            px[x, y] = (
                _clamp8(216 + grain + shade),
                _clamp8(208 + grain + shade),
                _clamp8(188 + grain + shade),
            )

    # Bottom-left (x=0..31, y=32..63): Warm cream-beige handset plastic
    for y in range(32, 64):
        ly = y - 32
        cyl = int(math.sin((ly / 31.0) * math.pi) * 10) - 4
        for x in range(32):
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            px[x, y] = (
                _clamp8(222 + cyl + grain),
                _clamp8(214 + cyl + grain),
                _clamp8(194 + cyl + grain),
            )

    # Bottom-right (x=32..63, y=32..63): Dark charcoal ribbed coiled phone cord
    for y in range(32, 64):
        for x in range(32, 64):
            lx = x - 32
            ly = y - 32
            # Slanted spiral coil ribs repeating every 4px
            phase = (ly * 2 + (lx // 3)) % 4
            if phase == 0:
                r, g, b = 88, 94, 104   # specular rubber coil ridge
            elif phase == 1:
                r, g, b = 52, 56, 64    # mid matte rubber
            elif phase == 2:
                r, g, b = 34, 36, 42    # shaded coil slope
            else:
                r, g, b = 18, 20, 24    # deep coil trough
            # Subtle highlight sheen down center of cord cylinder
            if 10 <= lx <= 18 and phase in (0, 1):
                r += 16
                g += 16
                b += 18
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # Top-left crisp bevel + subtle speakerphone pinhole cluster
    d.rectangle([0, 0, 31, 31], outline=(144, 138, 122))
    d.line([(1, 1), (30, 1)], fill=(238, 232, 214))
    d.line([(1, 1), (1, 30)], fill=(234, 228, 210))
    d.line([(1, 30), (30, 30)], fill=(176, 168, 150))
    d.line([(30, 1), (30, 30)], fill=(176, 168, 150))
    # Subtle molded horizontal chassis seam + speaker pinhole cluster
    d.line([(3, 12), (28, 12)], fill=(176, 170, 154))
    d.line([(3, 13), (28, 13)], fill=(232, 226, 208))
    for py in range(17, 26, 2):
        for px_dot in range(6, 17, 2):
            d.point((px_dot, py), fill=(94, 90, 80))
    # Subtle recessed status groove on lower-right
    d.rectangle([20, 21, 26, 24], fill=(178, 172, 156), outline=(146, 140, 124))

    # Top-right (x=32..63, y=0..31): Angled office phone keypad & greenish-grey LCD strip
    d.rectangle([32, 0, 63, 31], fill=(166, 160, 146), outline=(104, 100, 90))
    d.line([(33, 1), (62, 1)], fill=(208, 202, 186))
    d.line([(33, 30), (62, 30)], fill=(124, 120, 110))

    # Greenish-grey LCD strip (y=2..8)
    d.rectangle([34, 2, 61, 8], fill=(66, 70, 66))
    d.rectangle([35, 3, 60, 7], fill=(154, 172, 146))
    d.line([(35, 3), (60, 3)], fill=(176, 192, 168))
    # Tiny crisp dark LCD time/ext digits
    for dx in (38, 42, 47, 51, 55):
        d.rectangle([dx, 4, dx + 2, 6], fill=(48, 64, 50))
        d.point((dx + 1, 5), fill=(154, 172, 146))

    # Crisp 3x4 grey/white push-button grid (y=11..28)
    for row in range(4):
        ky0 = 11 + row * 4 + (1 if row >= 2 else 0)
        ky1 = ky0 + 2
        for col in range(3):
            kx0 = 35 + col * 6
            kx1 = kx0 + 4
            # Shadow underneath key
            d.line([(kx0, ky1 + 1), (kx1, ky1 + 1)], fill=(96, 92, 84))
            btn_col = (212, 210, 202) if row == 3 and col != 1 else (240, 238, 228)
            d.rectangle([kx0, ky0, kx1, ky1], fill=btn_col)
            d.line([(kx0, ky0), (kx1, ky0)], fill=(252, 250, 244))
            d.point((kx0 + 2, ky0 + 1), fill=(116, 114, 108))

    # Right function column: bold red HOLD button + 2 corporate grey feature buttons
    # Bold red HOLD button
    d.line([(54, 16), (60, 16)], fill=(92, 24, 26))
    d.rectangle([54, 11, 60, 15], fill=(218, 38, 44))
    d.line([(54, 11), (60, 11)], fill=(250, 98, 96))
    d.line([(55, 13), (59, 13)], fill=(252, 246, 240))
    # Two muted grey transfer/mute buttons
    for fy0 in (18, 24):
        d.line([(54, fy0 + 4), (60, fy0 + 4)], fill=(94, 94, 90))
        d.rectangle([54, fy0, 60, fy0 + 3], fill=(138, 142, 148))
        d.line([(54, fy0), (60, fy0)], fill=(184, 188, 194))

    # Bottom-left handset bevel & dark acoustic ear/mouth pinhole grids
    d.rectangle([0, 32, 31, 63], outline=(148, 140, 124))
    d.line([(1, 33), (30, 33)], fill=(242, 236, 218))
    d.line([(1, 62), (30, 62)], fill=(178, 170, 152))
    # Ear & mouth acoustic pinhole grids
    for cx, cy in ((10, 41), (21, 53)):
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(204, 196, 176), outline=(164, 156, 138))
        for oy in (-3, -1, 1, 3):
            for ox in (-3, -1, 1, 3):
                if ox * ox + oy * oy <= 10:
                    d.point((cx + ox, cy + oy), fill=(58, 54, 48))

    # Bottom-right cord tile crisp frame
    d.rectangle([32, 32, 63, 63], outline=(24, 26, 30))
    return img


def make_cash_register() -> Image.Image:
    """90s retail POS cash register atlas (64x64).
    Top-left (x=0..31, y=0..31): beige/putty POS plastic/steel casing w/ crisp bevel.
    Top-right (x=32..63, y=0..31): colorful POS keypad (white numeric, yellow DEPT, red CLEAR, green TOTAL).
    Bottom-left upper (x=0..31, y=32..47): smoked dark display bezel w/ phosphor-green LED digits ($9.99).
    Bottom-left lower (x=0..31, y=48..63): recessed steel cash-drawer front w/ pull slot & keyhole.
    Bottom-right (x=32..63, y=32..63): crisp white thermal receipt paper w/ price lines & tear edge.
    """
    img = Image.new("RGB", (64, 64), (208, 202, 184))
    px = img.load()

    # Top-left (x=0..31, y=0..31): 90s beige/putty retail POS plastic/steel casing
    for y in range(32):
        for x in range(32):
            grain = ((x * 13 + y * 19) % 3 - 1) * 2
            shade = int((15 - y) * 0.3)
            px[x, y] = (
                _clamp8(208 + grain + shade),
                _clamp8(202 + grain + shade),
                _clamp8(184 + grain + shade),
            )

    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 31, 31], outline=(130, 124, 110))
    d.line([(1, 1), (30, 1)], fill=(236, 230, 214))
    d.line([(1, 1), (1, 30)], fill=(232, 226, 210))
    d.line([(1, 30), (30, 30)], fill=(162, 156, 140))
    d.line([(30, 1), (30, 30)], fill=(162, 156, 140))
    # Subtle side housing louver vents
    for vy in (20, 23, 26):
        d.line([(18, vy), (27, vy)], fill=(122, 118, 106))
        d.line([(18, vy + 1), (27, vy + 1)], fill=(224, 218, 202))

    # Top-right (x=32..63, y=0..31): Colorful 90s POS keypad grid
    d.rectangle([32, 0, 63, 31], fill=(42, 46, 54), outline=(24, 26, 32))
    d.rectangle([33, 1, 62, 30], outline=(78, 84, 94))

    # 3x4 crisp white numeric keys on left (x=35..46, y=4..27)
    for r in range(4):
        ky0 = 4 + r * 6
        ky1 = ky0 + 4
        for c in range(3):
            kx0 = 35 + c * 4
            kx1 = kx0 + 2
            d.rectangle([kx0, ky0, kx1, ky1], fill=(242, 240, 232))
            d.line([(kx0, ky0), (kx1, ky0)], fill=(255, 255, 250))
            d.line([(kx0, ky1), (kx1, ky1)], fill=(176, 174, 166))

    # 2x2 yellow DEPT keys upper-right (x=49..60, y=4..14)
    for r in range(2):
        ky0 = 4 + r * 6
        ky1 = ky0 + 4
        for c in range(2):
            kx0 = 49 + c * 6
            kx1 = kx0 + 4
            d.rectangle([kx0, ky0, kx1, ky1], fill=(248, 202, 42))
            d.line([(kx0, ky0), (kx1, ky0)], fill=(255, 238, 126))
            d.line([(kx0, ky1), (kx1, ky1)], fill=(186, 144, 24))

    # Red CLEAR key (x=49..53, y=16..20) & blue TAX/SUB key (x=55..60, y=16..20)
    d.rectangle([49, 16, 53, 20], fill=(226, 40, 48))
    d.line([(49, 16), (53, 16)], fill=(255, 108, 108))
    d.rectangle([55, 16, 60, 20], fill=(64, 128, 212))
    d.line([(55, 16), (60, 16)], fill=(124, 182, 248))

    # Bright green TOTAL bar (x=49..60, y=22..27)
    d.rectangle([49, 22, 60, 27], fill=(34, 196, 84))
    d.line([(49, 22), (60, 22)], fill=(122, 246, 152))
    d.line([(49, 27), (60, 27)], fill=(20, 132, 54))
    d.line([(52, 24), (57, 24)], fill=(236, 255, 242))

    # Bottom-left upper (x=0..31, y=32..47): Smoked dark display bezel w/ glowing phosphor-green "$9.99"
    d.rectangle([0, 32, 31, 47], fill=(30, 34, 38), outline=(74, 78, 86))
    d.rectangle([2, 34, 29, 45], fill=(10, 22, 16), outline=(18, 36, 26))
    # Subtle glass glint
    d.line([(3, 35), (8, 35)], fill=(28, 56, 42))
    # 5x7 / 4x5 phosphor-green 7-segment glyphs for "$9.99"
    led = (68, 255, 136)
    led_glow = (26, 126, 66)
    digits = [
        # '$' (4x5)
        (4, ("0110", "1100", "0110", "0011", "1110")),
        # '9'
        (10, ("1111", "1001", "1111", "0001", "1111")),
        # '9'
        (17, ("1111", "1001", "1111", "0001", "1111")),
        # '9'
        (23, ("1111", "1001", "1111", "0001", "1111")),
    ]
    for dx0, bmp in digits:
        for ry, row_s in enumerate(bmp):
            for rx, ch in enumerate(row_s):
                if ch == "1":
                    gx, gy = dx0 + rx, 37 + ry
                    # Soft phosphor glow halo behind lit pixels
                    for ny in (gy - 1, gy + 1):
                        if 35 <= ny <= 44 and px[gx, ny] == (10, 22, 16):
                            px[gx, ny] = led_glow
                    px[gx, gy] = led
    # Decimal point between first and second 9
    px[15, 41] = led

    # Bottom-left lower (x=0..31, y=48..63): Recessed steel cash-drawer front w/ pull slot & keyhole
    d.rectangle([0, 48, 31, 63], fill=(186, 182, 168), outline=(92, 90, 82))
    d.line([(1, 49), (30, 49)], fill=(220, 216, 202))
    d.line([(1, 49), (1, 62)], fill=(214, 210, 196))
    d.line([(1, 62), (30, 62)], fill=(128, 124, 114))
    d.line([(30, 49), (30, 62)], fill=(128, 124, 114))
    # Dark recessed finger-pull slot
    d.rectangle([5, 53, 20, 58], fill=(34, 38, 44), outline=(110, 108, 100))
    d.line([(6, 58), (19, 58)], fill=(154, 156, 162))
    d.line([(6, 54), (19, 54)], fill=(20, 22, 26))
    # Metallic cash-drawer lock keyhole on right
    d.ellipse([23, 53, 28, 58], fill=(196, 202, 210), outline=(88, 92, 98))
    d.line([(25, 54), (25, 57)], fill=(28, 30, 34))
    d.point((26, 55), fill=(28, 30, 34))

    # Bottom-right (x=32..63, y=32..63): Crisp white thermal receipt paper w/ price lines & tear edge
    d.rectangle([32, 32, 63, 63], fill=(246, 246, 240))
    d.line([(32, 32), (32, 63)], fill=(210, 210, 202))
    d.line([(63, 32), (63, 63)], fill=(210, 210, 202))
    # Dotted serrated tear edges along top & bottom
    for tx in range(33, 63, 3):
        d.rectangle([tx, 33, tx + 1, 34], fill=(196, 198, 194))
        d.rectangle([tx, 61, tx + 1, 62], fill=(196, 198, 194))
    # Store header rule + itemized dark-grey printed price lines
    d.rectangle([40, 37, 55, 38], fill=(78, 82, 90))
    for ly, w_left in ((41, 12), (44, 10), (47, 13), (50, 9)):
        d.line([(35, ly), (35 + w_left, ly)], fill=(124, 128, 134))
        d.line([(53, ly), (60, ly)], fill=(96, 100, 108))
    # Dashed subtotal separator + bold total line
    for dx in range(35, 61, 2):
        d.point((dx, 53), fill=(138, 142, 148))
    d.rectangle([35, 56, 45, 57], fill=(64, 68, 76))
    d.rectangle([51, 56, 60, 57], fill=(56, 60, 68))

    return img


def make_shopping_cart() -> Image.Image:
    """90s strip-mall wire shopping cart atlas (64x64).
    Top half (x=0..63, y=0..31): bright brushed galvanized chrome/steel wire w/ specular bands.
    Bottom-left (x=0..31, y=32..63): bold retail crimson-red molded plastic w/ grip highlight.
    Bottom-right (x=32..63, y=32..63): dark charcoal rubber caster tire & silver hub center.
    """
    img = Image.new("RGB", (64, 64), (198, 206, 214))
    px = img.load()

    # Top half (x=0..63, y=0..31): Bright brushed galvanized chrome/steel wire (~198, 206, 214)
    for y in range(32):
        # Smooth metallic tubular sheen profile with crisp bright specular bands
        cyl = math.sin((y / 31.0) * math.pi)
        base_v = 152 + int(cyl * 58)
        if y in (6, 7, 8):
            base_v += 36
        elif y in (9, 21):
            base_v += 18
        elif y in (14, 15):
            base_v -= 26
        for x in range(64):
            diag = int(math.sin((x * 0.22 + y * 0.16)) * 12)
            brush = (((x * 5 + y * 13) % 3) - 1) * 3
            v = base_v + diag + brush
            px[x, y] = (_clamp8(v - 6), _clamp8(v), _clamp8(v + 8))

    # Bottom-left (x=0..31, y=32..63): Bold 90s retail crimson-red molded plastic (~216, 36, 46)
    for y in range(32, 64):
        ly = y - 32
        cyl = math.sin((ly / 31.0) * math.pi)
        for x in range(32):
            rib = 6 if (x % 4 == 1 and 6 <= ly <= 25) else (-4 if (x % 4 == 2 and 6 <= ly <= 25) else 0)
            r = int(162 + cyl * 62) + rib
            g = int(20 + cyl * 24) + (rib // 2)
            b = int(28 + cyl * 24) + (rib // 2)
            # Crisp glossy plastic tubular highlight band
            if ly in (8, 9):
                r, g, b = 252, 122, 122
            elif ly in (7, 10):
                r, g, b = 242, 76, 82
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # Bottom-right (x=32..63, y=32..63): Dark charcoal rubber caster tire & silver hub center
    cx, cy = 47.5, 47.5
    for y in range(32, 64):
        for x in range(32, 64):
            dx = x - cx
            dy = y - cy
            dist = math.hypot(dx, dy)
            if dist <= 2.3:
                # Dark steel axle bolt center
                r, g, b = 58, 62, 70
            elif dist <= 6.8:
                # Brushed silver steel hubcap centered at (0.75, 0.75)
                sheen = int(((dx - dy) * 5.0))
                v = 196 + sheen
                r, g, b = v - 4, v, v + 8
            elif dist <= 8.0:
                # Dark inner rim groove
                r, g, b = 26, 28, 34
            else:
                # Dark charcoal molded rubber tire with subtle radial tread notch
                tread = 10 if (((x + y) % 4 == 0) and dist > 11.5) else 0
                grain = ((x * 7 + y * 11) % 3 - 1) * 2
                r, g, b = 38 + tread + grain, 40 + tread + grain, 46 + tread + grain
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 63, 31], outline=(118, 128, 140))
    d.rectangle([0, 32, 31, 63], outline=(124, 18, 26))
    d.rectangle([32, 32, 63, 63], outline=(24, 26, 30))
    return img


def make_copy_machine() -> Image.Image:
    """90s office Xerox copy machine atlas (64x64).
    Top-left (x=0..31, y=0..31): warm putty-beige copier chassis w/ panel seams & cooling louvers.
    Top-right (x=32..63, y=0..31): dark slate control panel w/ green START button, amber LED, LCD & keypad.
    Bottom-left (x=0..31, y=32..63): cool-grey lower supply cabinet & paper drawers w/ pull handles.
    Bottom-right (x=32..63, y=32..63): crisp bright white stacked copy-paper ream sheets.
    """
    img = Image.new("RGB", (64, 64), (214, 206, 188))
    px = img.load()

    # Top-left (x=0..31, y=0..31): Warm 90s office putty-beige copier chassis
    for y in range(32):
        for x in range(32):
            grain = ((x * 11 + y * 17) % 3 - 1) * 2
            shade = int((16 - y) * 0.25)
            px[x, y] = (
                _clamp8(214 + grain + shade),
                _clamp8(206 + grain + shade),
                _clamp8(188 + grain + shade),
            )

    # Bottom-left (x=0..31, y=32..63): Corporate cool-grey lower supply cabinet & paper drawers (~134, 140, 148)
    for y in range(32, 64):
        for x in range(32):
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            px[x, y] = (_clamp8(134 + grain), _clamp8(140 + grain), _clamp8(148 + grain))

    # Bottom-right (x=32..63, y=32..63): Crisp bright white stacked copy-paper ream sheets
    for y in range(32, 64):
        is_line = (y % 2 == 1)
        for x in range(32, 64):
            n = ((x * 5 + y * 9) % 3 - 1) * 2
            if is_line:
                px[x, y] = (_clamp8(218 + n), _clamp8(222 + n), _clamp8(226 + n))
            else:
                px[x, y] = (_clamp8(248 + n), _clamp8(248 + n), _clamp8(246 + n))

    d = ImageDraw.Draw(img)

    # Top-left panel seams, bevel & horizontal cooling louvers
    d.rectangle([0, 0, 31, 31], outline=(142, 136, 122))
    d.line([(1, 1), (30, 1)], fill=(240, 234, 218))
    d.line([(1, 1), (1, 30)], fill=(236, 230, 214))
    d.line([(1, 30), (30, 30)], fill=(172, 166, 150))
    d.line([(30, 1), (30, 30)], fill=(172, 166, 150))
    # Access panel seam lines
    d.line([(13, 2), (13, 29)], fill=(154, 148, 134))
    d.line([(14, 2), (14, 29)], fill=(232, 226, 210))
    d.line([(2, 14), (30, 14)], fill=(154, 148, 134))
    d.line([(2, 15), (30, 15)], fill=(232, 226, 210))
    # Cooling louver vents in lower-right of chassis panel
    for ly in (18, 21, 24, 27):
        d.line([(17, ly), (27, ly)], fill=(74, 72, 68))
        d.line([(17, ly + 1), (27, ly + 1)], fill=(234, 228, 212))
    # Small Xerox/brand badge stripe upper-left
    d.rectangle([4, 5, 10, 7], fill=(198, 44, 52))

    # Top-right (x=32..63, y=0..31): Dark slate control panel bezel
    d.rectangle([32, 0, 63, 31], fill=(46, 52, 60), outline=(24, 28, 34))
    d.rectangle([33, 1, 62, 30], outline=(86, 94, 106))
    # Small cyan-grey backlit LCD screen (x=35..50, y=4..11)
    d.rectangle([35, 4, 50, 11], fill=(26, 30, 36))
    d.rectangle([36, 5, 49, 10], fill=(118, 190, 186))
    d.line([(36, 5), (49, 5)], fill=(158, 224, 220))
    d.rectangle([38, 7, 43, 8], fill=(28, 62, 66))
    d.rectangle([45, 7, 47, 8], fill=(28, 62, 66))
    # Glowing amber warning LED (x=54..58, y=5..9)
    d.rectangle([54, 5, 58, 9], fill=(168, 98, 18))
    d.rectangle([55, 6, 57, 8], fill=(255, 182, 38))
    d.point((56, 7), fill=(255, 244, 156))
    # Mini 3x3 numeric keypad (x=35..46, y=15..26)
    for r in range(3):
        ky0 = 15 + r * 4
        for c in range(3):
            kx0 = 35 + c * 4
            d.rectangle([kx0, ky0, kx0 + 2, ky0 + 2], fill=(214, 218, 222))
            d.point((kx0, ky0), fill=(244, 246, 248))
    # Iconic glowing green START button (x=51..60, y=15..26)
    d.rectangle([50, 14, 61, 27], fill=(24, 30, 36))
    d.rectangle([51, 15, 60, 26], fill=(32, 214, 86))
    d.line([(51, 15), (60, 15)], fill=(134, 252, 164))
    d.line([(51, 26), (60, 26)], fill=(18, 134, 54))
    # Crisp white print-start diamond icon inside green button
    d.polygon([(55, 18), (58, 20), (55, 23), (53, 20)], fill=(244, 255, 248))

    # Bottom-left supply cabinet doors & stacked paper drawers w/ recessed handles
    d.rectangle([0, 32, 31, 63], outline=(68, 72, 80))
    d.line([(1, 47), (30, 47)], fill=(54, 58, 66))
    d.line([(1, 48), (30, 48)], fill=(168, 174, 182))
    for dy0, dy1 in ((34, 46), (49, 61)):
        d.line([(2, dy0), (29, dy0)], fill=(168, 174, 182))
        d.line([(2, dy0), (2, dy1)], fill=(160, 166, 174))
        d.line([(2, dy1), (29, dy1)], fill=(94, 98, 106))
        d.line([(29, dy0), (29, dy1)], fill=(94, 98, 106))
        # Recessed dark drawer pull slot
        hy = dy0 + 3
        d.rectangle([9, hy, 22, hy + 3], fill=(38, 42, 48))
        d.line([(9, hy + 4), (22, hy + 4)], fill=(162, 168, 176))
        d.line([(10, hy + 1), (21, hy + 1)], fill=(24, 26, 32))

    # Bottom-right clean paper ream border
    d.rectangle([32, 32, 63, 63], outline=(182, 186, 192))
    return img


def make_mall_bench() -> Image.Image:
    """90s mall atrium slatted wood & cast-iron bench atlas (64x64).
    Top half (x=0..63, y=0..31): warm varnished honey-oak/teak slat wood grain (~186, 126, 68)
                                 w/ beveled top/bottom edge highlights & carriage-bolt dots.
    Bottom half (x=0..63, y=32..63): matte dark cast-iron / powder-coated black metal (~42, 46, 52)
                                     w/ crisp specular edge highlight.
    """
    img = Image.new("RGB", (64, 64), (186, 126, 68))
    px = img.load()

    # Top half (x=0..63, y=0..31): Warm varnished honey-oak/teak wood slat (~186, 126, 68)
    for y in range(32):
        # Glossy curved varnish sheen band along upper third of slat
        varnish = int(math.exp(-((y - 9.0) ** 2) / 22.0) * 18)
        for x in range(64):
            grain = int(
                math.sin(y * 0.72 + math.sin(x * 0.13) * 1.6) * 8
                + math.sin(y * 2.1 + x * 0.06) * 3
            )
            streak = -6 if ((x * 17 + y * 31) % 43 == 0) else 0
            r = _clamp8(186 + grain + varnish + streak)
            g = _clamp8(126 + int((grain + varnish + streak) * 0.76))
            b = _clamp8(68 + int((grain + varnish + streak) * 0.50))
            px[x, y] = (r, g, b)

    # Bottom half (x=0..63, y=32..63): Matte dark cast-iron / powder-coated black (~42, 46, 52)
    for y in range(32, 64):
        ly = y - 32
        for x in range(64):
            # Subtle cast-iron sand-grain micro-texture & diagonal matte sheen
            grain = ((x * 13 + y * 23 + (x ^ y) * 5) % 5 - 2) * 2
            sheen = int(math.sin((x * 0.14 + ly * 0.20)) * 8)
            r = _clamp8(42 + grain + sheen)
            g = _clamp8(46 + grain + sheen)
            b = _clamp8(52 + grain + sheen + 2)
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)

    # Crisp beveled top/bottom varnish highlights on bench slat (y=0..31)
    d.rectangle([0, 0, 63, 31], outline=(98, 58, 26))
    d.line([(1, 1), (62, 1)], fill=(228, 174, 108))
    d.line([(1, 2), (62, 2)], fill=(214, 156, 92))
    d.line([(1, 1), (1, 30)], fill=(218, 162, 98))
    d.line([(1, 29), (62, 29)], fill=(138, 86, 42))
    d.line([(1, 30), (62, 30)], fill=(116, 70, 32))
    d.line([(62, 1), (62, 30)], fill=(124, 76, 36))

    # Subtle dark cast-iron carriage-bolt dots aligned with the 3 bench frame ribs
    for bx in (10, 32, 54):
        for by in (10, 21):
            d.rectangle([bx - 1, by - 1, bx + 1, by + 1], fill=(46, 44, 42))
            d.point((bx - 1, by - 1), fill=(114, 108, 98))

    # Crisp specular edge highlights on matte cast-iron frame (y=32..63)
    d.rectangle([0, 32, 63, 63], outline=(22, 24, 30))
    d.line([(1, 33), (62, 33)], fill=(92, 100, 114))
    d.line([(1, 34), (62, 34)], fill=(66, 72, 82))
    d.line([(1, 33), (1, 62)], fill=(80, 86, 98))
    d.line([(1, 62), (62, 62)], fill=(28, 30, 36))
    d.line([(62, 33), (62, 62)], fill=(28, 30, 36))
    return img


def make_mall_fountain() -> Image.Image:
    """90s octagonal mall centerpiece fountain atlas (64x64).
    Top-left (x=0..31, y=0..31): cream/rose-beige speckled terrazzo stone w/ mortar joint & bevel.
    Top-right (x=32..63, y=0..31): deep decorative teal-glazed ceramic tile frieze w/ grout lines.
    Bottom-left (x=0..31, y=32..63): vibrant sunlit turquoise-aqua pool water w/ pale-cyan caustics
                                     & tiny golden wishing-well penny dots.
    Bottom-right (x=32..63, y=32..63): sparkling frothy white & pale-cyan water-jet foam streaks.
    """
    img = Image.new("RGB", (64, 64), (206, 194, 176))
    px = img.load()

    # Top-left (x=0..31, y=0..31): Warm 90s mall cream/rose-beige speckled terrazzo/travertine (~206, 194, 176)
    for y in range(32):
        for x in range(32):
            h = (x * 37 + y * 71 + (x ^ y) * 23) % 47
            if h in (0, 1):
                px[x, y] = (188, 146, 138)  # warm rose-terracotta chip
            elif h in (9, 25):
                px[x, y] = (146, 166, 164)  # muted teal mineral chip
            elif h in (16, 33):
                px[x, y] = (232, 224, 206)  # pale travertine cream fleck
            elif h == 41:
                px[x, y] = (168, 154, 138)  # warm sandstone speck
            else:
                n = ((x * 5 + y * 11) % 3 - 1) * 3
                px[x, y] = (_clamp8(206 + n), _clamp8(194 + n), _clamp8(176 + n))

    # Top-right (x=32..63, y=0..31): Deep decorative teal-glazed ceramic mall tile frieze (~46, 138, 142)
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            tx, ty = lx % 8, y % 8
            tile_id = (lx // 8) * 3 + (y // 8) * 5
            if tx == 0 or ty == 0:
                # Crisp pale cream-grey grout line
                px[x, y] = (184, 188, 180)
            else:
                var = ((tile_id % 3) - 1) * 7
                r, g, b = 46 + var, 138 + var, 142 + var
                # Glossy ceramic tile upper-left shine & lower-right depth
                if tx == 1 or ty == 1:
                    r, g, b = r + 32, g + 40, b + 38
                elif tx == 2 and ty == 2:
                    r, g, b = r + 52, g + 58, b + 54  # crisp ceramic glaze glint
                elif tx == 7 or ty == 7:
                    r, g, b = r - 16, g - 32, b - 32
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # Bottom-left (x=0..31, y=32..63): Vibrant sunlit turquoise-aqua pool water (~48, 196, 206)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            # Intersecting wave interference for crisp Neo-PS1 caustic net ripples
            w1 = math.sin(x * 0.48 + math.sin(ly * 0.35) * 1.4)
            w2 = math.sin(ly * 0.45 + math.cos(x * 0.38) * 1.4)
            caustic = w1 + w2
            if caustic > 1.38:
                r, g, b = 212, 252, 255   # crisp white-cyan caustic crest
            elif caustic > 0.92:
                r, g, b = 128, 234, 242   # bright pale-cyan caustic net
            elif caustic < -1.10:
                r, g, b = 30, 158, 176    # deeper pool trough
            else:
                r, g, b = 48, 196, 206    # vibrant sunlit turquoise-aqua
            px[x, y] = (r, g, b)

    # Bottom-right (x=32..63, y=32..63): Sparkling frothy white & pale-cyan water-jet foam streaks
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            # Vertical cascading frothy jet streaks
            jet = math.sin(lx * 0.95 + math.sin(ly * 0.25) * 0.8) + math.cos(ly * 0.65 + lx * 0.35) * 0.45
            bubble = ((lx * 13 + ly * 29) % 11 == 0)
            if bubble or jet > 0.72:
                r, g, b = 250, 255, 255   # sparkling white foam crest
            elif jet > 0.10:
                r, g, b = 222, 248, 252   # frothy ice-cyan spray
            elif jet > -0.55:
                r, g, b = 166, 234, 246   # sunlit cascading aqua mist
            else:
                r, g, b = 116, 214, 232   # deeper cyan spray ribbon
            px[x, y] = (r, g, b)

    d = ImageDraw.Draw(img)

    # Top-left terrazzo mortar joint & crisp stone bevel highlight
    d.rectangle([0, 0, 31, 31], outline=(148, 136, 122))
    d.line([(1, 1), (30, 1)], fill=(236, 228, 212))
    d.line([(1, 1), (1, 30)], fill=(232, 224, 208))
    d.line([(1, 30), (30, 30)], fill=(166, 154, 140))
    d.line([(30, 1), (30, 30)], fill=(166, 154, 140))
    # Subtle stone mortar joints
    d.line([(1, 15), (30, 15)], fill=(162, 150, 136))
    d.line([(1, 16), (30, 16)], fill=(228, 220, 204))
    d.line([(16, 1), (16, 15)], fill=(162, 150, 136))
    d.line([(17, 1), (17, 15)], fill=(228, 220, 204))

    # Tiny gleaming golden wishing-well penny dots scattered in turquoise pool water
    pennies = [(7, 39), (19, 43), (12, 51), (24, 54), (9, 57), (22, 38)]
    for pnx, pny in pennies:
        d.rectangle([pnx, pny, pnx + 1, pny + 1], fill=(228, 156, 52))
        d.point((pnx, pny), fill=(255, 232, 128))

    return img


def make_skateboard_90s() -> Image.Image:
    """90s radical street skateboard ramp/prop atlas (64x64).
    Top half (x=0..63, y=0..31): dark charcoal speckled grip tape w/ shoe scuffs, 2x4 truck bolts & 1px maple trim.
    Bottom-left (x=0..39, y=32..63): radical 90s teal, hot magenta & electric yellow flame/zigzag deck art on deep purple-black.
    Bottom-right upper (x=40..63, y=32..47): 3px maple ply edge strip (y=32..34) + brushed cast-aluminum truck metal w/ bolts.
    Bottom-right lower (x=40..63, y=48..63): vibrant crimson-red urethane wheel patch w/ cream/gold bearing hub at (52, 56).
    """
    img = Image.new("RGB", (64, 64), (34, 36, 40))
    px = img.load()

    # Top half (x=0..63, y=0..31): Dark charcoal speckled grip tape (~34, 36, 40)
    for y in range(32):
        for x in range(64):
            h = (x * 41 + y * 73 + (x ^ y) * 29) % 31
            if h == 0:
                v = 92  # crisp quartz sparkle grit
            elif h in (3, 11, 19):
                v = 58  # light salt grit fleck
            elif h in (6, 15, 24):
                v = 22  # deep pepper pore
            else:
                v = 34 + ((x * 7 + y * 13) % 3 - 1) * 3
            px[x, y] = (_clamp8(v), _clamp8(v + 2), _clamp8(v + 6))

    # Subtle pale-grey skate shoe ollie scuff lines across middle of grip tape
    scuffs = [
        (19, 12, 31, 7), (21, 16, 35, 10), (24, 22, 37, 16),
        (35, 19, 45, 14), (17, 24, 28, 19), (30, 13, 42, 8),
    ]
    for x0, y0, x1, y1 in scuffs:
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            sx = int(round(x0 + (x1 - x0) * s / steps))
            sy = int(round(y0 + (y1 - y0) * s / steps))
            for dy in (0, 1):
                ny = sy + dy
                if 1 <= sx <= 62 and 1 <= ny <= 30:
                    boost = 34 if dy == 0 else 16
                    if (sx + ny) % 4 != 0:
                        r, g, b = px[sx, ny]
                        px[sx, ny] = (_clamp8(r + boost), _clamp8(g + boost), _clamp8(b + boost - 2))

    # Bottom-left (x=0..39, y=32..63): Radical 90s flame/zigzag deck underside on deep purple-black (~28, 22, 46)
    for y in range(32, 64):
        ly = y - 32
        for x in range(40):
            # Subtle gloss sheen on deep purple-black lacquer base
            sheen = int(math.sin((x * 0.16 + ly * 0.22)) * 5)
            grain = ((x * 5 + y * 11) % 3 - 1) * 2
            px[x, y] = (_clamp8(28 + sheen + grain), _clamp8(22 + sheen + grain), _clamp8(46 + sheen + grain))

    d = ImageDraw.Draw(img)
    # Sweeping 90s electric teal outer zigzag/flame wave
    teal_flame = [
        (1, 35), (13, 35), (8, 41), (25, 37), (18, 44), (36, 40), (27, 48),
        (38, 49), (26, 55), (34, 59), (16, 57), (22, 61), (1, 61),
    ]
    d.polygon(teal_flame, fill=(24, 188, 182))
    # Bright cyan flame-edge highlight along upper crest
    d.line([(2, 36), (12, 36), (9, 40), (23, 38), (19, 43), (34, 41)], fill=(96, 238, 232))

    # Hot magenta mid flame/lightning jagged layer
    magenta_flame = [
        (1, 38), (11, 39), (6, 44), (21, 41), (14, 48), (31, 45), (22, 52),
        (33, 54), (19, 57), (10, 56), (14, 60), (1, 59),
    ]
    d.polygon(magenta_flame, fill=(226, 48, 138))
    d.line([(2, 39), (10, 40), (7, 44), (19, 42), (15, 47), (29, 46)], fill=(252, 114, 186))

    # Electric yellow inner lightning/flame core
    yellow_flame = [
        (1, 42), (9, 43), (5, 47), (17, 46), (11, 51), (25, 49), (17, 54),
        (23, 56), (9, 56), (1, 55),
    ]
    d.polygon(yellow_flame, fill=(252, 218, 46))
    d.line([(2, 46), (14, 47), (10, 51), (21, 50)], fill=(255, 248, 162))

    # 90s Memphis accent sparks in the purple-black field
    d.polygon([(33, 34), (35, 36), (33, 38), (31, 36)], fill=(252, 218, 46))
    d.rectangle([35, 55, 37, 57], fill=(24, 188, 182))
    d.point((28, 34), fill=(226, 48, 138))
    d.point((37, 45), fill=(252, 218, 46))
    d.rectangle([0, 32, 39, 63], outline=(18, 14, 32))

    # Bottom-right upper (x=40..63, y=32..47):
    # Top 3px (y=32..34): thin warm laminated maple wood ply edge strip
    ply_colors = [(222, 174, 108), (166, 106, 58), (206, 154, 90)]
    for row_i, (pr, pg, pb) in enumerate(ply_colors):
        y = 32 + row_i
        for x in range(40, 64):
            g = int(math.sin(x * 0.45 + row_i * 1.7) * 7)
            px[x, y] = (_clamp8(pr + g), _clamp8(pg + int(g * 0.8)), _clamp8(pb + int(g * 0.6)))

    # y=35..47, x=40..63: Brushed cast-aluminum skate truck metal (~176, 184, 192)
    for y in range(35, 48):
        ly = y - 35
        cyl = math.sin((ly / 12.0) * math.pi)
        for x in range(40, 64):
            lx = x - 40
            diag = int(math.sin((lx * 0.28 + ly * 0.22)) * 12)
            brush = (((x * 5 + y * 11) % 3) - 1) * 3
            glint = 32 if ly in (3, 4) else (-20 if ly in (9, 10) else 0)
            v = int(146 + cyl * 38) + diag + brush + glint
            px[x, y] = (_clamp8(v - 6), _clamp8(v), _clamp8(v + 8))

    # Crisp truck metal border + kingpin & baseplate hex bolts
    d.rectangle([40, 35, 63, 47], outline=(94, 102, 114))
    for bx, by in ((47, 41), (56, 41)):
        d.rectangle([bx - 2, by - 2, bx + 2, by + 2], fill=(96, 104, 116))
        d.rectangle([bx - 1, by - 1, bx + 1, by + 1], fill=(208, 216, 226))
        d.point((bx - 1, by - 1), fill=(246, 250, 255))
        d.point((bx, by), fill=(68, 74, 84))

    # Bottom-right lower (x=40..63, y=48..63): Vibrant crimson-red urethane wheel patch (~224, 48, 52)
    # Bright cream/gold concentric bearing hub ring centered at (52, 56) -> UV (0.8125, 0.875)
    cx, cy = 52.0, 56.0
    for y in range(48, 64):
        for x in range(40, 64):
            dx = x - cx
            dy = y - cy
            dist = math.hypot(dx, dy)
            if dist <= 1.5:
                # Steel axle nut
                r, g, b = (198, 206, 216) if (dx < 0 and dy < 0) else (52, 56, 66)
            elif dist <= 3.3:
                # Bright cream/gold concentric bearing hub ring
                if dist <= 2.3:
                    r, g, b = 224, 174, 58   # warm gold bearing race
                else:
                    r, g, b = (255, 246, 202) if (dx + dy < 0.5) else (242, 212, 116)
            elif dist <= 4.3:
                # Deep crimson bearing recess ring
                r, g, b = 128, 20, 26
            else:
                # Glossy crimson-red urethane wheel body with specular highlight
                shade = int(max(-36, min(28, -(dx * 2.2 + dy * 2.4))))
                rim = -22 if dist > 7.6 else 0
                r = _clamp8(224 + shade + rim)
                g = _clamp8(48 + max(0, shade) + (rim // 2))
                b = _clamp8(52 + max(0, shade) + (rim // 2))
                if 5.0 <= dist <= 6.8 and dx < -1.0 and dy < -1.0:
                    r, g, b = 252, 128, 126  # crisp urethane gloss glint
            px[x, y] = (r, g, b)
    d.rectangle([40, 48, 63, 63], outline=(136, 22, 28))

    # Grip tape 2 clusters of 4 tiny silver deck truck-bolt dots
    for cx_base in (12, 47):
        for bx in (cx_base, cx_base + 4):
            for by in (11, 19):
                d.rectangle([bx, by, bx + 1, by + 1], fill=(78, 84, 94))
                d.point((bx, by), fill=(224, 232, 240))

    # Crisp 1px warm maple deck edge trim around grip tape top half (x=0..63, y=0..31)
    d.rectangle([0, 0, 63, 31], outline=(206, 158, 96))
    d.line([(0, 0), (63, 0)], fill=(228, 184, 120))
    d.line([(0, 31), (63, 31)], fill=(168, 122, 68))

    return img


def make_book_steps() -> Image.Image:
    """90s stacked hardcover textbooks & encyclopedia atlas (64x64).
    Top-left (x=0..31, y=0..23): Crimson Encyclopedia cover w/ gold foil title band & embossed frame.
    Top-right (x=32..63, y=0..23): Collegiate Navy Textbook w/ yellow/cream spine stripe & 90s math emblem.
    Mid-left (x=0..31, y=24..47): Emerald Biology/Science Textbook w/ bright teal/white header & serif bars.
    Mid-right (x=32..63, y=24..47): Warm Ochre/Mustard History Atlas w/ burgundy spine band & gold ribs.
    Bottom strip (x=0..63, y=48..63): Warm cream/ivory stacked paper page edges w/ crisp horizontal strata.
    """
    img = Image.new("RGB", (64, 64), (186, 38, 44))
    px = img.load()

    def _fill_cloth(x0: int, y0: int, x1: int, y1: int, base_rgb: tuple[int, int, int]) -> None:
        br, bg, bb = base_rgb
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                weave = (((x * 11 + y * 17) % 3) - 1) * 3
                linen = 3 if ((x + y) % 2 == 0) else -2
                px[x, y] = (_clamp8(br + weave + linen), _clamp8(bg + weave + linen), _clamp8(bb + weave + linen))

    # Fill 4 hardcover book quadrants with subtle buckram cloth texture
    _fill_cloth(0, 0, 31, 23, (186, 38, 44))     # Crimson Encyclopedia
    _fill_cloth(32, 0, 63, 23, (34, 66, 146))    # Collegiate Navy Textbook
    _fill_cloth(0, 24, 31, 47, (32, 134, 86))    # Emerald Biology/Science
    _fill_cloth(32, 24, 63, 47, (214, 154, 38))  # Warm Ochre History Atlas

    # Bottom strip (x=0..63, y=48..63): Warm cream/ivory stacked paper page edges (~238, 230, 206)
    for y in range(48, 64):
        ly = y - 48
        if y == 48:
            br, bg, bb = 136, 124, 102  # subtle top cover overhang shadow
        elif y == 49:
            br, bg, bb = 178, 168, 144
        elif y == 62:
            br, bg, bb = 178, 168, 144
        elif y == 63:
            br, bg, bb = 132, 120, 98   # subtle bottom cover shadow
        elif ly % 2 == 1:
            br, bg, bb = 194, 184, 160  # crisp fine horizontal lined page strata
        elif ly % 4 == 0:
            br, bg, bb = 244, 238, 214  # sunlit page crest
        else:
            br, bg, bb = 236, 228, 202
        for x in range(64):
            n = ((x * 7 + y * 13) % 3 - 1) * 3
            px[x, y] = (_clamp8(br + n), _clamp8(bg + n), _clamp8(bb + n))

    d = ImageDraw.Draw(img)

    # 1) Top-left (x=0..31, y=0..23): Crimson Encyclopedia cover
    d.rectangle([0, 0, 31, 23], outline=(108, 18, 24))
    d.line([(1, 1), (30, 1)], fill=(224, 78, 82))
    d.line([(1, 1), (1, 22)], fill=(218, 72, 76))
    # Spine hinge groove
    d.line([(3, 2), (3, 21)], fill=(124, 22, 28))
    d.line([(4, 2), (4, 21)], fill=(216, 68, 72))
    # Embossed gold foil frame border
    d.rectangle([6, 3, 28, 20], outline=(236, 190, 58))
    d.line([(6, 3), (28, 3)], fill=(254, 228, 118))
    d.rectangle([7, 4, 27, 19], outline=(136, 24, 30))
    # Gold foil title band + crimson serif bars
    d.rectangle([8, 6, 26, 11], fill=(238, 194, 62))
    d.line([(8, 6), (26, 6)], fill=(255, 234, 134))
    d.line([(10, 8), (24, 8)], fill=(142, 24, 30))
    d.line([(12, 10), (22, 10)], fill=(142, 24, 30))
    # Gold encyclopedia crest diamond below title
    d.polygon([(17, 13), (20, 15), (17, 17), (14, 15)], fill=(248, 212, 86))
    d.point((17, 15), fill=(186, 38, 44))

    # 2) Top-right (x=32..63, y=0..23): Collegiate Navy Textbook cover
    d.rectangle([32, 0, 63, 23], outline=(18, 36, 88))
    d.line([(33, 1), (62, 1)], fill=(72, 108, 194))
    d.line([(33, 1), (33, 22)], fill=(66, 102, 188))
    # Crisp yellow/cream collegiate spine stripe
    d.rectangle([35, 1, 38, 22], fill=(248, 208, 56))
    d.line([(35, 1), (35, 22)], fill=(252, 242, 206))
    d.line([(39, 1), (39, 22)], fill=(20, 42, 98))
    # Crisp header text bar
    d.rectangle([42, 3, 60, 5], fill=(246, 238, 210))
    d.line([(44, 4), (58, 4)], fill=(34, 66, 146))
    # Geometric 90s math/science emblem (orbital circle + cyan triangle + axis)
    d.ellipse([44, 8, 57, 19], outline=(98, 214, 226), width=1)
    d.polygon([(51, 8), (58, 18), (44, 18)], outline=(248, 208, 56))
    d.line([(42, 14), (60, 14)], fill=(246, 238, 210))
    d.rectangle([50, 13, 52, 15], fill=(248, 208, 56))

    # 3) Mid-left (x=0..31, y=24..47): Emerald Biology/Science Textbook cover
    d.rectangle([0, 24, 31, 47], outline=(16, 78, 48))
    d.line([(1, 25), (30, 25)], fill=(72, 184, 128))
    d.line([(1, 25), (1, 46)], fill=(66, 176, 122))
    # Bright teal & white header block
    d.rectangle([3, 27, 28, 34], fill=(246, 248, 242))
    d.rectangle([3, 27, 28, 29], fill=(42, 204, 188))
    d.line([(3, 27), (28, 27)], fill=(124, 242, 230))
    # Crisp serif-style text bars inside header
    d.line([(6, 31), (25, 31)], fill=(22, 92, 58))
    d.line([(8, 33), (22, 33)], fill=(32, 134, 86))
    # Lower cover crisp white serif text bars + stylized bio-leaf diamond icon
    d.line([(5, 37), (16, 37)], fill=(238, 244, 234))
    d.line([(5, 39), (14, 39)], fill=(164, 228, 198))
    d.line([(5, 42), (17, 42)], fill=(238, 244, 234))
    d.line([(5, 44), (13, 44)], fill=(164, 228, 198))
    # Stylized science leaf/helix emblem on right
    d.polygon([(23, 36), (27, 40), (23, 45), (19, 40)], fill=(42, 204, 188))
    d.line([(23, 37), (23, 44)], fill=(246, 248, 242))

    # 4) Mid-right (x=32..63, y=24..47): Warm Ochre/Mustard History Atlas cover
    d.rectangle([32, 24, 63, 47], outline=(136, 92, 18))
    d.line([(33, 25), (62, 25)], fill=(246, 198, 92))
    d.line([(33, 25), (33, 46)], fill=(240, 190, 84))
    # Burgundy spine band with embossed gold foil ribs
    d.rectangle([33, 25, 39, 46], fill=(124, 28, 44))
    d.line([(34, 25), (34, 46)], fill=(164, 48, 66))
    d.line([(39, 25), (39, 46)], fill=(78, 16, 26))
    for rib_y in (28, 32, 39, 43):
        d.line([(33, rib_y), (39, rib_y)], fill=(248, 212, 86))
        d.line([(33, rib_y + 1), (39, rib_y + 1)], fill=(86, 18, 30))
    # Embossed atlas cartouche/globe panel
    d.rectangle([43, 28, 59, 43], fill=(242, 232, 198), outline=(124, 28, 44))
    d.rectangle([44, 29, 58, 42], outline=(206, 152, 42))
    d.ellipse([46, 30, 56, 40], fill=(78, 146, 168), outline=(124, 28, 44))
    # Tiny warm ochre map continents on atlas globe
    d.rectangle([48, 32, 51, 34], fill=(214, 154, 38))
    d.rectangle([52, 35, 55, 38], fill=(214, 154, 38))
    d.point((49, 37), fill=(214, 154, 38))

    return img


def make_binder_office() -> Image.Image:
    """90s corporate 3-ring office binder & manila folder prop atlas (64x64).
    Top half (x=0..63, y=0..31): deep corporate navy pebbled vinyl w/ heat-sealed seam & white label patch.
    Mid-left (x=0..31, y=32..47): burgundy corporate spine/interior vinyl w/ white spine label card.
    Bottom-left (x=0..31, y=48..63): warm manila folder tan w/ folder-tab shadow seams & creases.
    Mid-right (x=32..63, y=32..47): bright brushed chrome/silver steel for 3-ring metal spine & rings.
    Bottom-right (x=32..63, y=48..63): cream fanned notebook/printer paper pages w/ thin grey lines & cyan/pink rules.
    """
    img = Image.new("RGB", (64, 64), (36, 56, 108))
    px = img.load()

    # Top half (x=0..63, y=0..31): Deep corporate navy-blue pebbled vinyl (~36, 56, 108)
    for y in range(32):
        sheen = int(math.sin((y / 31.0) * math.pi) * 8)
        for x in range(64):
            pebble = (((x * 19 + y * 37 + (x ^ y) * 11) % 7) - 3) * 3
            px[x, y] = (
                _clamp8(36 + sheen + pebble),
                _clamp8(56 + sheen + pebble),
                _clamp8(108 + sheen + pebble),
            )

    # Mid-left (x=0..31, y=32..47): Burgundy corporate spine/interior vinyl (~124, 34, 48)
    for y in range(32, 48):
        ly = y - 32
        sheen = int(math.sin((ly / 15.0) * math.pi) * 10)
        for x in range(32):
            pebble = (((x * 17 + y * 31 + (x ^ y) * 7) % 5) - 2) * 3
            px[x, y] = (
                _clamp8(124 + sheen + pebble),
                _clamp8(34 + (sheen // 2) + pebble),
                _clamp8(48 + (sheen // 2) + pebble),
            )

    # Bottom-left (x=0..31, y=48..63): Warm manila folder tan (~224, 194, 132)
    for y in range(48, 64):
        ly = y - 48
        for x in range(32):
            grain = ((x * 9 + y * 15) % 3 - 1) * 3
            # Subtle warm paper fold/crease diagonal shading
            crease = -8 if abs((x - 16) - ly * 2) <= 1 else (4 if abs((x - 18) - ly * 2) == 0 else 0)
            px[x, y] = (
                _clamp8(224 + grain + crease),
                _clamp8(194 + grain + crease),
                _clamp8(132 + grain + crease),
            )

    # Mid-right (x=32..63, y=32..47): Bright brushed chrome/silver steel (~196, 204, 214)
    for y in range(32, 48):
        ly = y - 32
        cyl = math.sin((ly / 15.0) * math.pi)
        for x in range(32, 64):
            lx = x - 32
            diag = int(math.sin(lx * 0.24 + ly * 0.28) * 14)
            brush = (((x * 3 + y * 13) % 3) - 1) * 3
            spec = 38 if ly in (4, 5) else (-24 if ly in (11, 12) else 0)
            v = int(162 + cyl * 42) + diag + brush + spec
            px[x, y] = (_clamp8(v - 6), _clamp8(v), _clamp8(v + 10))

    # Bottom-right (x=32..63, y=48..63): Cream fanned printer/notebook paper pages (~244, 240, 224)
    for y in range(48, 64):
        ly = y - 48
        for x in range(32, 64):
            n = ((x * 5 + y * 11) % 3 - 1) * 2
            if ly % 2 == 1:
                # Crisp thin grey sheet edge line
                r, g, b = 196 + n, 194 + n, 184 + n
            elif ly % 4 == 0:
                # Faint cyan ruled notebook hint
                r, g, b = 220 + n, 236 + n, 234 + n
            else:
                r, g, b = 244 + n, 240 + n, 224 + n
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # Top half: Crisp heat-sealed vinyl edge seam + corporate label patch (x=14..50, y=7..24)
    d.rectangle([0, 0, 63, 31], outline=(18, 30, 64))
    d.rectangle([2, 2, 61, 29], outline=(20, 32, 68))
    d.line([(3, 3), (60, 3)], fill=(68, 94, 158))
    d.line([(3, 3), (3, 28)], fill=(62, 88, 150))
    d.line([(3, 28), (60, 28)], fill=(24, 38, 78))
    # Drop shadow under clear vinyl label pocket
    d.rectangle([15, 8, 51, 25], fill=(20, 32, 68))
    # Bold white rectangular corporate label patch (x=14..50, y=7..24)
    d.rectangle([14, 7, 50, 24], fill=(246, 244, 236), outline=(146, 162, 194))
    d.line([(15, 8), (49, 8)], fill=(255, 255, 252))
    # Red corporate accent stripe
    d.rectangle([16, 9, 48, 11], fill=(214, 42, 50))
    d.line([(16, 9), (48, 9)], fill=(244, 92, 98))
    # Dark blue corporate title bars
    d.rectangle([17, 14, 44, 15], fill=(28, 48, 102))
    d.rectangle([17, 18, 39, 19], fill=(44, 68, 128))
    d.line([(17, 21), (33, 21)], fill=(96, 112, 148))
    d.rectangle([42, 20, 47, 22], fill=(214, 42, 50))

    # Mid-left: Burgundy spine seam & crisp white spine label card (x=8..24, y=35..44)
    d.rectangle([0, 32, 31, 47], outline=(72, 18, 28))
    d.line([(1, 33), (30, 33)], fill=(166, 62, 78))
    d.rectangle([8, 35, 24, 44], fill=(246, 244, 236), outline=(74, 18, 28))
    d.rectangle([9, 36, 23, 37], fill=(198, 42, 54))
    d.line([(10, 39), (22, 39)], fill=(36, 56, 108))
    d.line([(10, 41), (19, 41)], fill=(96, 104, 122))

    # Bottom-left: Manila folder stepped tabs & shadow seams
    d.rectangle([0, 48, 31, 63], outline=(146, 120, 74))
    # Upper stepped folder tab ridge
    d.line([(1, 52), (10, 52), (12, 50), (22, 50), (24, 52), (30, 52)], fill=(154, 126, 78))
    d.line([(1, 53), (10, 53), (12, 51), (22, 51), (24, 53), (30, 53)], fill=(244, 220, 164))
    # Lower stepped folder seam
    d.line([(1, 58), (30, 58)], fill=(152, 124, 76))
    d.line([(1, 59), (30, 59)], fill=(242, 218, 160))

    # Mid-right: Brushed chrome 3-ring spine border & rivets
    d.rectangle([32, 32, 63, 47], outline=(104, 112, 124))
    for rx in (39, 48, 57):
        d.rectangle([rx - 1, 39, rx + 1, 41], fill=(112, 120, 132))
        d.point((rx, 40), fill=(244, 248, 255))

    # Bottom-right: Faint pink margin line hint & clean sheet edge border
    d.line([(38, 49), (38, 62)], fill=(236, 188, 196))
    d.rectangle([32, 48, 63, 63], outline=(172, 168, 156))

    return img


def make_ruler_wood() -> Image.Image:
    """90s wooden school/office yardstick ruler w/ brass edge atlas (64x64).
    Top 2/3 (x=0..63, y=0..43): warm varnished honey-maple wood w/ crisp dark-ink inch/cm ticks along
                                BOTH top (y=1..11) and bottom (y=32..42), numeral dots & '12 IN' mark.
    Mid-lower band (x=0..63, y=44..53): clean warm varnished maple woodgrain without ticks (underside/ends).
    Bottom band (x=0..63, y=54..63): gleaming warm beveled metallic brass edge strip.
    """
    img = Image.new("RGB", (64, 64), (224, 178, 106))
    px = img.load()

    # Top 2/3 (x=0..63, y=0..43): Warm varnished honey-maple wood (~224, 178, 106)
    for y in range(44):
        varnish = int(math.exp(-((y - 21.0) ** 2) / 140.0) * 10)
        for x in range(64):
            grain = int(
                math.sin(y * 0.85 + math.sin(x * 0.11) * 1.4) * 7
                + math.sin(y * 2.4 + x * 0.05) * 3
            )
            streak = -7 if ((x * 13 + y * 29) % 47 == 0) else 0
            r = _clamp8(224 + grain + varnish + streak)
            g = _clamp8(178 + int((grain + varnish + streak) * 0.80))
            b = _clamp8(106 + int((grain + varnish + streak) * 0.56))
            px[x, y] = (r, g, b)

    # Mid-lower band (x=0..63, y=44..53): Clean warm varnished maple woodgrain (no ticks)
    for y in range(44, 54):
        ly = y - 44
        for x in range(64):
            grain = int(math.sin(ly * 0.95 + math.sin(x * 0.13) * 1.3) * 7)
            r = _clamp8(216 + grain)
            g = _clamp8(170 + int(grain * 0.80))
            b = _clamp8(98 + int(grain * 0.56))
            px[x, y] = (r, g, b)

    # Bottom band (x=0..63, y=54..63): Gleaming warm beveled metallic brass edge strip (~214, 176, 68)
    for y in range(54, 64):
        ly = y - 54
        for x in range(64):
            wave = int(math.sin(x * 0.22 + ly * 0.35) * 14)
            brush = (((x * 5 + y * 11) % 3) - 1) * 3
            if ly == 0:
                r, g, b = 144 + wave // 3, 108 + wave // 3, 34 + wave // 4
            elif ly in (1, 2):
                # Bright gold highlight streak (~248, 224, 124)
                r, g, b = 248 + wave // 2, 224 + wave // 2, 124 + wave
            elif ly in (3, 4, 5, 6):
                # Rich warm brass mid-band (~214, 176, 68)
                r, g, b = 214 + wave + brush, 176 + wave + brush, 68 + wave // 2 + brush
            elif ly in (7, 8):
                # Warm bronze bevel shadow (~156, 118, 38)
                r, g, b = 156 + wave // 2, 118 + wave // 2, 38 + wave // 3
            else:
                r, g, b = 122 + wave // 3, 88 + wave // 3, 26 + wave // 4
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)
    ink = (42, 28, 16)
    ink_soft = (76, 52, 30)

    # Subtle top/bottom wood edge bevels on ruler face (y=0..43)
    d.line([(0, 0), (63, 0)], fill=(244, 206, 138))
    d.line([(0, 43), (63, 43)], fill=(154, 112, 56))
    d.line([(0, 44), (63, 44)], fill=(238, 198, 130))
    d.line([(0, 53), (63, 53)], fill=(146, 104, 50))

    # Crisp dark-ink inch/cm graduation tick marks along BOTH top (y=1..11) and bottom (y=32..42)
    for x in range(2, 63, 2):
        offset = x - 4
        if offset >= 0 and offset % 8 == 0:
            # Tall 1-inch graduation tick
            d.line([(x, 1), (x, 11)], fill=ink)
            d.line([(x, 32), (x, 42)], fill=ink)
            # Clean pixel numeral marks adjacent to each tall inch tick
            d.rectangle([x - 1, 13, x + 1, 14], fill=ink_soft)
            d.point((x, 15), fill=ink)
            d.rectangle([x - 1, 29, x + 1, 30], fill=ink_soft)
            d.point((x, 28), fill=ink)
        elif offset >= 0 and offset % 4 == 0:
            # Medium 1/2-inch tick
            d.line([(x, 1), (x, 7)], fill=ink)
            d.line([(x, 36), (x, 42)], fill=ink)
        else:
            # Short 1/4-inch tick
            d.line([(x, 1), (x, 4)], fill=ink_soft)
            d.line([(x, 39), (x, 42)], fill=ink_soft)

    # Center "12 IN" vintage wooden ruler maker mark (y=19..24)
    d.line([(9, 21), (18, 21)], fill=ink_soft)
    d.line([(45, 21), (54, 21)], fill=ink_soft)
    glyphs = {
        "1": ["010", "110", "010", "010", "111"],
        "2": ["111", "001", "111", "100", "111"],
        "I": ["111", "010", "010", "010", "111"],
        "N": ["1001", "1101", "1011", "1001", "1001"],
    }
    text_layout = [("1", 21), ("2", 26), ("I", 33), ("N", 38)]
    for ch, gx0 in text_layout:
        rows = glyphs[ch]
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    px[gx0 + rx, 19 + ry] = ink

    return img


def make_ironing_board() -> Image.Image:
    """90s retro apartment ironing board ramp/prop atlas (64x64).
    Top 5/8 (x=0..63, y=0..39): pastel-blue & warm-cream striped quilted cotton pad w/ coral/teal micro-florals.
    Mid-lower strip (x=0..63, y=40..49): soft blue-grey quilted edge skirt & stitched piping.
    Bottom-left/mid (x=0..47, y=50..63): metallic chrome/brushed tubular steel X-legs w/ specular highlight.
    Bottom-right (x=48..63, y=50..63): dark charcoal non-slip rubber foot-cap patch w/ rib tread.
    """
    img = Image.new("RGB", (64, 64), (244, 238, 220))
    px = img.load()

    # Top 5/8 (x=0..63, y=0..39): Pastel-blue (~156, 198, 224) & warm-cream (~244, 238, 220) striped quilted cotton
    for y in range(40):
        for x in range(64):
            band = x % 16
            weave = 3 if ((x + y) % 2 == 0) else -3
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            if band < 8:
                # Pastel-blue stripe with subtle pale-sky pinstripe & edge shadow
                if band in (0, 7):
                    br, bg, bb = 134, 178, 206
                elif band in (3, 4):
                    br, bg, bb = 172, 210, 232
                else:
                    br, bg, bb = 156, 198, 224
            else:
                # Warm-cream stripe
                br, bg, bb = 244, 238, 220

            # Subtle quilted cotton diamond stitch lines every 16px
            if ((x + y) % 16 == 0 or (x - y) % 16 == 0) and ((x + y) % 2 == 0):
                br, bg, bb = br - 16, bg - 14, bb - 12

            px[x, y] = (_clamp8(br + weave + grain), _clamp8(bg + weave + grain), _clamp8(bb + weave + grain))

    # Dainty coral-pink & retro teal micro-floral diamond accents in cream stripes + cream dots in blue stripes
    for fy in (6, 16, 26, 35):
        for stripe_idx in range(4):
            cx = stripe_idx * 16 + 12
            if 1 <= cx <= 62 and 1 <= fy <= 38:
                # Tiny coral-pink diamond flower + teal leaf tips
                px[cx, fy] = (236, 108, 132)
                px[cx - 1, fy] = (244, 148, 164)
                px[cx + 1, fy] = (244, 148, 164)
                px[cx, fy - 1] = (244, 148, 164)
                px[cx, fy + 1] = (244, 148, 164)
                if cx - 2 >= 0 and fy + 1 <= 38:
                    px[cx - 2, fy + 1] = (62, 168, 166)
                if cx + 2 <= 63 and fy - 1 >= 0:
                    px[cx + 2, fy - 1] = (62, 168, 166)
            # Dainty cream diamond pip in the pastel-blue stripe
            bx = stripe_idx * 16 + 4
            by = fy + 4
            if 1 <= bx <= 62 and 1 <= by <= 38:
                px[bx, by] = (244, 238, 220)
                px[bx - 1, by] = (206, 226, 238)
                px[bx + 1, by] = (206, 226, 238)

    # Mid-lower strip (x=0..63, y=40..49): Soft blue-grey quilted edge skirt & stitched piping (~112, 146, 172)
    for y in range(40, 50):
        ly = y - 40
        for x in range(64):
            pleat = int(math.sin(x * 0.78) * 7)
            weave = 2 if ((x + y) % 2 == 0) else -2
            if ly == 0:
                r, g, b = 186 + pleat // 2, 212 + pleat // 2, 228 + pleat // 2  # piped cord highlight
            elif ly == 1:
                r, g, b = 78, 108, 132  # piping welt shadow
            elif ly == 6 and (x % 3 != 2):
                r, g, b = 226, 232, 234  # crisp dashed stitched hem thread
            elif ly >= 8:
                r, g, b = 74 + pleat // 2, 102 + pleat // 2, 126 + pleat // 2
            else:
                r, g, b = 112 + pleat + weave, 146 + pleat + weave, 172 + pleat + weave
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # Bottom-left/mid (x=0..47, y=50..63): Metallic chrome/brushed tubular steel X-legs (~188, 196, 206)
    for y in range(50, 64):
        ly = y - 50
        cyl = math.sin((ly / 13.0) * math.pi)
        for x in range(48):
            diag = int(math.sin(x * 0.20 + ly * 0.24) * 10)
            brush = (((x * 5 + y * 9) % 3) - 1) * 3
            if ly in (3, 4):
                v = 242 + diag // 2  # crisp specular tubular highlight line
            elif ly >= 10:
                v = 104 + diag // 2 - (ly - 10) * 10  # dark steel underside shadow
            else:
                v = int(154 + cyl * 42) + diag + brush
            px[x, y] = (_clamp8(v - 6), _clamp8(v), _clamp8(v + 10))

    # Bottom-right (x=48..63, y=50..63): Dark charcoal non-slip rubber foot-cap patch (~40, 42, 48)
    for y in range(50, 64):
        ly = y - 50
        for x in range(48, 64):
            lx = x - 48
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            rib = 14 if (ly % 3 == 1 and 2 <= lx <= 13) else (-10 if (ly % 3 == 2 and 2 <= lx <= 13) else 0)
            px[x, y] = (_clamp8(40 + rib + grain), _clamp8(42 + rib + grain), _clamp8(48 + rib + grain))

    d = ImageDraw.Draw(img)
    d.line([(0, 0), (63, 0)], fill=(252, 248, 236))
    d.line([(0, 39), (63, 39)], fill=(116, 148, 174))
    d.rectangle([0, 50, 47, 63], outline=(84, 92, 104))
    d.rectangle([48, 50, 63, 63], outline=(22, 24, 28))

    return img


def make_pallet_wood() -> Image.Image:
    """Weathered strip-mall pine wood shipping pallet atlas (64x64).
    Top 2/3 (x=0..63, y=0..41): 4 horizontal weathered pine deck planks w/ crisp seams, grain/knots & nailheads.
    Bottom 1/3 (x=0..63, y=42..63): darker rough-sawn support stringer lumber w/ bevels & faded blue stencil.
    """
    img = Image.new("RGB", (64, 64), (178, 138, 88))
    px = img.load()

    # 4 horizontal deck plank bands across y=0..41 alternating warm weathered pine & darker aged pine
    planks = [
        (0, 9, (178, 138, 88), 0.0),
        (11, 19, (158, 118, 72), 1.9),
        (21, 30, (176, 136, 86), 3.4),
        (32, 40, (156, 116, 70), 5.1),
    ]
    knots = [(18, 5, 3.2, 1.8), (44, 15, 2.8, 1.6), (25, 26, 3.4, 1.9), (49, 36, 2.6, 1.5)]

    for py0, py1, (br, bg, bb), phase in planks:
        for y in range(py0, py1 + 1):
            for x in range(64):
                grain = int(
                    math.sin(y * 0.92 + math.sin(x * 0.14 + phase) * 1.5) * 9
                    + math.sin(y * 2.3 + x * 0.06 + phase) * 3
                )
                weather = -7 if ((x * 17 + y * 31) % 37 == 0) else 0
                edge_lit = 14 if y == py0 else (-14 if y == py1 else 0)
                r = _clamp8(br + grain + weather + edge_lit)
                g = _clamp8(bg + int((grain + weather + edge_lit) * 0.80))
                b = _clamp8(bb + int((grain + weather + edge_lit) * 0.56))
                # Organic weathered wood knots
                for kx, ky, rx_k, ry_k in knots:
                    kd = math.hypot((x - kx) / rx_k, (y - ky) / ry_k)
                    if kd < 0.65:
                        r, g, b = 88, 60, 34
                    elif kd < 1.15:
                        r, g, b = _clamp8(r - 28), _clamp8(g - 24), _clamp8(b - 18)
                px[x, y] = (r, g, b)

    # Bottom 1/3 (x=0..63, y=42..63): Darker rough-sawn support stringer lumber (~134, 98, 58)
    for y in range(42, 64):
        ly = y - 42
        for x in range(64):
            grain = int(math.sin(ly * 0.78 + math.sin(x * 0.16) * 1.7) * 10)
            saw = -8 if (x % 3 == 0 and ((x + y) % 2 == 0)) else 4
            bevel = 14 if ly == 1 else (-18 if ly >= 20 else 0)
            end_shade = -24 if (x <= 2 or x >= 61) else (-10 if (x == 3 or x == 60) else 0)
            delta = grain + saw + bevel + end_shade
            px[x, y] = (
                _clamp8(134 + delta),
                _clamp8(98 + int(delta * 0.80)),
                _clamp8(58 + int(delta * 0.56)),
            )

    d = ImageDraw.Draw(img)
    # Crisp dark plank separator seams
    for seam_y in (10, 20, 31, 41):
        d.line([(0, seam_y), (63, seam_y)], fill=(56, 38, 22))
    d.line([(0, 42), (63, 42)], fill=(72, 50, 28))
    d.line([(0, 63), (63, 63)], fill=(64, 44, 24))

    # Pairs of dark galvanized nailhead dots near the ends & center of each plank
    for py0, py1, _, _ in planks:
        ny1 = py0 + 2
        ny2 = py1 - 2
        for nx in (5, 31, 57):
            for ny in (ny1, ny2):
                d.rectangle([nx, ny, nx + 1, ny + 1], fill=(44, 46, 50))
                d.point((nx, ny), fill=(134, 138, 144))

    # Subtle faded corporate-blue shipping stencil mark (x=40..58, y=47..57) blended over rough lumber
    def _stencil_px(sx: int, sy: int, alpha: float = 0.62) -> None:
        if 40 <= sx <= 58 and 47 <= sy <= 57:
            # Slight dry-brush weathered breaks
            if (sx * 13 + sy * 7) % 11 == 0:
                return
            r, g, b = px[sx, sy]
            tr, tg, tb = 42, 76, 138
            px[sx, sy] = (
                _clamp8(int(r * (1.0 - alpha) + tr * alpha)),
                _clamp8(int(g * (1.0 - alpha) + tg * alpha)),
                _clamp8(int(b * (1.0 - alpha) + tb * alpha)),
            )

    # Outer stencil frame box
    for sx in range(40, 59):
        _stencil_px(sx, 47)
        _stencil_px(sx, 57)
    for sy in range(47, 58):
        _stencil_px(40, sy)
        _stencil_px(58, sy)
    # Blocky stencil letters "PAL" inside frame (y=50..54)
    stencil_glyphs = [
        (43, ["111", "101", "111", "100", "100"]),  # P
        (48, ["010", "101", "111", "101", "101"]),  # A
        (53, ["100", "100", "100", "100", "111"]),  # L
    ]
    for gx0, rows in stencil_glyphs:
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    _stencil_px(gx0 + rx, 50 + ry, alpha=0.72)

    return img


def make_display_pyramid() -> Image.Image:
    """90s Blockbuster video-store display pyramid atlas (64x64).
    Top-left (x=0..31, y=0..31): deep royal-blue speckled laminate tier-top deck w/ 2px inset golden-yellow rim trim.
    Top-right (x=32..63, y=0..31): iconic 90s Blockbuster gold & navy 'NEW RELEASES' neon header marquee.
    Bottom half (x=0..63, y=32..63): vibrant 90s VHS tape box-art & spine display frieze inside royal-blue rails.
    """
    img = Image.new("RGB", (64, 64), (28, 62, 138))
    px = img.load()

    # Top-left (x=0..31, y=0..31): Deep Blockbuster-royal-blue speckled laminate/carpet deck (~28, 62, 138)
    for y in range(32):
        for x in range(32):
            h = (x * 37 + y * 71 + (x ^ y) * 19) % 37
            if h in (0, 17):
                px[x, y] = (46, 176, 184)   # crisp subtle teal laminate fleck
            elif h in (9, 28):
                px[x, y] = (238, 194, 54)   # crisp subtle gold carpet fleck
            elif h == 22:
                px[x, y] = (18, 42, 102)    # deep navy weave pore
            else:
                n = ((x * 5 + y * 11) % 3 - 1) * 4
                px[x, y] = (_clamp8(28 + n), _clamp8(62 + n), _clamp8(138 + n))

    # Top-right (x=32..63, y=0..31): Vibrant Blockbuster gold banner backdrop (~248, 198, 38)
    for y in range(32):
        for x in range(32, 64):
            grad = int(math.sin((y / 31.0) * math.pi) * 14)
            px[x, y] = (_clamp8(248 + grad // 2), _clamp8(198 + grad), _clamp8(38 + grad))

    d = ImageDraw.Draw(img)

    # Top-left: Clean royal-blue 2px outer lip + bold golden-yellow outer rim trim border (2px inset)
    d.rectangle([0, 0, 31, 31], outline=(16, 36, 90))
    d.rectangle([1, 1, 30, 30], outline=(28, 62, 138))
    d.rectangle([2, 2, 29, 29], outline=(255, 224, 76))
    d.rectangle([3, 3, 28, 28], outline=(238, 184, 30))
    d.rectangle([4, 4, 27, 27], outline=(18, 40, 98))

    # Top-right: Deep navy top/bottom rails + electric cyan/magenta 90s pinstripes + bold blue marquee letter blocks
    navy_rail = (18, 38, 92)
    d.rectangle([32, 0, 63, 4], fill=navy_rail)
    d.rectangle([32, 27, 63, 31], fill=navy_rail)
    d.line([(32, 0), (32, 31)], fill=navy_rail)
    d.line([(63, 0), (63, 31)], fill=navy_rail)
    # Crisp 90s electric cyan & hot magenta neon accent pinstripes
    d.line([(33, 5), (62, 5)], fill=(32, 232, 236))
    d.line([(33, 6), (62, 6)], fill=(236, 52, 154))
    d.line([(33, 25), (62, 25)], fill=(236, 52, 154))
    d.line([(33, 26), (62, 26)], fill=(32, 232, 236))
    # Glossy top gold shine strip
    d.line([(33, 7), (62, 7)], fill=(255, 234, 118))

    # Bold royal-blue pixel marquee lettering ("NEW" top row + stylized "RELEASES" blocks bottom row)
    marquee_blue = (18, 42, 112)
    marquee_shadow = (176, 128, 20)
    new_glyphs = [
        (38, ["1001", "1101", "1011", "1001", "1001"]),   # N
        (44, ["111", "100", "110", "100", "111"]),        # E
        (49, ["10001", "10001", "10101", "11011", "10001"]),  # W
        (56, ["1", "1", "1", "0", "1"]),                  # !
    ]
    for gx0, rows in new_glyphs:
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    px[gx0 + rx + 1, 10 + ry] = marquee_shadow
    for gx0, rows in new_glyphs:
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    px[gx0 + rx, 9 + ry] = marquee_blue
    bot_blocks = [(34, 37), (39, 41), (43, 46), (48, 50), (52, 55), (57, 61)]  # "RELEASES"
    for idx, (bx0, bx1) in enumerate(bot_blocks):
        d.rectangle([bx0 + 1, 18, bx1 + 1, 23], fill=marquee_shadow)
        d.rectangle([bx0, 17, bx1, 22], fill=marquee_blue)
        d.point((bx0 + 1, 19 + (idx % 2)), fill=(248, 198, 38))

    # Bottom half (x=0..63, y=32..63): Vibrant 1990s VHS tape box-art & spine display frieze
    # Deep royal-blue video-store shelf rails at y=32..34 and y=60..63
    d.rectangle([0, 32, 63, 34], fill=(24, 54, 128))
    d.line([(0, 32), (63, 32)], fill=(66, 108, 204))
    d.line([(0, 34), (63, 34)], fill=(12, 26, 66))

    # Dark shelf recess interior (y=35..59)
    d.rectangle([0, 35, 63, 59], fill=(14, 22, 48))

    # Packed upright colorful 90s rental VHS sleeves & front-facing mini cover-art boxes
    # Colors: crimson red, electric teal, bright yellow, hot magenta, crisp white, royal blue, neon orange
    vhs_tapes = [
        (5, 0, (218, 36, 48), (248, 96, 102), (252, 222, 58), (248, 246, 238)),   # crimson red
        (5, 1, (22, 196, 190), (96, 238, 234), (226, 48, 138), (252, 236, 86)),   # electric teal
        (4, 0, (250, 214, 42), (255, 240, 128), (24, 52, 132), (218, 36, 48)),    # bright yellow
        (5, 1, (226, 46, 138), (252, 114, 184), (34, 228, 228), (248, 246, 240)), # hot magenta
        (5, 0, (244, 244, 238), (255, 255, 255), (218, 38, 52), (34, 72, 168)),   # crisp white
        (4, 1, (36, 78, 198), (94, 138, 242), (252, 214, 46), (244, 244, 238)),   # royal blue
        (5, 0, (246, 116, 28), (255, 168, 86), (26, 42, 104), (252, 236, 94)),    # neon orange
        (5, 1, (214, 34, 54), (246, 94, 108), (246, 244, 236), (34, 202, 198)),   # crimson red
        (4, 0, (24, 192, 188), (96, 238, 234), (252, 218, 46), (26, 38, 92)),     # electric teal
        (5, 1, (248, 212, 44), (255, 238, 124), (226, 46, 138), (24, 48, 122)),   # bright yellow
        (5, 0, (244, 244, 238), (255, 255, 255), (246, 116, 28), (28, 188, 184)), # crisp white
    ]
    tx = 1
    for idx, (w, drop, base_c, hi_c, art1_c, art2_c) in enumerate(vhs_tapes):
        x0 = tx
        x1 = min(62, tx + w - 1)
        if x0 > 61:
            break
        y0 = 36 + drop
        y1 = 59
        d.rectangle([x0, y0, x1, y1], fill=base_c)
        d.line([(x0, y0), (x0, y1)], fill=hi_c)
        d.line([(x0, y0), (x1, y0)], fill=hi_c)
        # Tiny cover-art stripes & title graphics on each VHS sleeve
        d.rectangle([x0 + 1, y0 + 2, x1 - 1, y0 + 5], fill=art1_c)
        d.line([(x0 + 1, y0 + 7), (x1 - 1, y0 + 7)], fill=art2_c)
        d.rectangle([x0 + 1, y0 + 10, x1 - 1, y0 + 15], fill=art2_c)
        d.line([(x0 + 1, y0 + 12 + (idx % 2)), (x1 - 1, y0 + 12 + (idx % 2))], fill=art1_c)
        # Bottom Blockbuster yellow/blue rental sticker pip
        d.rectangle([x0 + 1, y1 - 3, x1 - 1, y1 - 1], fill=(248, 206, 44) if idx % 2 == 0 else art1_c)
        tx = x1 + 2  # leaves crisp 1px dark separator

    # Bottom royal-blue shelf rail (y=60..63) with signature Blockbuster gold lip
    d.rectangle([0, 60, 63, 63], fill=(24, 54, 128))
    d.line([(0, 60), (63, 60)], fill=(248, 202, 42))
    d.line([(0, 61), (63, 61)], fill=(54, 96, 188))
    d.line([(0, 63), (63, 63)], fill=(12, 24, 62))

    return img


# --- 13 SPRINT 5 NEO-PS1 PROP & FURNITURE ATLAS TEXTURES (64x64) ---


def make_paperclip() -> Image.Image:
    """90s desk paperclip wire finish atlas (64x64).
    TOP (x=0..63, y=0..31): Polished shiny chrome/steel wire finish.
    BL (x=0..31, y=32..63): Glossy 90s brass/gold paperclip wire finish.
    BR (x=32..63, y=32..63): Electric 90s teal vinyl-coated wire finish.
    """
    img = Image.new("RGB", (64, 64), (215, 224, 236))
    px = img.load()

    # TOP (x=0..63, y=0..31): Polished shiny chrome/steel wire finish
    for y in range(32):
        # Cylindrical reflection profile around wire circumference
        cyl = math.sin((y / 31.0) * math.pi)
        for x in range(64):
            wave = int(math.sin(x * 0.22 + y * 0.18) * 10)
            glint = 0
            if y in (6, 7, 8):
                # Crisp primary white specular glint band (250, 252, 255)
                r, g, b = 250, 252, 255
            elif y in (5, 9):
                r, g, b = 232 + wave // 3, 238 + wave // 3, 246 + wave // 3
            elif y in (15, 16):
                # Sharp chrome dark reflection horizon line (112, 124, 142)
                r, g, b = 112 + wave // 2, 124 + wave // 2, 142 + wave // 2
            elif y in (22, 23):
                # Secondary crisp specular bounce glint
                r, g, b = 242 + wave // 3, 246 + wave // 3, 252 + wave // 3
            elif y in (0, 1, 29, 30, 31):
                # Steel edge shadow lines
                r, g, b = 112 + wave // 3, 124 + wave // 3, 142 + wave // 3
            else:
                v = int(172 + cyl * 48) + wave
                r, g, b = v - 6, v + 2, v + 14
            # Diagonal bright chrome sparkle streak
            if 18 <= (x + y * 2) % 36 <= 20 and y not in (0, 1, 15, 16, 30, 31):
                glint = 22
            px[x, y] = (_clamp8(r + glint), _clamp8(g + glint), _clamp8(b + glint))

    # BL (x=0..31, y=32..63): Glossy 90s brass/gold paperclip wire finish
    for y in range(32, 64):
        ly = y - 32
        cyl = math.sin((ly / 31.0) * math.pi)
        for x in range(32):
            wave = int(math.sin(x * 0.26 + ly * 0.22) * 10)
            if ly in (6, 7, 8):
                r, g, b = 255, 236, 132
                if ly == 7:
                    r, g, b = 255, 248, 194
            elif ly in (5, 9):
                r, g, b = 248, 218, 96
            elif ly in (16, 17):
                # Warm bronze reflection band (152, 104, 24)
                r, g, b = 152 + wave // 2, 104 + wave // 2, 24 + wave // 3
            elif ly in (23, 24):
                r, g, b = 250, 224, 112
            elif ly in (0, 1, 29, 30, 31):
                r, g, b = 152 + wave // 3, 104 + wave // 3, 24
            else:
                r = int(202 + cyl * 42) + wave
                g = int(156 + cyl * 44) + wave
                b = int(42 + cyl * 28) + wave // 2
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Electric 90s teal vinyl-coated wire finish
    for y in range(32, 64):
        ly = y - 32
        cyl = math.sin((ly / 31.0) * math.pi)
        for x in range(32, 64):
            lx = x - 32
            sheen = int(math.sin(lx * 0.22 + ly * 0.18) * 6)
            if ly in (6, 7, 8):
                # Bright cyan vinyl highlight (118, 242, 238) + crisp white-cyan core
                r, g, b = (188, 254, 250) if ly == 7 else (118, 242, 238)
            elif ly in (5, 9):
                r, g, b = 78 + sheen, 224 + sheen, 220 + sheen
            elif ly in (0, 1, 27, 28, 29, 30, 31):
                # Deep teal underside edge (18, 112, 114)
                r, g, b = 18 + sheen // 2, 112 + sheen // 2, 114 + sheen // 2
            elif ly in (22, 23):
                # Soft bounce highlight along lower vinyl curve
                r, g, b = 54 + sheen, 212 + sheen, 208 + sheen
            else:
                r = int(24 + cyl * 20) + sheen
                g = int(152 + cyl * 52) + sheen
                b = int(150 + cyl * 48) + sheen
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    return img


def make_tamagotchi() -> Image.Image:
    """90s Tamagotchi virtual pet keychain atlas (64x64).
    TL (x=0..31, y=0..31): Glossy hot-magenta egg shell w/ yellow/cyan zig-zag crack & confetti decals.
    TR (x=32..63, y=0..31): Recessed olive-green pixel LCD w/ yellow crack-bezel, cyber-pet sprite & status icons.
    BL (x=0..31, y=32..63): Sunshine-yellow rubberized shell trim & tactile A/B/C buttons.
    BR (x=32..63, y=32..63): Polished silver-chrome ball-chain & keychain ring metal.
    """
    img = Image.new("RGB", (64, 64), (236, 56, 148))
    px = img.load()

    # TL (x=0..31, y=0..31): Glossy 90s hot-magenta egg shell (236, 56, 148)
    for y in range(32):
        for x in range(32):
            dist = math.hypot((x - 11.5) / 17.0, (y - 10.5) / 17.0)
            shade = int((1.0 - min(1.3, dist)) * 34)
            r = _clamp8(236 + shade)
            g = _clamp8(56 + max(-24, shade))
            b = _clamp8(148 + shade)
            px[x, y] = (r, g, b)

    # TR background (x=32..63, y=0..31): Hot-magenta corner shell framing yellow crack bezel
    for y in range(32):
        for x in range(32, 64):
            px[x, y] = (224, 48, 138)

    # BL (x=0..31, y=32..63): Sunshine-yellow rubberized shell trim (252, 214, 52)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            grain = ((x * 7 + y * 13) % 3 - 1) * 3
            dome = int(math.sin((ly / 31.0) * math.pi) * 10)
            px[x, y] = (_clamp8(252 + grain), _clamp8(210 + dome + grain), _clamp8(48 + dome + grain))

    # BR (x=32..63, y=32..63): Polished silver-chrome ball-chain & keychain ring metal (204, 212, 222)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            # Repeating glossy silver-chrome beads + linear chrome ring sheen
            bx = (lx % 8) - 3.5
            by = (ly % 8) - 3.5
            r_bead = math.hypot(bx, by)
            diag = int(math.sin((lx + ly) * 0.28) * 16)
            if r_bead < 1.3:
                v = 252  # bright specular bead glint
            elif r_bead < 2.6:
                v = 212 + diag // 2
            elif r_bead < 3.5:
                v = 158 + diag // 2
            else:
                v = 96  # dark steel seam between chain links/beads
            px[x, y] = (_clamp8(v - 4), _clamp8(v), _clamp8(v + 8))

    d = ImageDraw.Draw(img)

    # TL: Playful yellow/cyan zig-zag crack & 90s confetti decal accents + glossy shell highlight
    d.rectangle([0, 0, 31, 31], outline=(168, 28, 102))
    # Glossy top-left egg highlight arc
    d.polygon([(4, 6), (11, 3), (14, 5), (7, 9)], fill=(255, 168, 216))
    d.line([(5, 6), (10, 4)], fill=(255, 240, 248))
    # Playful electric-cyan & sunshine-yellow zig-zag lightning/crack stripes
    zig_y = [(3, 18), (7, 14), (11, 19), (16, 13), (21, 19), (26, 14), (29, 17)]
    d.line(zig_y, fill=(255, 224, 52), width=2)
    zig_c = [(3, 24), (8, 21), (13, 26), (18, 21), (23, 26), (28, 22)]
    d.line(zig_c, fill=(44, 238, 236), width=2)
    # 90s confetti triangles & dots
    for cx, cy, col in (
        (19, 6, (255, 226, 54)),
        (25, 8, (46, 238, 236)),
        (14, 9, (255, 246, 224)),
        (7, 27, (255, 226, 54)),
        (24, 28, (255, 246, 224)),
    ):
        d.rectangle([cx, cy, cx + 1, cy + 1], fill=col)

    # TR: Bright yellow jagged crack-bezel framing recessed olive-green pixel LCD screen
    yellow_bz = (252, 214, 52)
    yellow_hi = (255, 240, 128)
    yellow_sh = (188, 138, 20)
    # Jagged crack-shell polygon around screen (x=33..62, y=1..30)
    crack_poly = [
        (34, 6), (37, 2), (42, 4), (47, 1), (53, 4), (58, 2), (61, 6),
        (60, 12), (62, 17), (60, 24), (57, 29), (51, 27), (46, 30), (41, 27), (36, 29), (33, 24),
        (35, 17), (33, 11),
    ]
    d.polygon(crack_poly, fill=yellow_bz, outline=yellow_sh)
    d.line([(37, 3), (47, 2), (57, 3)], fill=yellow_hi)

    # Recessed olive-green pixel LCD screen (x=38..57, y=6..25)
    lcd_bg = (154, 178, 124)
    lcd_sh = (122, 144, 96)
    lcd_dark = (28, 38, 28)
    d.rectangle([37, 5, 58, 26], fill=lcd_sh, outline=(96, 108, 72))
    d.rectangle([38, 6, 57, 25], fill=lcd_bg)
    # Top & left inner recess shadow
    d.line([(38, 6), (57, 6)], fill=(128, 150, 102))
    d.line([(38, 6), (38, 25)], fill=(128, 150, 102))

    # Tiny dark-pixel status icons top (y=7..8) and bottom (y=23..24)
    for ix in (40, 45, 50, 54):
        d.rectangle([ix, 7, ix + 1, 8], fill=lcd_dark)
        d.rectangle([ix, 23, ix + 1, 24], fill=lcd_dark)
    d.point((41, 7), fill=lcd_bg)
    d.point((51, 23), fill=lcd_bg)

    # Cute dark-pixel cyber-pet sprite centered at x=43..52, y=11..20
    pet_rows = [
        "0010000100",
        "0011111100",
        "0111111110",
        "1101111011",
        "1111111111",
        "1110110111",
        "0111001110",
        "0011111100",
        "0010000100",
        "0110000110",
    ]
    for ry, row in enumerate(pet_rows):
        for rx, ch in enumerate(row):
            if ch == "1":
                px[43 + rx, 11 + ry] = lcd_dark

    # BL: Warm rubberized bevel border & 3 tactile A/B/C buttons
    d.rectangle([0, 32, 31, 63], outline=(196, 146, 22))
    d.line([(1, 33), (30, 33)], fill=(255, 240, 134))
    d.line([(1, 33), (1, 62)], fill=(255, 236, 118))
    d.line([(1, 62), (30, 62)], fill=(196, 146, 22))
    d.line([(30, 33), (30, 62)], fill=(196, 146, 22))
    # Subtle sculpted A / B / C rubber button domes
    for bx, by in ((7, 46), (16, 51), (25, 46)):
        d.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=(196, 146, 22))
        d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=(255, 224, 72))
        d.point((bx - 1, by - 1), fill=(255, 248, 192))

    # BR: Subtle metallic ring frame
    d.rectangle([32, 32, 63, 63], outline=(104, 112, 126))

    return img


def make_cassette() -> Image.Image:
    """90s audio mixtape cassette atlas (64x64).
    TOP (x=0..63, y=0..31): Full cassette face w/ smoky-charcoal border, neon teal & sunset orange mixtape label,
                            lined white writing area & central dark tape window showing twin white toothed spool reels!
    BL (x=0..31, y=32..63): Matte smoky-charcoal molded plastic shell w/ bevel highlights & corner screw pips.
    BR (x=32..63, y=32..63): Spool hub detail (white 6-tooth reel cog + dark brown magnetic tape + silver pinch roller).
    """
    img = Image.new("RGB", (64, 64), (42, 44, 52))
    px = img.load()

    # BL (x=0..31, y=32..63): Matte smoky-charcoal molded plastic shell (42, 44, 52)
    for y in range(32, 64):
        for x in range(32):
            grain = ((x * 11 + y * 17) % 3 - 1) * 3
            px[x, y] = (_clamp8(42 + grain), _clamp8(44 + grain), _clamp8(52 + grain))

    # BR (x=32..63, y=32..63): Dark smoked casing backdrop + concentric brown magnetic tape ring
    for y in range(32, 64):
        for x in range(32, 64):
            dist = math.hypot(x - 47.5, y - 47.5)
            if 5.2 <= dist <= 13.0:
                # Dark brown magnetic tape ring (78, 46, 30) with concentric sheen
                ring = int(math.sin(dist * 2.4) * 10)
                sheen = 12 if (x - 47.5) * (y - 47.5) > 0 else -6
                px[x, y] = (_clamp8(78 + ring + sheen), _clamp8(46 + ring // 2 + sheen // 2), _clamp8(30 + ring // 3))
            else:
                grain = ((x * 7 + y * 13) % 3 - 1) * 2
                px[x, y] = (_clamp8(34 + grain), _clamp8(36 + grain), _clamp8(44 + grain))

    d = ImageDraw.Draw(img)

    # TOP (x=0..63, y=0..31): Smoky-charcoal cassette outer shell & bevels
    d.rectangle([0, 0, 63, 31], fill=(42, 44, 52), outline=(22, 24, 30))
    d.line([(1, 1), (62, 1)], fill=(74, 78, 90))
    d.line([(1, 1), (1, 30)], fill=(74, 78, 90))
    d.line([(1, 30), (62, 30)], fill=(24, 26, 32))
    d.line([(62, 1), (62, 30)], fill=(24, 26, 32))

    # Corner screw pips on TOP cassette face
    for sx, sy in ((3, 3), (60, 3), (3, 28), (60, 28)):
        d.rectangle([sx - 1, sy - 1, sx + 1, sy + 1], fill=(24, 26, 32))
        d.point((sx, sy), fill=(154, 162, 174))

    # Bold 90s mixtape paper label (x=5..58, y=3..24)
    d.rectangle([5, 3, 58, 24], fill=(246, 244, 234), outline=(176, 172, 162))
    # Neon teal + sunset orange + gold top mixtape stripes
    d.rectangle([6, 4, 57, 6], fill=(28, 212, 206))
    d.line([(6, 4), (57, 4)], fill=(104, 244, 238))
    d.rectangle([6, 7, 57, 9], fill=(248, 118, 42))
    d.line([(6, 10), (57, 10)], fill=(252, 216, 62))

    # Lined white writing area (y=11..15) with handwritten dark-ink mixtape strokes
    d.line([(8, 13), (55, 13)], fill=(184, 198, 212))
    d.line([(8, 15), (55, 15)], fill=(184, 198, 212))
    for lx0, lx1 in ((10, 16), (19, 24), (27, 36), (40, 48)):
        d.line([(lx0, 12), (lx1, 12)], fill=(38, 44, 62))
    d.rectangle([50, 11, 55, 14], fill=(28, 212, 206))  # Side A badge

    # Central dark tape window (x=14..49, y=16..23) showing dark tape & twin white toothed spool reels
    d.rectangle([14, 16, 49, 23], fill=(24, 26, 32), outline=(88, 92, 102))
    # Visible magnetic tape strip in middle of window
    d.rectangle([26, 17, 37, 22], fill=(78, 46, 30))
    d.line([(26, 19), (37, 19)], fill=(112, 70, 46))
    # Twin white toothed spool reels centered at (20, 19.5) and (43, 19.5)
    for rx in (20, 43):
        d.ellipse([rx - 3, 17, rx + 3, 22], fill=(244, 244, 240))
        d.rectangle([rx - 1, 19, rx + 1, 20], fill=(26, 28, 34))
        # Crisp white cog teeth pips
        for tx, ty in ((rx, 17), (rx, 22), (rx - 3, 19), (rx + 3, 19)):
            d.point((tx, ty), fill=(188, 192, 200))

    # Lower trapezoidal tape-head bridge ridge (y=25..30)
    d.polygon([(12, 30), (15, 25), (48, 25), (51, 30)], fill=(54, 58, 68), outline=(26, 28, 34))
    d.line([(16, 26), (47, 26)], fill=(82, 86, 98))
    for hx in (20, 31, 43):
        d.rectangle([hx, 27, hx + 1, 28], fill=(18, 20, 26))

    # BL: Matte smoky-charcoal molded shell bevels & 4 corner screw pips
    d.rectangle([0, 32, 31, 63], outline=(24, 26, 32))
    d.line([(1, 33), (30, 33)], fill=(74, 78, 90))
    d.line([(1, 33), (1, 62)], fill=(74, 78, 90))
    d.line([(1, 62), (30, 62)], fill=(24, 26, 32))
    d.line([(30, 33), (30, 62)], fill=(24, 26, 32))
    d.rectangle([4, 36, 27, 59], outline=(58, 62, 72))
    for sx, sy in ((4, 36), (27, 36), (4, 59), (27, 59)):
        d.rectangle([sx - 1, sy - 1, sx + 1, sy + 1], fill=(24, 26, 32))
        d.point((sx, sy), fill=(168, 176, 188))

    # BR: White 6-tooth reel cog + silver pinch roller accents
    cx, cy = 48, 48
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(244, 244, 240), outline=(156, 162, 172))
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(26, 28, 34))
    # 6 crisp white inward teeth pointing toward axle center
    for i in range(6):
        ang = i * (math.pi / 3.0)
        tx = int(round(cx + math.cos(ang) * 3.0))
        ty = int(round(cy + math.sin(ang) * 3.0))
        d.point((tx, ty), fill=(244, 244, 240))
    # Silver pinch roller & guide pins at BR bottom corners
    d.rectangle([34, 56, 38, 61], fill=(198, 206, 216), outline=(92, 98, 110))
    d.line([(35, 57), (35, 60)], fill=(248, 250, 255))
    d.rectangle([57, 56, 61, 61], fill=(198, 206, 216), outline=(92, 98, 110))
    d.line([(58, 57), (58, 60)], fill=(248, 250, 255))
    d.rectangle([32, 32, 63, 63], outline=(22, 24, 30))

    return img


def make_game_cart() -> Image.Image:
    """90s retro game cartridge atlas (64x64).
    TL (x=0..31, y=0..31): Cool-grey molded cartridge plastic w/ crisp horizontal grip-rib shading bands.
    TR (x=32..63, y=0..31): Metallic gold special-edition cartridge accent/trim.
    BL (x=0..31, y=32..63): Vivid recessed front game cartridge sticker art!
    BR (x=32..63, y=32..63): Bottom PCB edge-connector slot (dark cavity, green PCB strip, golden brass pin teeth).
    """
    img = Image.new("RGB", (64, 64), (168, 172, 178))
    px = img.load()

    # TL (x=0..31, y=0..31): Chunky 90s cool-grey molded cartridge plastic (168, 172, 178) w/ grip ribs
    for y in range(32):
        for x in range(32):
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            if 4 <= y <= 14 and y % 3 == 1:
                # Grip-rib highlight ridge
                r, g, b = 198, 202, 208
            elif 4 <= y <= 14 and y % 3 == 2:
                # Grip-rib recessed groove
                r, g, b = 122, 126, 134
            else:
                r, g, b = 168 + grain, 172 + grain, 178 + grain
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # TR (x=32..63, y=0..31): Metallic gold special-edition cartridge accent/trim (228, 184, 54)
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            diag = lx * 0.7 + y * 0.8
            wave = int(math.sin(diag * 0.24) * 16)
            if 13 <= (lx + y) <= 16:
                r, g, b = 252, 224, 114
                if lx + y == 14:
                    r, g, b = 255, 244, 178
            elif 34 <= (lx + y) <= 36:
                r, g, b = 248, 218, 104
            elif 23 <= (lx + y) <= 26:
                r, g, b = 152 + wave // 2, 112 + wave // 2, 22
            else:
                r, g, b = 228 + wave, 184 + wave, 54 + wave // 2
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Cosmic royal-blue/purple backdrop for front cartridge sticker
    for y in range(32, 64):
        ly = y - 32
        t = ly / 31.0
        for x in range(32):
            if 2 <= x <= 29 and 34 <= y <= 61:
                # Cosmic royal-blue -> purple gradient
                r = int(24 + t * 52)
                g = int(22 + t * 14)
                b = int(96 + t * 44)
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
            else:
                px[x, y] = (156, 160, 166)

    d = ImageDraw.Draw(img)

    # TL: Outer molded bevel & embossed downward arrow notch
    d.rectangle([0, 0, 31, 31], outline=(112, 116, 124))
    d.line([(1, 1), (30, 1)], fill=(208, 212, 218))
    d.line([(1, 1), (1, 30)], fill=(204, 208, 214))
    d.polygon([(12, 22), (19, 22), (15, 27)], fill=(138, 142, 150))

    # TR: Crisp deep gold outer edge trim
    d.rectangle([32, 0, 63, 31], outline=(152, 112, 22))
    d.line([(33, 1), (62, 1)], fill=(252, 224, 114))
    d.line([(33, 1), (33, 30)], fill=(252, 224, 114))

    # BL: Recessed cartridge sticker frame & vibrant 90s cover art
    d.rectangle([1, 33, 30, 62], outline=(98, 102, 110))
    d.rectangle([2, 34, 29, 61], outline=(228, 232, 238))
    # Twinkling stars in upper cosmic sky
    for sx, sy in ((5, 36), (11, 37), (24, 36), (27, 39), (7, 46)):
        d.point((sx, sy), fill=(255, 250, 220))
    # Glowing synthwave horizon sunset disc behind grid
    d.ellipse([10, 44, 21, 55], fill=(236, 54, 148))
    d.rectangle([10, 50, 21, 55], fill=(42, 24, 112))
    # Cyan retro horizon perspective grid (y=50..60)
    d.rectangle([3, 50, 28, 60], fill=(22, 18, 72))
    for gy in (50, 52, 55, 59):
        d.line([(3, gy), (28, gy)], fill=(34, 232, 236))
    for gx_top, gx_bot in ((15, 15), (12, 8), (18, 22), (9, 3), (21, 28)):
        d.line([(gx_top, 50), (gx_bot, 60)], fill=(34, 232, 236))
    # Bold red & golden-yellow pixel title banner (x=4..27, y=38..45)
    d.rectangle([4, 38, 27, 45], fill=(232, 40, 52), outline=(255, 218, 46))
    d.line([(5, 39), (26, 39)], fill=(255, 112, 102))
    # Chunky golden pixel title letters inside banner
    for tx in (6, 10, 14, 18, 22):
        d.rectangle([tx, 40, tx + 2, 43], fill=(255, 228, 62))
        d.point((tx + 1, 42), fill=(232, 40, 52))
    # Official white/gold seal badge in bottom-right of sticker
    d.ellipse([22, 54, 28, 60], fill=(252, 248, 236), outline=(238, 192, 52))
    d.point((25, 57), fill=(214, 42, 52))

    # BR (x=32..63, y=32..63): Bottom PCB edge-connector slot
    d.rectangle([32, 32, 63, 63], fill=(28, 30, 36))
    # Outer cool-grey plastic cartridge shell rim framing the slot cavity
    d.rectangle([32, 32, 63, 35], fill=(142, 146, 154))
    d.rectangle([32, 60, 63, 63], fill=(142, 146, 154))
    d.line([(32, 35), (63, 35)], fill=(76, 80, 88))
    d.line([(32, 60), (63, 60)], fill=(182, 186, 194))
    # Green PCB strip (y=40..55) inside dark cavity
    d.rectangle([34, 40, 61, 55], fill=(36, 118, 68), outline=(20, 74, 42))
    d.line([(35, 41), (60, 41)], fill=(62, 156, 98))
    # Gleaming golden brass edge-connector pin teeth (236, 192, 58)
    for pin_x in range(36, 60, 3):
        d.rectangle([pin_x, 42, pin_x + 1, 53], fill=(236, 192, 58))
        d.line([(pin_x, 43), (pin_x, 48)], fill=(255, 236, 134))
        d.point((pin_x + 1, 53), fill=(156, 116, 24))

    return img


def make_donut_box() -> Image.Image:
    """90s pastel pink bakery donut box & glazed donuts atlas (64x64).
    TOP (x=0..63, y=0..31): Pastel bakery-pink cardboard lid w/ retro crimson/cream bakery emblem & scalloped white trim.
    BL (x=0..31, y=32..63): Clean bakery-pink cardboard side walls w/ crisp cream inner crease strip.
    BR LEFT (x=32..47, y=32..63): Golden donut dough + hot-pink strawberry frosting glaze w/ rainbow sprinkles.
    BR RIGHT (x=48..63, y=32..63): Golden donut dough + rich chocolate-fudge glaze w/ yellow & teal sprinkles.
    """
    img = Image.new("RGB", (64, 64), (248, 172, 196))
    px = img.load()

    # TOP (x=0..63, y=0..31): Pastel bakery-pink cardboard lid (248, 172, 196)
    for y in range(32):
        for x in range(64):
            grain = ((x * 9 + y * 17) % 3 - 1) * 2
            px[x, y] = (_clamp8(248 + grain), _clamp8(172 + grain), _clamp8(196 + grain))

    # BL (x=0..31, y=32..63): Clean bakery-pink cardboard side walls (244, 158, 186)
    for y in range(32, 64):
        for x in range(32):
            grain = ((x * 7 + y * 13) % 3 - 1) * 2
            px[x, y] = (_clamp8(244 + grain), _clamp8(158 + grain), _clamp8(186 + grain))

    # BR LEFT (x=32..47, y=32..63): Strawberry frosted donut
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 48):
            lx = x - 32
            drip = int(math.sin(lx * 0.85) * 2.2)
            if ly < 20 + drip:
                # Hot-pink strawberry frosting glaze
                gloss = 28 if ly in (5, 6, 7) else (-14 if ly >= 18 + drip else 0)
                px[x, y] = (_clamp8(246 + gloss), _clamp8(72 + gloss), _clamp8(148 + gloss))
            elif ly == 20 + drip:
                # Glaze lip shadow
                px[x, y] = (176, 42, 98)
            else:
                # Golden donut dough bottom edge w/ pale center fry-line
                if ly in (25, 26):
                    px[x, y] = (244, 210, 142)
                else:
                    toast = ((x * 5 + y * 11) % 3 - 1) * 4
                    px[x, y] = (_clamp8(216 + toast), _clamp8(154 + toast), _clamp8(76 + toast))

    # BR RIGHT (x=48..63, y=32..63): Chocolate-fudge frosted donut
    for y in range(32, 64):
        ly = y - 32
        for x in range(48, 64):
            lx = x - 48
            drip = int(math.cos(lx * 0.82) * 2.2)
            if ly < 20 + drip:
                # Rich chocolate-fudge glaze w/ glossy sheen
                gloss = 34 if ly in (5, 6, 7) else (-16 if ly >= 18 + drip else 0)
                px[x, y] = (_clamp8(88 + gloss), _clamp8(46 + gloss // 2), _clamp8(28 + gloss // 3))
            elif ly == 20 + drip:
                px[x, y] = (46, 22, 12)
            else:
                # Golden donut dough bottom edge
                if ly in (25, 26):
                    px[x, y] = (244, 210, 142)
                else:
                    toast = ((x * 5 + y * 11) % 3 - 1) * 4
                    px[x, y] = (_clamp8(216 + toast), _clamp8(154 + toast), _clamp8(76 + toast))

    d = ImageDraw.Draw(img)

    # TOP: Folded cardboard crease lines, scalloped white trim & retro crimson/cream bakery emblem stripe
    d.rectangle([0, 0, 63, 31], outline=(204, 122, 150))
    d.line([(1, 1), (62, 1)], fill=(255, 208, 224))
    d.line([(1, 1), (1, 30)], fill=(255, 204, 220))
    # Corner tuck crease lines
    d.line([(2, 2), (6, 6)], fill=(214, 134, 162))
    d.line([(61, 2), (57, 6)], fill=(214, 134, 162))
    d.line([(2, 29), (6, 25)], fill=(214, 134, 162))
    d.line([(61, 29), (57, 25)], fill=(214, 134, 162))

    # Scalloped white bakery border (x=4..59, y=4..27)
    white_cream = (252, 248, 240)
    d.rectangle([5, 5, 58, 26], outline=white_cream)
    for sx in range(6, 58, 4):
        d.rectangle([sx, 4, sx + 1, 5], fill=white_cream)
        d.rectangle([sx, 26, sx + 1, 27], fill=white_cream)
    for sy in range(7, 25, 4):
        d.rectangle([4, sy, 5, sy + 1], fill=white_cream)
        d.rectangle([58, sy, 59, sy + 1], fill=white_cream)

    # Retro crimson & cream horizontal bakery ribbon stripe + oval emblem
    crimson = (204, 38, 62)
    d.rectangle([7, 13, 56, 18], fill=crimson)
    d.line([(7, 12), (56, 12)], fill=white_cream)
    d.line([(7, 19), (56, 19)], fill=white_cream)
    d.ellipse([18, 7, 45, 24], fill=white_cream, outline=crimson)
    d.ellipse([20, 9, 43, 22], fill=crimson)
    # Crisp cream bakery lettering/donut emblem inside oval
    d.ellipse([23, 12, 29, 18], fill=(248, 172, 196), outline=white_cream)
    d.point((26, 15), fill=crimson)
    d.rectangle([32, 13, 40, 14], fill=white_cream)
    d.rectangle([32, 16, 38, 17], fill=(255, 222, 92))

    # BL: Bakery-pink side wall bevel, lid shadow & crisp cream inner crease strip
    d.rectangle([0, 32, 31, 63], outline=(196, 114, 144))
    d.rectangle([1, 33, 30, 35], fill=(214, 126, 158))  # lid overhang lip shadow
    d.line([(1, 36), (30, 36)], fill=(255, 196, 216))
    # Subtle side fold line
    d.line([(15, 36), (15, 57)], fill=(222, 138, 168))
    # Crisp cream inner cardboard crease strip near bottom (y=58..61)
    d.rectangle([1, 58, 30, 61], fill=(246, 236, 218))
    d.line([(1, 58), (30, 58)], fill=(208, 146, 164))
    d.line([(1, 62), (30, 62)], fill=(216, 132, 162))

    # BR LEFT sprinkles (strictly within x=33..46, y=34..49): yellow, cyan, white, red
    strawberry_sprinkles = [
        (34, 35, 36, 35, (255, 224, 52)),
        (41, 36, 43, 37, (44, 232, 236)),
        (36, 39, 37, 41, (254, 252, 248)),
        (43, 40, 45, 40, (232, 38, 50)),
        (34, 44, 36, 45, (44, 232, 236)),
        (39, 43, 41, 44, (255, 224, 52)),
        (43, 45, 45, 46, (254, 252, 248)),
        (36, 47, 38, 47, (232, 38, 50)),
        (41, 48, 42, 49, (255, 224, 52)),
    ]
    for x0, y0, x1, y1, col in strawberry_sprinkles:
        d.line([(x0, y0), (x1, y1)], fill=col)

    # BR RIGHT sprinkles (strictly within x=49..62, y=34..49): vibrant yellow & teal
    choco_sprinkles = [
        (50, 35, 52, 36, (255, 224, 54)),
        (57, 35, 59, 35, (38, 224, 214)),
        (53, 39, 55, 40, (38, 224, 214)),
        (59, 39, 61, 40, (255, 224, 54)),
        (50, 43, 52, 43, (38, 224, 214)),
        (55, 44, 57, 45, (255, 224, 54)),
        (60, 44, 61, 46, (38, 224, 214)),
        (52, 47, 54, 48, (255, 224, 54)),
        (57, 48, 59, 48, (38, 224, 214)),
    ]
    for x0, y0, x1, y1, col in choco_sprinkles:
        d.line([(x0, y0), (x1, y1)], fill=col)

    return img


def make_desk_lamp() -> Image.Image:
    """Vintage 90s emerald-glass & brass banker's desk lamp atlas (64x64).
    TL (x=0..31, y=0..31): Polished vintage banker's brass w/ gold specular streaks & bronze shadow.
    TR (x=32..63, y=0..31): Iconic emerald-green cased glass cowl shade exterior.
    BL (x=0..31, y=32..63): Warm glowing creamy-white glass underside & soft incandescent amber glow.
    BR (x=32..63, y=32..63): Dark bronze felt base pad & vintage brass switch/pull-chain detail.
    """
    img = Image.new("RGB", (64, 64), (214, 174, 68))
    px = img.load()

    # TL (x=0..31, y=0..31): Polished vintage banker's brass (214, 174, 68)
    for y in range(32):
        for x in range(32):
            cyl = math.sin((x / 31.0) * math.pi)
            wave = int(math.sin(y * 0.24 + x * 0.16) * 8)
            if x in (8, 9, 10):
                # Bright gold specular streak (252, 230, 134)
                r, g, b = (255, 246, 192) if x == 9 else (252, 230, 134)
            elif x in (17, 18):
                # Antique bronze reflection shadow (132, 96, 28)
                r, g, b = 132 + wave // 2, 96 + wave // 2, 28
            elif x in (23, 24):
                r, g, b = 246, 220, 118
            elif x in (0, 1, 30, 31):
                r, g, b = 132, 96, 28
            else:
                r = int(172 + cyl * 52) + wave
                g = int(134 + cyl * 48) + wave
                b = int(40 + cyl * 34) + wave // 2
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # TR (x=32..63, y=0..31): Iconic emerald-green cased glass cowl shade exterior (20, 138, 72)
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            if y in (0, 1, 29, 30, 31):
                # Deep forest rim (12, 76, 38)
                r, g, b = 12, 76, 38
            elif y in (7, 8, 9, 10):
                # Glossy curved mint highlight band (74, 212, 128)
                if y == 8 and 4 <= lx <= 27:
                    r, g, b = 148, 242, 182
                else:
                    r, g, b = 74, 212, 128
            elif y in (6, 11):
                r, g, b = 44, 174, 98
            else:
                curve = int(math.sin((y / 31.0) * math.pi) * 24)
                sheen = int(math.sin(lx * 0.18) * 6)
                r = 16 + curve // 3 + sheen // 2
                g = 114 + curve + sheen
                b = 58 + curve // 2 + sheen // 2
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Warm glowing creamy-white glass underside & soft incandescent amber glow
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            dist = min(1.0, math.hypot((x - 15.5) / 17.0, (ly - 15.5) / 17.0))
            # (255, 246, 206) center -> (248, 214, 122) outer incandescent amber
            r = int(255 * (1.0 - dist) + 244 * dist)
            g = int(246 * (1.0 - dist) + 204 * dist)
            b = int(206 * (1.0 - dist) + 108 * dist)
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Dark bronze felt base pad (56, 42, 24)
    for y in range(32, 64):
        for x in range(32, 64):
            felt = ((x * 13 + y * 29) % 5 - 2) * 3
            px[x, y] = (_clamp8(56 + felt), _clamp8(42 + felt), _clamp8(24 + felt))

    d = ImageDraw.Draw(img)
    # TL subtle brass molding trim lines
    d.line([(0, 0), (31, 0)], fill=(132, 96, 28))
    d.line([(0, 31), (31, 31)], fill=(132, 96, 28))
    # TR crisp emerald rim accent
    d.line([(32, 2), (63, 2)], fill=(38, 166, 92))
    d.line([(32, 28), (63, 28)], fill=(16, 98, 52))
    # BL soft warm edge frame
    d.rectangle([0, 32, 31, 63], outline=(218, 172, 82))
    # BR dark bronze rim + brass beaded pull-chain & vintage switch detail
    d.rectangle([32, 32, 63, 63], outline=(34, 24, 14))
    d.rectangle([34, 34, 61, 61], outline=(78, 58, 34))
    # Brass pull-chain vertical beads along x=42
    for by in range(36, 56, 4):
        d.ellipse([40, by, 43, by + 3], fill=(214, 174, 68), outline=(124, 88, 24))
        d.point((41, by + 1), fill=(255, 242, 168))
    # Brass acorn finial pull at bottom of chain
    d.rectangle([40, 56, 43, 60], fill=(228, 188, 76), outline=(124, 88, 24))
    d.point((41, 57), fill=(255, 242, 168))
    # Vintage brass rotary switch medallion at x=53, y=47
    d.ellipse([49, 43, 57, 51], fill=(214, 174, 68), outline=(112, 78, 22))
    d.ellipse([51, 45, 55, 49], fill=(252, 230, 134))
    d.line([(50, 47), (56, 47)], fill=(128, 92, 26))

    return img


def make_lava_lamp() -> Image.Image:
    """90s retro glowing lava lamp atlas (64x64).
    TL (x=0..31, y=0..31): Brushed anodized silver-chrome rocket base & pointed metal cap.
    TR (x=32..63, y=0..31): Deep metallic indigo/chrome collar ring & base trim.
    BOT (x=0..63, y=32..63): Full wrap-around glowing cyan-turquoise liquid bottle w/ hot-magenta lava blobs & glass glint!
    """
    img = Image.new("RGB", (64, 64), (192, 200, 212))
    px = img.load()

    # TL (x=0..31, y=0..31): Brushed anodized silver-chrome rocket base & cap (192, 200, 212)
    for y in range(32):
        lathe = ((y * 7) % 3 - 1) * 4
        for x in range(32):
            if x in (8, 9, 10, 11):
                # Gleaming vertical specular stripe (248, 252, 255)
                r, g, b = 248, 252, 255
            elif x in (7, 12):
                r, g, b = 224 + lathe, 230 + lathe, 240 + lathe
            elif x in (17, 18, 19):
                # Charcoal anodized reflection shadow (94, 102, 118)
                r, g, b = 94 + lathe, 102 + lathe, 118 + lathe
            elif x in (23, 24):
                r, g, b = 232 + lathe, 238 + lathe, 246 + lathe
            elif x in (0, 1, 30, 31):
                r, g, b = 104, 112, 128
            else:
                cyl = math.sin((x / 31.0) * math.pi)
                v = int(152 + cyl * 50) + lathe
                r, g, b = v - 6, v, v + 12
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # TR (x=32..63, y=0..31): Deep metallic indigo/chrome collar ring & base trim (58, 66, 94)
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            if y in (0, 1, 2, 29, 30, 31):
                # Bright silver chrome lip trim
                v = 244 if y in (1, 30) else 188
                px[x, y] = (v - 4, v, _clamp8(v + 8))
            else:
                cyl = math.sin((lx / 31.0) * math.pi)
                spec = 42 if lx in (9, 10, 11) else (-18 if lx in (18, 19) else 0)
                r = int(42 + cyl * 24) + spec
                g = int(48 + cyl * 28) + spec
                b = int(72 + cyl * 34) + spec
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BOT (x=0..63, y=32..63): Full wrap-around glowing 90s glass bottle!
    # Luminous electric cyan-turquoise liquid (24,206,224) -> (44,142,218)
    # Floating glowing hot-magenta lava wax blobs (248,48,162) w/ bright pink-white cores (255,168,224)
    blobs = [
        (13.0, 44.0, 5.2, 6.2),   # large rising blob
        (26.0, 53.0, 6.0, 4.4),   # mid-low floating blob
        (37.0, 40.0, 4.4, 4.8),   # upper hovering blob
        (49.0, 49.0, 5.4, 5.8),   # large curved blob
        (58.0, 41.0, 3.2, 3.4),   # small drifting droplet
        (5.0, 55.0, 4.6, 4.0),    # warm lower droplet
        (20.0, 37.0, 2.8, 2.8),   # tiny top wax bead
    ]
    for y in range(32, 64):
        ly = y - 32
        t = ly / 31.0
        for x in range(64):
            # Base electric cyan-turquoise liquid gradient
            r = int(24 * (1.0 - t) + 44 * t)
            g = int(206 * (1.0 - t) + 142 * t)
            b = int(224 * (1.0 - t) + 218 * t)

            # Smooth metaball field for organic lava wax blobs + resting bottom wax pool
            field = 0.0
            for bx, by, rx_b, ry_b in blobs:
                # Wrap horizontally for seamless bottle wrap-around!
                dx = min(abs(x - bx), 64.0 - abs(x - bx))
                dy = y - by
                d2 = (dx / rx_b) ** 2 + (dy / ry_b) ** 2
                field += 1.0 / (d2 + 0.18)
            # Resting bottom lava wax pool wave
            pool_h = 59.5 + math.sin(x * 0.25) * 1.4
            if y >= pool_h:
                field += 1.8

            if field >= 1.55:
                # Bright glowing pink-white core (255, 168, 224)
                r, g, b = 255, 168, 224
            elif field >= 1.05:
                # Hot-magenta neon lava wax body (248, 48, 162)
                r, g, b = 248, 48, 162
            elif field >= 0.88:
                # Crisp deep magenta rim for 3D pop
                r, g, b = 186, 26, 128
            elif field >= 0.72:
                # Soft glowing magenta-cyan halo bloom in liquid
                r = _clamp8(int(r * 0.65 + 224 * 0.35))
                g = _clamp8(int(g * 0.65 + 98 * 0.35))
                b = _clamp8(int(b * 0.65 + 206 * 0.35))

            # Crisp vertical white glass reflection glint stripes!
            if x in (9, 10) and 34 <= y <= 61:
                if x == 9:
                    r, g, b = _clamp8(int(r * 0.25 + 255 * 0.75)), _clamp8(int(g * 0.25 + 255 * 0.75)), _clamp8(int(b * 0.25 + 255 * 0.75))
                else:
                    r, g, b = _clamp8(int(r * 0.55 + 240 * 0.45)), _clamp8(int(g * 0.55 + 252 * 0.45)), _clamp8(int(b * 0.55 + 255 * 0.45))
            elif x == 42 and 35 <= y <= 60:
                r, g, b = _clamp8(int(r * 0.55 + 236 * 0.45)), _clamp8(int(g * 0.55 + 252 * 0.45)), _clamp8(int(b * 0.55 + 255 * 0.45))

            px[x, y] = (r, g, b)

    return img


def make_pc_tower() -> Image.Image:
    """Classic 1995 Pentium 90 beige PC tower atlas (64x64).
    TL (x=0..31, y=0..31): Classic putty-beige PC steel case top/sides w/ panel seams & top highlight.
    TR (x=32..63, y=0..31): Detailed PC tower FRONT BEZEL (CD-ROM, floppy w/ LED, '90' Turbo LED, switches, P90 badge, vents).
    BL (x=0..31, y=32..63): Rear steel I/O backplane (PSU fan grille, dark port cutouts & PCI brackets).
    BR (x=32..63, y=32..63): Recessed beige drive-bay plastic & dark vent slats w/ green/amber LED pips.
    """
    img = Image.new("RGB", (64, 64), (212, 204, 184))
    px = img.load()

    # TL (x=0..31, y=0..31): Putty-beige PC steel case top/sides (212, 204, 184)
    for y in range(32):
        for x in range(32):
            coat = ((x * 7 + y * 11) % 3 - 1) * 2
            px[x, y] = (_clamp8(212 + coat), _clamp8(204 + coat), _clamp8(184 + coat))

    # BL (x=0..31, y=32..63): Rear steel I/O backplane (156, 158, 154)
    for y in range(32, 64):
        for x in range(32):
            steel = ((x * 5 + y * 13) % 3 - 1) * 3
            px[x, y] = (_clamp8(156 + steel), _clamp8(158 + steel), _clamp8(154 + steel))

    # BR (x=32..63, y=32..63): Recessed beige drive-bay plastic (176, 168, 148)
    for y in range(32, 64):
        for x in range(32, 64):
            coat = ((x * 9 + y * 15) % 3 - 1) * 2
            px[x, y] = (_clamp8(176 + coat), _clamp8(168 + coat), _clamp8(148 + coat))

    d = ImageDraw.Draw(img)

    # TL: Case panel seams & crisp top highlight
    d.rectangle([0, 0, 31, 31], outline=(164, 156, 138))
    d.line([(1, 1), (30, 1)], fill=(232, 226, 208))
    d.line([(1, 1), (1, 30)], fill=(232, 226, 208))
    d.line([(5, 1), (5, 30)], fill=(172, 164, 146))
    d.line([(6, 1), (6, 30)], fill=(228, 222, 204))
    d.rectangle([9, 10, 26, 24], outline=(186, 178, 160))

    # TR (x=32..63, y=0..31): Detailed 1995 PC tower FRONT BEZEL
    d.rectangle([32, 0, 63, 31], fill=(212, 204, 184), outline=(142, 134, 118))
    d.line([(33, 1), (62, 1)], fill=(234, 228, 210))
    d.line([(33, 1), (33, 30)], fill=(230, 224, 206))

    # Top 5.25" CD-ROM drive bay (x=35..60, y=2..7)
    d.rectangle([35, 2, 60, 7], fill=(196, 188, 168), outline=(126, 120, 106))
    d.rectangle([37, 3, 55, 5], fill=(216, 210, 192), outline=(138, 132, 118))  # CD tray door
    d.point((37, 6), fill=(44, 44, 48))     # headphone jack
    d.point((41, 6), fill=(52, 236, 94))    # green CD activity LED
    d.rectangle([57, 5, 59, 6], fill=(154, 148, 134))  # eject button

    # 3.5" floppy drive bay (x=35..60, y=9..13)
    d.rectangle([35, 9, 60, 13], fill=(192, 184, 164), outline=(126, 120, 106))
    d.line([(38, 11), (54, 11)], fill=(42, 42, 46))  # floppy disk slot
    d.rectangle([45, 10, 47, 12], fill=(42, 42, 46))  # center notch
    d.point((37, 12), fill=(52, 238, 92))             # green floppy LED
    d.rectangle([56, 11, 58, 12], fill=(224, 218, 200))  # floppy eject button

    # Glowing green digital "90" Turbo MHz LED on black window (x=35..44, y=15..20)
    d.rectangle([35, 15, 44, 20], fill=(18, 24, 20), outline=(118, 112, 98))
    led_g = (56, 248, 102)
    # Mini 3x4 pixel "9" at x=36..38 and "0" at x=40..42
    for rx, ry in (
        (36, 16), (37, 16), (38, 16), (36, 17), (38, 17), (36, 18), (37, 18), (38, 18), (38, 19),
        (40, 16), (41, 16), (42, 16), (40, 17), (42, 17), (40, 18), (42, 18), (40, 19), (41, 19), (42, 19),
    ):
        px[rx, ry] = led_g

    # Big tactile Power & Turbo switches (x=46..53, y=15..20)
    d.rectangle([46, 15, 49, 20], fill=(234, 228, 212), outline=(112, 106, 94))
    d.point((47, 16), fill=(228, 52, 48))   # red power indicator
    d.rectangle([51, 15, 53, 18], fill=(186, 178, 160), outline=(108, 102, 90))  # Turbo button
    d.point((52, 19), fill=(248, 184, 42))  # amber HDD LED

    # Blue/gold "P90" case badge (x=55..60, y=15..20)
    d.rectangle([55, 15, 60, 20], fill=(32, 82, 184), outline=(244, 238, 222))
    d.line([(56, 18), (59, 18)], fill=(248, 206, 54))
    d.point((56, 16), fill=(255, 255, 255))
    d.point((58, 16), fill=(255, 255, 255))

    # Lower horizontal intake vent louvers (x=35..60, y=22..29)
    for vy in (22, 24, 26, 28):
        d.line([(35, vy), (60, vy)], fill=(52, 50, 46))
        d.line([(35, vy + 1), (60, vy + 1)], fill=(184, 176, 158))

    # BL: Rear I/O backplane details
    d.rectangle([0, 32, 31, 63], outline=(96, 98, 96))
    # PSU fan grille (x=3..14, y=35..46)
    d.ellipse([3, 35, 14, 46], fill=(34, 36, 40), outline=(112, 114, 112))
    d.line([(4, 40), (13, 40)], fill=(96, 98, 98))
    d.line([(8, 36), (8, 45)], fill=(96, 98, 98))
    d.ellipse([7, 39, 10, 42], fill=(64, 66, 70))
    # Black AC power socket & red voltage toggle
    d.rectangle([18, 36, 26, 41], fill=(28, 30, 34), outline=(102, 104, 102))
    d.rectangle([20, 38, 24, 39], fill=(168, 172, 178))
    d.rectangle([20, 43, 24, 45], fill=(208, 42, 46))
    # Dark I/O port cutouts (keyboard DIN + teal/magenta parallel/serial ports)
    d.ellipse([4, 48, 8, 51], fill=(32, 34, 38))
    d.rectangle([11, 48, 20, 50], fill=(186, 48, 126), outline=(42, 44, 48))
    d.rectangle([22, 48, 28, 50], fill=(34, 158, 154), outline=(42, 44, 48))
    # PCI expansion slot brackets (y=53..61)
    for bx in range(4, 28, 4):
        d.rectangle([bx, 53, bx + 2, 61], fill=(186, 188, 184), outline=(88, 90, 88))
        d.line([(bx + 1, 55), (bx + 1, 59)], fill=(48, 50, 54))

    # BR: Recessed beige drive-bay plastic, dark vent slats & LED pips
    d.rectangle([32, 32, 63, 63], outline=(112, 106, 92))
    d.line([(33, 33), (62, 33)], fill=(198, 190, 172))
    for sy in range(36, 57, 4):
        d.rectangle([35, sy, 60, sy + 1], fill=(54, 52, 48))
        d.line([(35, sy + 2), (60, sy + 2)], fill=(194, 186, 166))
    # Crisp green & amber drive-bay status LED pips
    d.rectangle([36, 59, 39, 61], fill=(52, 238, 96), outline=(42, 44, 40))
    d.rectangle([42, 59, 45, 61], fill=(248, 178, 42), outline=(42, 44, 40))

    return img


def make_printer() -> Image.Image:
    """90s putty-beige desktop inkjet printer atlas (64x64).
    TL (x=0..31, y=0..31): Putty-beige molded inkjet chassis w/ taupe accent stripe & top bevel highlight.
    TR (x=32..63, y=0..31): Front control panel & dark output mouth (Ready/Jam LEDs, buttons, DeskJet bar).
    BL (x=0..31, y=32..63): Crisp bright white printer paper sheet w/ neat dark-blue/teal chart & text lines.
    BR (x=32..63, y=32..63): Dark slate-grey paper-tray plastic & ribbed feed rollers.
    """
    img = Image.new("RGB", (64, 64), (214, 208, 192))
    px = img.load()

    # TL (x=0..31, y=0..31): Putty-beige molded inkjet chassis (214, 208, 192)
    for y in range(32):
        for x in range(32):
            coat = ((x * 7 + y * 13) % 3 - 1) * 2
            px[x, y] = (_clamp8(214 + coat), _clamp8(208 + coat), _clamp8(192 + coat))

    # BR (x=32..63, y=32..63): Dark slate-grey paper-tray plastic & ribbed feed rollers (88, 92, 98)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            if ly % 3 == 0:
                r, g, b = 64, 68, 74
            elif ly % 3 == 1:
                r, g, b = 108, 112, 118
            else:
                r, g, b = 88, 92, 98
            # Twin dark rubber pickup roller sleeves at x=38..44 and x=51..57
            if (6 <= lx <= 12 or 19 <= lx <= 25) and 6 <= ly <= 25:
                knurl = 10 if (ly % 2 == 0) else -8
                r, g, b = 44 + knurl, 46 + knurl, 52 + knurl
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # TL: Top bevel highlight, lid seam & taupe accent stripe (152, 146, 134)
    d.rectangle([0, 0, 31, 31], outline=(146, 140, 128))
    d.line([(1, 1), (30, 1)], fill=(238, 234, 222))
    d.line([(1, 1), (1, 30)], fill=(234, 230, 218))
    d.rectangle([1, 18, 30, 22], fill=(152, 146, 134))
    d.line([(1, 18), (30, 18)], fill=(122, 116, 106))
    d.line([(1, 23), (30, 23)], fill=(232, 226, 212))

    # TR (x=32..63, y=0..31): Front control panel & dark output mouth
    d.rectangle([32, 0, 63, 31], fill=(214, 208, 192), outline=(142, 136, 124))
    d.line([(33, 1), (62, 1)], fill=(238, 234, 222))
    # 90s cyan/blue "DeskJet" branding bar (x=35..49, y=4..8)
    d.rectangle([35, 4, 49, 6], fill=(32, 92, 186))
    d.rectangle([35, 7, 49, 8], fill=(38, 198, 214))
    d.line([(37, 5), (47, 5)], fill=(236, 242, 250))

    # Control panel cluster (x=51..61, y=3..14)
    d.rectangle([51, 3, 61, 14], fill=(74, 78, 86), outline=(52, 56, 62))
    # Glowing teal/green Ready LED + amber Jam LED
    d.rectangle([53, 5, 55, 6], fill=(44, 236, 138))
    d.rectangle([58, 5, 59, 6], fill=(248, 172, 36))
    # Grey Feed & Power buttons
    d.rectangle([53, 9, 56, 12], fill=(182, 186, 192), outline=(44, 46, 52))
    d.rectangle([57, 9, 60, 12], fill=(156, 160, 168), outline=(44, 46, 52))

    # Wide dark slate-grey paper output mouth slot (x=34..61, y=16..28)
    d.rectangle([34, 16, 61, 28], fill=(32, 36, 42), outline=(118, 122, 128))
    d.line([(35, 17), (60, 17)], fill=(18, 20, 24))
    d.rectangle([36, 24, 59, 27], fill=(64, 68, 76))  # output tray lip
    d.line([(36, 24), (59, 24)], fill=(132, 136, 144))

    # BL (x=0..31, y=32..63): Crisp bright white printer paper sheet (248, 248, 242)
    d.rectangle([0, 32, 31, 63], fill=(248, 248, 242))
    # Subtle paper edge shadow
    d.line([(0, 62), (31, 62)], fill=(208, 210, 204))
    d.line([(0, 63), (31, 63)], fill=(186, 188, 182))
    d.line([(30, 32), (30, 63)], fill=(214, 216, 210))
    d.line([(31, 32), (31, 63)], fill=(188, 190, 184))
    # Neat dark-blue/teal printed report header, text lines & bar chart
    d.rectangle([4, 35, 26, 38], fill=(28, 88, 148))
    d.line([(4, 39), (26, 39)], fill=(38, 178, 184))
    for ty, tx1 in ((42, 24), (45, 21), (48, 25)):
        d.line([(4, ty), (tx1, ty)], fill=(58, 66, 82))
    # Crisp printed bar chart on lower half (y=51..59)
    d.line([(4, 59), (26, 59)], fill=(86, 94, 108))
    for bx, bh, col in ((6, 4, (36, 176, 182)), (11, 7, (32, 92, 186)), (16, 5, (218, 56, 72)), (21, 8, (36, 176, 182))):
        d.rectangle([bx, 59 - bh, bx + 3, 58], fill=col)

    # BR border
    d.rectangle([32, 32, 63, 63], outline=(46, 50, 56))

    return img


def make_shopping_basket() -> Image.Image:
    """90s cherry-red supermarket shopping basket atlas (64x64).
    TL (x=0..31, y=0..31): Vibrant cherry-red molded plastic rim & solid frame.
    TR (x=32..63, y=0..31): Red plastic ventilated side-wall lattice + white/yellow store emblem plaque.
    BL (x=0..31, y=32..63): Red molded waffle-grid basket floor.
    BR (x=32..63, y=32..63): Shiny chrome wire carrying handles & dark charcoal comfort grip sleeves.
    """
    img = Image.new("RGB", (64, 64), (216, 36, 44))
    px = img.load()

    # TL (x=0..31, y=0..31): Vibrant cherry-red molded plastic rim & solid frame (216, 36, 44)
    for y in range(32):
        cyl = math.sin((y / 31.0) * math.pi)
        for x in range(32):
            if y in (5, 6, 7):
                r, g, b = 248, 86, 88
                if y == 6:
                    r, g, b = 255, 134, 132
            elif y in (0, 1, 28, 29, 30, 31):
                r, g, b = 146, 18, 26
            else:
                r = _clamp8(int(196 + cyl * 30))
                g = _clamp8(int(28 + cyl * 16))
                b = _clamp8(int(34 + cyl * 16))
            px[x, y] = (r, g, b)

    # BR (x=32..63, y=32..63): Shiny chrome wire handles (214, 220, 228) & dark charcoal grip sleeve (48, 52, 60)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            if 10 <= ly <= 21:
                # Dark charcoal molded comfort grip sleeve band (48, 52, 60)
                if ly in (12, 13):
                    r, g, b = 86, 92, 102
                elif ly in (10, 21):
                    r, g, b = 26, 28, 34
                else:
                    rib = 10 if (lx % 3 == 0) else -6
                    r, g, b = 48 + rib, 52 + rib, 60 + rib
            else:
                # Shiny chrome carrying handle wire
                sub = ly if ly < 10 else (ly - 22)
                if sub in (3, 4):
                    r, g, b = 250, 252, 255
                elif sub in (0, 8, 9):
                    r, g, b = 116, 124, 138
                else:
                    wave = int(math.sin(lx * 0.25) * 10)
                    r, g, b = 214 + wave, 220 + wave, 228 + wave
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # TL subtle rim bevel
    d.rectangle([0, 0, 31, 31], outline=(146, 18, 26))

    # TR (x=32..63, y=0..31): Red plastic ventilated side-wall lattice + store emblem plaque
    d.rectangle([32, 0, 63, 31], fill=(216, 36, 44), outline=(146, 18, 26))
    d.rectangle([32, 1, 63, 3], fill=(248, 86, 88))
    d.rectangle([32, 28, 63, 30], fill=(158, 22, 30))
    # Crisp dark recessed rectangular vent slots (78, 16, 22)
    for row_y in (6, 12, 18, 23):
        for col_x in range(34, 60, 5):
            d.rectangle([col_x, row_y, col_x + 3, row_y + 3], fill=(78, 16, 22))
            d.line([(col_x, row_y), (col_x + 3, row_y)], fill=(48, 10, 14))
            d.line([(col_x, row_y + 4), (col_x + 3, row_y + 4)], fill=(242, 74, 78))
    # Small white/yellow store emblem plaque centered at x=41..54, y=10..20
    d.rectangle([41, 10, 54, 20], fill=(248, 246, 238), outline=(146, 18, 26))
    d.rectangle([42, 11, 53, 14], fill=(252, 214, 48))
    d.line([(43, 16), (52, 16)], fill=(216, 36, 44))
    d.line([(44, 18), (51, 18)], fill=(36, 86, 178))

    # BL (x=0..31, y=32..63): Red molded waffle-grid basket floor (188, 28, 36)
    d.rectangle([0, 32, 31, 63], fill=(188, 28, 36), outline=(126, 16, 24))
    for gy in range(34, 61, 5):
        for gx in range(2, 29, 5):
            d.rectangle([gx, gy, gx + 2, gy + 2], fill=(108, 16, 22))
            d.point((gx + 3, gy + 3), fill=(236, 68, 72))

    return img


def make_loft_bed() -> Image.Image:
    """90s dorm loft bed wood, tartan plaid & pillow atlas (64x64).
    TL (x=0..31, y=0..31): Warm honey-pine dorm loft wood w/ crisp grain, dowel bolt heads & bevel trim.
    TR (x=32..63, y=0..31): Cozy 90s flannel tartan plaid mattress top (forest-teal, burgundy, mustard, cream).
    BL (x=0..31, y=32..63): Quilted cream mattress side ticking w/ pale blue-grey piping & diamond stitches.
    BR TOP (x=32..63, y=32..47): Pastel sky-blue/cream folded pillow fabric.
    BR BOT (x=32..63, y=48..63): Darker underside pine slats.
    """
    img = Image.new("RGB", (64, 64), (192, 142, 82))
    px = img.load()

    # TL (x=0..31, y=0..31): Warm honey-pine dorm loft wood (192, 142, 82)
    for y in range(32):
        for x in range(32):
            grain = int(math.sin(y * 0.72 + math.sin(x * 0.18) * 1.4) * 9 + math.sin(y * 2.1) * 3)
            px[x, y] = (
                _clamp8(192 + grain),
                _clamp8(142 + int(grain * 0.80)),
                _clamp8(82 + int(grain * 0.56)),
            )

    # TR (x=32..63, y=0..31): Cozy 90s flannel tartan plaid mattress top
    # Forest-teal (32,112,114) + burgundy-red (176,46,58) + mustard-gold (232,188,68) + cream (242,234,212)
    for y in range(32):
        py = y % 16
        for x in range(32, 64):
            px_m = (x - 32) % 16
            twill = 5 if ((x + y) % 2 == 0) else -5
            in_bx = 0 <= px_m <= 4
            in_by = 0 <= py <= 4
            is_cream = (px_m == 2 or py == 2)
            is_mustard = (px_m == 10 or py == 10)
            if is_cream and ((x + y) % 2 == 0 or (px_m == 2 and py == 2)):
                r, g, b = 242, 234, 212
            elif is_mustard:
                r, g, b = 232, 188, 68
            elif in_bx and in_by:
                # Deep burgundy-plum woven intersection
                r, g, b = 128, 38, 52
            elif in_bx or in_by:
                # Burgundy-red flannel band blended cleanly over teal
                if (x + y) % 2 == 0:
                    r, g, b = 176, 46, 58
                else:
                    r, g, b = 112, 68, 80
            else:
                # Deep forest-teal base field
                r, g, b = 32, 112, 114
            px[x, y] = (_clamp8(r + twill), _clamp8(g + twill), _clamp8(b + twill))

    # BL (x=0..31, y=32..63): Quilted cream mattress side ticking (236, 232, 218)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            weave = 2 if ((x + y) % 2 == 0) else -2
            r, g, b = 236 + weave, 232 + weave, 218 + weave
            # Subtle diamond quilt stitching lines every 10px
            if 4 <= ly <= 27 and ((x + ly) % 10 == 0 or (x - ly) % 10 == 0):
                if (x + ly) % 2 == 0:
                    r, g, b = 188, 194, 196
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR TOP (x=32..63, y=32..47): Pastel sky-blue/cream folded pillow fabric (186, 214, 232)
    for y in range(32, 48):
        ly = y - 32
        fold = int(math.sin((ly / 15.0) * math.pi) * 14)
        for x in range(32, 64):
            lx = x - 32
            weave = 3 if ((x + y) % 2 == 0) else -3
            if lx % 8 == 0:
                # Subtle cream pinstripe on pillowcase
                r, g, b = 238, 234, 222
            else:
                r, g, b = 182 + fold + weave, 210 + fold + weave, 228 + fold + weave
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR BOT (x=32..63, y=48..63): Darker underside pine slats (136, 94, 48)
    for y in range(48, 64):
        ly = y - 48
        for x in range(32, 64):
            if ly % 4 == 0:
                # Dark shadow gap between slats
                px[x, y] = (62, 40, 20)
            else:
                grain = int(math.sin(ly * 1.1 + math.sin(x * 0.22) * 1.2) * 8)
                lit = 12 if ly % 4 == 1 else (-10 if ly % 4 == 3 else 0)
                px[x, y] = (
                    _clamp8(136 + grain + lit),
                    _clamp8(94 + int((grain + lit) * 0.78)),
                    _clamp8(48 + int((grain + lit) * 0.56)),
                )

    d = ImageDraw.Draw(img)

    # TL: Honey-pine bevel trim & recessed metallic dowel bolt heads
    d.rectangle([0, 0, 31, 31], outline=(132, 90, 44))
    d.line([(1, 1), (30, 1)], fill=(224, 178, 114))
    d.line([(1, 1), (1, 30)], fill=(218, 172, 108))
    for bx, by in ((5, 5), (26, 5), (5, 26), (26, 26)):
        d.ellipse([bx - 1, by - 1, bx + 1, by + 1], fill=(168, 174, 182), outline=(88, 62, 32))
        d.point((bx, by), fill=(62, 66, 74))

    # BL: Pale blue-grey top/bottom mattress piping welt seams
    d.rectangle([0, 32, 31, 34], fill=(154, 172, 190))
    d.line([(0, 35), (31, 35)], fill=(120, 134, 150))
    d.rectangle([0, 61, 31, 63], fill=(154, 172, 190))
    d.line([(0, 60), (31, 60)], fill=(120, 134, 150))

    # BR TOP: Crisp cream pillowcase hem & soft fold crease
    d.rectangle([32, 32, 63, 47], outline=(132, 162, 186))
    d.line([(33, 34), (62, 34)], fill=(242, 238, 226))
    d.line([(33, 45), (62, 45)], fill=(138, 168, 192))

    return img


def make_conference_table() -> Image.Image:
    """90s corporate polished walnut & chrome conference table atlas (64x64).
    TOP (x=0..63, y=0..31): Polished dark walnut tabletop w/ inlaid gold/brass pinstripe & recessed cable hatch.
    BL (x=0..31, y=32..63): Rich dark beveled walnut apron & underside wood.
    BR (x=32..63, y=32..63): Sleek brushed gunmetal/chrome corporate pedestal steel & dark charcoal foot trim.
    """
    img = Image.new("RGB", (64, 64), (126, 72, 40))
    px = img.load()

    # TOP (x=0..63, y=0..31): Polished dark walnut tabletop (118,66,36) -> (146,86,48)
    for y in range(32):
        for x in range(64):
            grain = int(
                math.sin(y * 0.78 + math.sin(x * 0.11) * 1.6) * 11
                + math.sin(y * 2.1 + x * 0.06) * 4
            )
            # Glossy diagonal lacquer sheen across executive tabletop
            lacquer = int(math.exp(-(((x * 0.55 + y * 1.1) - 34.0) ** 2) / 90.0) * 26)
            r = _clamp8(126 + grain + lacquer)
            g = _clamp8(72 + int((grain + lacquer) * 0.72))
            b = _clamp8(40 + int((grain + lacquer) * 0.50))
            px[x, y] = (r, g, b)

    # BL (x=0..31, y=32..63): Rich dark beveled walnut apron & underside wood (92, 50, 26)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            grain = int(math.sin(ly * 0.85 + math.sin(x * 0.16) * 1.3) * 8)
            if ly in (2, 3):
                # Bevel sheen (152, 92, 52)
                r, g, b = 152 + grain // 2, 92 + grain // 2, 52 + grain // 3
            elif ly in (0, 1, 29, 30, 31):
                r, g, b = 56, 28, 14
            else:
                r = 92 + grain
                g = 50 + int(grain * 0.72)
                b = 26 + int(grain * 0.50)
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Sleek brushed gunmetal/chrome corporate pedestal steel (132, 140, 152)
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            if ly >= 25:
                # Dark charcoal foot trim (56, 60, 68)
                rim = 14 if ly == 25 else (-10 if ly >= 30 else 0)
                px[x, y] = (_clamp8(56 + rim), _clamp8(60 + rim), _clamp8(68 + rim))
            else:
                brush = ((x * 11 + y * 3) % 3 - 1) * 4
                if lx in (9, 10, 11, 12):
                    # Vertical brushed highlight (218, 224, 234) + specular line
                    if lx == 10:
                        r, g, b = 244, 248, 255
                    else:
                        r, g, b = 218 + brush, 224 + brush, 234 + brush
                elif lx in (18, 19, 20):
                    r, g, b = 82 + brush, 88 + brush, 98 + brush
                elif lx in (24, 25):
                    r, g, b = 192 + brush, 198 + brush, 210 + brush
                else:
                    cyl = math.sin((lx / 31.0) * math.pi)
                    v = int(112 + cyl * 38) + brush
                    r, g, b = v - 6, v, v + 12
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # TOP: Crisp dark walnut edge bevel + inlaid warm gold/brass perimeter pinstripe border
    d.rectangle([0, 0, 63, 31], outline=(62, 32, 16))
    d.line([(1, 1), (62, 1)], fill=(168, 106, 64))
    d.line([(1, 1), (1, 30)], fill=(162, 100, 60))
    # Inlaid brass pinstripe at 3px inset
    d.rectangle([3, 3, 60, 28], outline=(228, 188, 72))
    d.line([(4, 3), (59, 3)], fill=(252, 226, 128))
    d.rectangle([4, 4, 59, 27], outline=(84, 44, 22))

    # Subtle central recessed corporate cable-management hatch (x=25..38, y=12..19)
    d.rectangle([25, 12, 38, 19], fill=(48, 46, 44), outline=(212, 174, 68))
    d.rectangle([26, 13, 37, 18], fill=(64, 62, 62))
    d.line([(26, 15), (37, 15)], fill=(28, 28, 30))
    d.rectangle([30, 14, 33, 16], fill=(164, 168, 174))

    # BL: Subtle brass inlay accent line along apron
    d.line([(2, 16 + 32), (29, 16 + 32)], fill=(208, 168, 62))
    d.rectangle([0, 32, 31, 63], outline=(54, 28, 14))

    # BR: Crisp pedestal border
    d.rectangle([32, 32, 63, 63], outline=(42, 46, 54))

    return img


def make_mall_kiosk() -> Image.Image:
    """90s Dead-Mall neon pavilion & kiosk atlas (64x64).
    TL (x=0..31, y=0..31): Pastel-teal & cream terrazzo rooftop viewing deck tile.
    TR (x=32..63, y=0..31): Iconic 90s Mall Neon Cornice Fascia (deep teal-plum, hot-magenta & gold neon tubes, chevrons).
    BL (x=0..31, y=32..63): Sculpted pastel-teal fluted terrazzo column stone w/ cream flutes & gold capital collar.
    BR (x=32..63, y=32..63): Warm cream stucco coffered soffit ceiling w/ warm gold molding.
    """
    img = Image.new("RGB", (64, 64), (176, 206, 202))
    px = img.load()

    # TL (x=0..31, y=0..31): Pastel-teal & cream terrazzo rooftop viewing deck tile (176, 206, 202)
    for y in range(32):
        for x in range(32):
            h = (x * 41 + y * 73 + (x ^ y) * 19) % 37
            if h in (0, 14):
                px[x, y] = (242, 236, 220)   # cream terrazzo chip
            elif h == 7:
                px[x, y] = (236, 142, 156)   # 90s coral-pink terrazzo chip
            elif h in (21, 29):
                px[x, y] = (96, 166, 162)    # deeper teal terrazzo chip
            else:
                n = ((x * 5 + y * 11) % 3 - 1) * 3
                px[x, y] = (_clamp8(176 + n), _clamp8(206 + n), _clamp8(202 + n))

    # TR (x=32..63, y=0..31): Deep teal-plum mall cornice fascia (38, 66, 86) w/ neon glow bloom
    for y in range(32):
        for x in range(32, 64):
            r, g, b = 38, 66, 86
            # Hot-magenta neon glow halo around y=6..7
            dm = abs(y - 6.5)
            if dm < 3.5:
                glow = (1.0 - dm / 3.5) * 0.55
                r = int(r * (1.0 - glow) + 244 * glow)
                g = int(g * (1.0 - glow) + 54 * glow)
                b = int(b * (1.0 - glow) + 158 * glow)
            # Bright gold neon glow halo around y=24..25
            dg = abs(y - 24.5)
            if dg < 3.5:
                glow = (1.0 - dg / 3.5) * 0.55
                r = int(r * (1.0 - glow) + 252 * glow)
                g = int(g * (1.0 - glow) + 208 * glow)
                b = int(b * (1.0 - glow) + 62 * glow)
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Sculpted pastel-teal fluted terrazzo column stone (96, 174, 168)
    for y in range(32, 64):
        for x in range(32):
            flute = x % 6
            grain = ((x * 7 + y * 13) % 3 - 1) * 3
            if flute == 0:
                # Deep teal recessed flute shadow
                r, g, b = 54 + grain, 118 + grain, 116 + grain
            elif flute == 1:
                # Cream-lit vertical flute ridge (198, 204, 198)
                r, g, b = 198 + grain, 204 + grain, 198 + grain
            elif flute == 2:
                r, g, b = 136 + grain, 194 + grain, 188 + grain
            else:
                r, g, b = 96 + grain, 174 + grain, 168 + grain
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Warm cream stucco coffered soffit ceiling (224, 216, 200)
    for y in range(32, 64):
        for x in range(32, 64):
            stucco = ((x * 11 + y * 19) % 5 - 2) * 3
            px[x, y] = (_clamp8(224 + stucco), _clamp8(216 + stucco), _clamp8(200 + stucco))

    d = ImageDraw.Draw(img)

    # TL: Clean plaza deck border & subtle geometric tile seams
    d.rectangle([0, 0, 31, 31], outline=(112, 156, 152))
    d.rectangle([2, 2, 29, 29], outline=(238, 232, 214))
    d.line([(15, 3), (15, 28)], fill=(138, 174, 170))
    d.line([(3, 15), (28, 15)], fill=(138, 174, 170))
    d.polygon([(15, 11), (19, 15), (15, 19), (11, 15)], fill=(96, 166, 162), outline=(242, 236, 220))

    # TR: Glowing hot-magenta & gold neon light tubes + art-deco chevron trim!
    d.rectangle([32, 0, 63, 2], fill=(24, 44, 62))
    d.rectangle([32, 29, 63, 31], fill=(24, 44, 62))
    # Hot-magenta neon tube (y=5..8)
    d.rectangle([32, 5, 63, 8], fill=(244, 54, 158))
    d.line([(32, 6), (63, 6)], fill=(255, 186, 228))
    # Bright gold neon tube (y=23..26)
    d.rectangle([32, 23, 63, 26], fill=(252, 208, 62))
    d.line([(32, 24), (63, 24)], fill=(255, 248, 194))
    # Art-deco repeating chevron trim across center fascia (y=12..19)
    for cx in range(32, 64, 8):
        d.line([(cx, 18), (cx + 4, 13), (min(63, cx + 8), 18)], fill=(86, 218, 210), width=1)
        d.line([(cx, 19), (cx + 4, 14), (min(63, cx + 8), 19)], fill=(252, 208, 62), width=1)

    # BL: Ornate gold capital collar band (y=32..37) & cream plinth base trim (y=60..63)
    d.rectangle([0, 32, 31, 36], fill=(234, 188, 62))
    d.line([(0, 33), (31, 33)], fill=(255, 234, 138))
    d.line([(0, 36), (31, 36)], fill=(152, 110, 26))
    d.line([(0, 37), (31, 37)], fill=(48, 92, 92))
    d.rectangle([0, 60, 31, 63], fill=(198, 204, 198))
    d.line([(0, 60), (31, 60)], fill=(234, 188, 62))
    d.line([(0, 63), (31, 63)], fill=(112, 124, 122))

    # BR: 2x2 recessed architectural coffered soffit ceiling grid w/ warm gold molding
    d.rectangle([32, 32, 63, 63], outline=(168, 158, 142))
    for cy0 in (35, 50):
        for cx0 in (35, 50):
            # Recessed coffer well
            d.rectangle([cx0, cy0, cx0 + 10, cy0 + 10], fill=(188, 178, 160), outline=(226, 186, 78))
            d.line([(cx0 + 1, cy0 + 1), (cx0 + 9, cy0 + 1)], fill=(144, 134, 118))
            d.line([(cx0 + 1, cy0 + 1), (cx0 + 1, cy0 + 9)], fill=(144, 134, 118))
            d.line([(cx0 + 1, cy0 + 9), (cx0 + 9, cy0 + 9)], fill=(242, 236, 222))
            d.line([(cx0 + 9, cy0 + 1), (cx0 + 9, cy0 + 9)], fill=(242, 236, 222))
            # Subtle warm recessed ceiling downlight pip
            d.rectangle([cx0 + 4, cy0 + 4, cx0 + 6, cy0 + 6], fill=(255, 244, 204), outline=(218, 178, 76))

    return img


def make_escalator() -> Image.Image:
    """90s Mall architectural escalator 4-quadrant atlas (64x64, 2px bleed-safe margins).
    TL (x=0..31, y=0..31): Ribbed brushed-steel step treads w/ bright 90s safety-yellow edge stripes.
    TR (x=32..63, y=0..31): Smoked teal-tinted glass balustrade w/ diagonal skylight reflections & chrome clamping rails.
    BL (x=0..31, y=32..63): Brushed stainless-steel side skirt/truss w/ seams, dark kick-plate & teal neon accent.
    BR (x=32..63, y=32..63): Chunky matte-black molded rubber moving handrail w/ glossy center specular & ribbed edges.
    """
    img = Image.new("RGB", (64, 64), (156, 164, 174))
    px = img.load()

    # TL (x=0..31, y=0..31): Ribbed brushed-steel step treads + unmistakable safety-yellow borders
    for y in range(32):
        for x in range(32):
            rib = x % 3
            sheen = int(math.sin((y / 31.0) * math.pi) * 8)
            in_y_border = (y <= 4) or (y >= 27)
            in_x_border = (x <= 3) or (x >= 28)
            if in_y_border or in_x_border:
                # 90s safety-yellow edge demarcation stripe (248, 208, 44) w/ subtle molded tread cleats
                if (y in (4, 27) and 4 <= x <= 27) or (x in (3, 28) and 4 <= y <= 27):
                    # Crisp dark paint-edge groove where yellow meets brushed steel
                    px[x, y] = (176, 142, 26)
                elif rib == 0:
                    px[x, y] = (224, 184, 34)
                elif rib == 2:
                    px[x, y] = (255, 224, 76)
                else:
                    px[x, y] = (248, 208, 44)
            else:
                # Brushed-steel step grooves (116,124,136) / (156,164,174) / (196,204,214)
                brush = ((x * 5 + y * 13) % 3 - 1) * 3
                if y in (5, 26):
                    # Subtle recessed edge shadow beside yellow strip
                    base = (104, 112, 124) if rib == 0 else (136, 144, 154)
                elif rib == 0:
                    base = (116, 124, 136)
                elif rib == 1:
                    base = (156, 164, 174)
                else:
                    base = (196, 204, 214)
                px[x, y] = (
                    _clamp8(base[0] + sheen + brush),
                    _clamp8(base[1] + sheen + brush),
                    _clamp8(base[2] + sheen + brush),
                )

    # TR (x=32..63, y=0..31): Smoked teal-tinted glass balustrade + chrome top/bottom clamping rails
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            if y <= 4:
                # Top brushed chrome clamping rail (bleed-safe y=0..1)
                brush = ((lx * 7 + y * 3) % 3 - 1) * 4
                if y == 2:
                    r, g, b = 216 + brush, 224 + brush, 232 + brush
                elif y == 4:
                    r, g, b = 94, 108, 118
                else:
                    r, g, b = 174 + brush, 184 + brush, 194 + brush
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
            elif y >= 27:
                # Bottom brushed chrome clamping rail (bleed-safe y=30..31)
                brush = ((lx * 7 + y * 3) % 3 - 1) * 4
                if y == 27:
                    r, g, b = 94, 108, 118
                elif y == 28:
                    r, g, b = 214 + brush, 222 + brush, 230 + brush
                else:
                    r, g, b = 174 + brush, 184 + brush, 194 + brush
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
            else:
                # Smoked teal glass panel (66, 152, 162) w/ diagonal bright skylight reflections
                grad = int(((26 - y) / 21.0) * 14) - 6
                r, g, b = 66 + grad, 152 + grad, 162 + grad
                diag = lx + y
                if diag in (26, 27):
                    r, g, b = 188, 248, 252
                elif diag in (24, 25, 28, 29):
                    r, g, b = 138, 224, 232
                elif diag == 36:
                    r, g, b = 174, 240, 246
                elif diag in (35, 37):
                    r, g, b = 128, 214, 224
                elif diag == 14:
                    r, g, b = 114, 198, 208
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Brushed stainless-steel side skirt, seams, teal neon accent & dark kick-plate
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            if ly <= 21:
                # Brushed stainless-steel truss & side skirt panel (166, 174, 182)
                brush = ((x * 3 + ly * 19) % 5 - 2) * 3
                sheen = int(math.sin((ly / 21.0) * math.pi) * 10)
                r, g, b = 166 + brush + sheen, 174 + brush + sheen, 182 + brush + sheen
                if ly == 11:
                    r, g, b = 118, 126, 136
                elif ly == 12:
                    r, g, b = 198, 206, 214
                elif x == 15:
                    r, g, b = 122, 130, 140
                elif x == 16:
                    r, g, b = 196, 204, 212
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
            elif ly == 22:
                # Soft teal under-skirt neon upper halo
                px[x, y] = (78, 194, 198)
            elif ly == 23:
                # Bright thin teal neon under-skirt accent line
                px[x, y] = (122, 246, 244)
            elif ly == 24:
                # Lower teal neon spill into kick-plate shadow
                px[x, y] = (54, 152, 160)
            else:
                # Dark recessed mechanical kick-plate (bleed-safe y=62..63)
                scuff = ((x * 11 + ly * 7) % 3 - 1) * 3
                if ly == 25:
                    r, g, b = 32, 36, 42
                elif ly in (27, 28) and (x % 6 in (2, 3, 4)):
                    # Subtle recessed kick-plate maintenance vents
                    r, g, b = 36, 40, 48
                else:
                    r, g, b = 52 + scuff, 58 + scuff, 66 + scuff
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Chunky matte-black molded rubber moving handrail
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            if ly <= 7 or ly >= 24:
                # Subtle ribbed rubber grip edges (bleed-safe y=32..33 & y=62..63)
                rib = 5 if (lx % 3 == 0) else (-4 if (lx % 3 == 2) else 0)
                if ly in (7, 24):
                    # Molded grip shoulder groove
                    r, g, b = 20, 23, 28
                else:
                    r, g, b = 30 + rib, 34 + rib, 40 + rib
            else:
                # Rounded rubber crown w/ crisp glossy specular highlight band along center
                noise = ((lx * 7 + ly * 11) % 3 - 1) * 2
                if ly == 15:
                    r, g, b = 116 + noise, 126 + noise, 142 + noise
                elif ly in (14, 16, 17):
                    r, g, b = 88 + noise, 96 + noise, 110 + noise
                elif ly in (13, 18):
                    r, g, b = 56 + noise, 62 + noise, 72 + noise
                elif ly in (11, 12, 19, 20):
                    r, g, b = 38 + noise, 42 + noise, 50 + noise
                else:
                    r, g, b = 32 + noise, 36 + noise, 42 + noise
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)
    # BL: Recessed panel fastener rivets inset safely from borders
    for bx, by in ((5, 37), (26, 37), (5, 48), (26, 48)):
        d.point((bx, by), fill=(104, 112, 122))
        d.point((bx + 1, by + 1), fill=(202, 210, 218))

    return img


def make_mall_balcony() -> Image.Image:
    """90s Mall 2nd-floor balcony & mezzanine 4-quadrant atlas (64x64, 2px bleed-safe margins).
    TL (x=0..31, y=0..31): Sunlit cream & mint terrazzo mezzanine deck tile w/ 16px brass inlay border.
    TR (x=32..63, y=0..31): Pastel-teal & hot-coral neon mall fascia w/ art-deco chevron trim.
    BL (x=0..31, y=32..63): Fluted sunlit cream-stone terrazzo column w/ pastel-teal collar & brass trim.
    BR (x=32..63, y=32..63): Polished 1990s mall architectural brass railing & trim strip.
    """
    img = Image.new("RGB", (64, 64), (216, 210, 196))
    px = img.load()

    # TL (x=0..31, y=0..31): Bright sunlit cream & mint terrazzo mezzanine deck tile (calm so props POP!)
    for y in range(32):
        for x in range(32):
            h = (x * 43 + y * 71 + (x ^ y) * 17) % 41
            if h == 3:
                # Subtle mint-teal terrazzo stone chip
                px[x, y] = (112, 178, 172)
            elif h == 19:
                # Soft coral terrazzo stone chip
                px[x, y] = (214, 154, 146)
            elif h in (11, 29):
                # Sunlit warm ivory chip
                px[x, y] = (232, 226, 214)
            else:
                n = ((x * 7 + y * 13) % 3 - 1) * 3
                px[x, y] = (_clamp8(216 + n), _clamp8(210 + n), _clamp8(196 + n))

    # TR (x=32..63, y=0..31): Clean cream/deep-teal mall fascia w/ pastel-teal & coral neon glow halos
    for y in range(32):
        for x in range(32, 64):
            if y <= 5 or y >= 26:
                # Clean sunlit cream architectural band (bleed-safe y=0..1 & y=30..31)
                n = ((x * 5 + y * 11) % 3 - 1) * 2
                if y == 5 or y == 26:
                    r, g, b = 158, 154, 146
                else:
                    r, g, b = 216 + n, 210 + n, 196 + n
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))
            else:
                # Deep mall teal recessed neon channel w/ soft neon bloom
                r, g, b = 30, 74, 88
                dt = abs(y - 9.0)
                if dt < 3.0:
                    glow = (1.0 - dt / 3.0) * 0.58
                    r = int(r * (1.0 - glow) + 74 * glow)
                    g = int(g * (1.0 - glow) + 226 * glow)
                    b = int(b * (1.0 - glow) + 220 * glow)
                dc = abs(y - 22.0)
                if dc < 3.0:
                    glow = (1.0 - dc / 3.0) * 0.58
                    r = int(r * (1.0 - glow) + 248 * glow)
                    g = int(g * (1.0 - glow) + 102 * glow)
                    b = int(b * (1.0 - glow) + 148 * glow)
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Fluted sunlit cream-stone terrazzo column & coffered soffit
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            grain = ((x * 9 + ly * 17) % 3 - 1) * 3
            if ly <= 2 or ly >= 28:
                # Clean sunlit stone capital/plinth edges (bleed-safe y=32..33 & y=62..63)
                r, g, b = 204 + grain, 198 + grain, 186 + grain
            elif ly in (3, 4, 5, 6):
                # Pastel-teal accent collar band
                lit = 22 if ly == 4 else (-16 if ly == 6 else 0)
                r, g, b = 86 + lit, 188 + lit, 184 + lit
            elif ly in (7, 26):
                # Subtle brass trim lines
                r, g, b = 228, 186, 74
            elif ly in (8, 27):
                r, g, b = 158, 134, 82
            else:
                # Crisp vertical architectural fluting shadows across cream stone
                flute = x % 4
                if flute == 0:
                    r, g, b = 152 + grain, 146 + grain, 136 + grain
                elif flute == 1:
                    r, g, b = 228 + grain, 222 + grain, 210 + grain
                elif flute == 2:
                    r, g, b = 204 + grain, 198 + grain, 186 + grain
                else:
                    r, g, b = 182 + grain, 176 + grain, 164 + grain
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Polished 1990s mall architectural brass railing & trim strip
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            polish = ((lx * 3 + ly * 13) % 3 - 1) * 3
            if ly == 13:
                # White-gold peak specular glint
                r, g, b = 255, 248, 206
            elif ly in (11, 12, 14, 15):
                # Bright specular highlight stripe (254, 236, 152)
                r, g, b = 254 + polish, 236 + polish, 152 + polish
            elif ly in (22, 23, 24, 25, 26):
                # Warm brass shadow band (164, 122, 34)
                r, g, b = 164 + polish, 122 + polish, 34 + polish
            elif ly in (0, 1, 2, 3, 28, 29, 30, 31):
                # Bleed-safe warm gleaming brass outer strips
                r, g, b = 204 + polish, 162 + polish, 58 + polish
            else:
                # Gleaming gold-brass base (228, 186, 74)
                r, g, b = 228 + polish, 186 + polish, 74 + polish
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # TL: Crisp 16px geometric brass/tile inlay border (inset 2px for bleed safety!)
    d.rectangle([2, 2, 29, 29], outline=(196, 168, 98))
    d.rectangle([3, 3, 28, 28], outline=(234, 226, 204))
    # 16px sub-tile geometric seams + subtle mint-teal center inlay diamond
    d.line([(15, 3), (15, 28)], fill=(184, 178, 166))
    d.line([(3, 15), (28, 15)], fill=(184, 178, 166))
    d.polygon([(15, 12), (18, 15), (15, 18), (12, 15)], fill=(112, 178, 172), outline=(214, 182, 92))

    # TR: Glowing horizontal pastel-teal & hot-coral neon tubes + art-deco geometric chevron/stepped trim
    # Pastel-teal neon tube (y=8..10)
    d.rectangle([32, 8, 63, 10], fill=(74, 226, 220))
    d.line([(32, 9), (63, 9)], fill=(202, 255, 252))
    # Hot-coral neon tube (y=21..23)
    d.rectangle([32, 21, 63, 23], fill=(248, 102, 148))
    d.line([(32, 22), (63, 22)], fill=(255, 208, 226))
    # Art-deco geometric chevron/stepped trim (y=13..18)
    for cx in range(32, 64, 8):
        d.line([(cx, 17), (cx + 4, 13), (min(63, cx + 8), 17)], fill=(232, 226, 210), width=1)
        d.line([(cx, 18), (cx + 4, 14), (min(63, cx + 8), 18)], fill=(228, 186, 74), width=1)

    return img


def make_mall_planter() -> Image.Image:
    """90s Mall terrazzo palm planter 4-quadrant atlas (64x64, 2px bleed-safe margins).
    TL (x=0..31, y=0..31): Smooth sunlit cream-rose terrazzo seating rim top w/ beveled slab seams.
    TR (x=32..63, y=0..31): Cream-rose terrazzo outer side walls w/ pastel-teal ceramic stripe & dark plinth.
    BL (x=0..31, y=32..63): Rich dark organic mulch soil w/ peat & woodchip flecks.
    BR (x=32..63, y=32..63): Bright retro 1990s mall palm green leaves w/ sunlit frond ribs & deep veins.
    """
    img = Image.new("RGB", (64, 64), (224, 206, 198))
    px = img.load()

    # TL (x=0..31, y=0..31): Smooth sunlit cream-rose terrazzo planter seating rim top
    for y in range(32):
        for x in range(32):
            h = (x * 37 + y * 67 + (x ^ y) * 23) % 39
            if h in (2, 25):
                px[x, y] = (224, 146, 154)   # subtle coral-pink chip
            elif h == 13:
                px[x, y] = (116, 184, 178)   # subtle mint stone chip
            elif h in (8, 31):
                px[x, y] = (242, 232, 224)   # cream highlight chip
            else:
                n = ((x * 5 + y * 11) % 3 - 1) * 3
                px[x, y] = (_clamp8(224 + n), _clamp8(206 + n), _clamp8(198 + n))

    # TR (x=32..63, y=0..31): Cream-rose terrazzo outer side walls + pastel-teal trim stripe + dark plinth
    for y in range(32):
        for x in range(32, 64):
            lx = x - 32
            if y <= 4:
                # Upper cream-rose terrazzo lip (bleed-safe y=0..1)
                n = ((lx * 5 + y * 9) % 3 - 1) * 3
                px[x, y] = (_clamp8(224 + n), _clamp8(206 + n), _clamp8(198 + n))
            elif y <= 8:
                # Crisp pastel-teal ceramic mall trim stripe (78, 186, 182)
                if y == 5:
                    r, g, b = 128, 222, 218
                elif y == 8:
                    r, g, b = 52, 134, 132
                elif lx % 8 == 0:
                    r, g, b = 62, 154, 152
                else:
                    r, g, b = 78, 186, 182
                px[x, y] = (r, g, b)
            elif y <= 24:
                # Cream-rose terrazzo planter side wall w/ stone chips
                h = (lx * 41 + y * 73 + (lx ^ y) * 19) % 41
                if h == 5:
                    px[x, y] = (222, 146, 154)
                elif h == 19:
                    px[x, y] = (112, 180, 174)
                elif h == 33:
                    px[x, y] = (238, 224, 216)
                else:
                    n = ((lx * 7 + y * 11) % 3 - 1) * 3
                    shade = -6 if y == 9 else (-4 if y == 24 else 0)
                    px[x, y] = (_clamp8(216 + n + shade), _clamp8(198 + n + shade), _clamp8(190 + n + shade))
            else:
                # Dark plinth shadow band near bottom (bleed-safe y=30..31)
                n = ((lx * 11 + y * 5) % 3 - 1) * 2
                if y == 25:
                    r, g, b = 92 + n, 82 + n, 84 + n
                else:
                    r, g, b = 64 + n, 56 + n, 60 + n
                px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BL (x=0..31, y=32..63): Rich dark organic mulch soil (60, 42, 32) w/ peat & woodchip flecks
    for y in range(32, 64):
        ly = y - 32
        for x in range(32):
            v = ((x + 11) * 374761393 + (ly + 19) * 668265263) & 0xFFFFFFFF
            v = ((v ^ (v >> 13)) * 1274126177) & 0xFFFFFFFF
            h = (v ^ (v >> 16)) & 31
            mottle = int(math.sin(x * 0.45 + ly * 0.35) * 4)
            if h < 6:
                # Dark organic peat clump (42, 28, 20)
                r, g, b = 42 + mottle, 28 + mottle, 20 + mottle
            elif h < 11:
                # Cedar woodchip fleck (92, 68, 50)
                r, g, b = 92 + mottle, 68 + mottle, 50 + mottle
            elif h < 15:
                # Warm bark bit
                r, g, b = 76 + mottle, 54 + mottle, 40 + mottle
            else:
                r, g, b = 60 + mottle, 42 + mottle, 32 + mottle
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # BR (x=32..63, y=32..63): Bright retro 1990s mall palm green leaves w/ sunlit frond ribs & feather veins
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            dist = abs(lx - 15.5)
            if dist < 1.2:
                # Sunlit central palm frond spine / midrib
                r, g, b = 98, 214, 108
            else:
                # Diagonal chevron feather-frond leaflets radiating from central spine
                frond_phase = int(ly + dist * 1.15) % 5
                sun = int((1.0 - dist / 16.0) * 12)
                if frond_phase == 0:
                    # Deep feather-frond vein striation (26, 108, 48)
                    r, g, b = 26 + sun // 2, 108 + sun // 2, 48 + sun // 2
                elif frond_phase == 1:
                    # Sunlit frond rib (84, 204, 100)
                    r, g, b = 84 + sun // 2, 204 + sun // 2, 100 + sun // 2
                elif frond_phase == 2:
                    r, g, b = 56 + sun // 2, 174 + sun // 2, 82 + sun // 2
                else:
                    # Vibrant palm green base (44, 154, 74)
                    r, g, b = 44 + sun // 2, 154 + sun // 2, 74 + sun // 2
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    d = ImageDraw.Draw(img)

    # TL: Clean beveled slab seams (inset 2px for bleed safety)
    d.rectangle([2, 2, 29, 29], outline=(188, 170, 162))
    d.line([(3, 3), (28, 3)], fill=(244, 232, 224))
    d.line([(3, 3), (3, 28)], fill=(244, 232, 224))
    d.line([(15, 3), (15, 28)], fill=(182, 164, 156))
    d.line([(16, 3), (16, 28)], fill=(240, 226, 218))

    # TR: Subtle vertical terrazzo slab joint on side wall
    d.line([(47, 9), (47, 24)], fill=(182, 164, 156))
    d.line([(48, 9), (48, 24)], fill=(236, 220, 212))

    return img


def make_storefront_neon() -> Image.Image:
    """90s Mall storefront neon marquee & ceramic facade 4-quadrant atlas (64x64).
    TL (x=0..31, y=0..31): Iconic 90s electric cyan / hot-pink / gold neon marquee signboard on midnight-violet.
    TR (x=32..63, y=0..31): 3 exact horizontal pure neon tube glow bands (y=0..10 cyan, y=11..21 pink, y=22..31 gold).
    BL (x=0..31, y=32..63): Retro 1990s mall storefront 4x4 glossy ceramic square tiles w/ teal grout & glints.
    BR (x=32..63, y=32..63): Sleek dark slate-plum & brushed-chrome/gold marquee housing & cornice trim.
    """
    img = Image.new("RGB", (64, 64), (30, 22, 56))
    px = img.load()

    # TL (x=0..31, y=0..31): Deep midnight-violet signboard backing (30, 22, 56) w/ soft neon bloom
    for y in range(32):
        for x in range(32):
            r, g, b = 30, 22, 56
            # Subtle ambient marquee neon bloom inside inset frame (x=2..29, y=2..29)
            if 2 <= x <= 29 and 2 <= y <= 29:
                dp = abs(y - 8.0)
                if dp < 3.0 and 5 <= x <= 26:
                    glow = (1.0 - dp / 3.0) * 0.45
                    r = int(r * (1.0 - glow) + 255 * glow)
                    g = int(g * (1.0 - glow) + 62 * glow)
                    b = int(b * (1.0 - glow) + 174 * glow)
                dg = abs(y - 23.0)
                if dg < 3.0 and 5 <= x <= 26:
                    glow = (1.0 - dg / 3.0) * 0.45
                    r = int(r * (1.0 - glow) + 255 * glow)
                    g = int(g * (1.0 - glow) + 214 * glow)
                    b = int(b * (1.0 - glow) + 56 * glow)
            px[x, y] = (_clamp8(r), _clamp8(g), _clamp8(b))

    # TR (x=32..63, y=0..31): EXACT 3 horizontal pure neon tube glow bands
    #   Rows y=0..10:  electric cyan tube (54, 236, 250) w/ (210, 255, 255) hot core at y=4..6
    #   Rows y=11..21: hot-pink tube (252, 64, 178) w/ (255, 208, 238) hot core at y=15..17
    #   Rows y=22..31: warm gold tube (252, 212, 54) w/ (255, 248, 196) hot core at y=26..28
    cyan_rows = {
        0: (30, 198, 226),
        1: (42, 218, 240),
        2: (54, 236, 250),
        3: (118, 246, 254),
        4: (210, 255, 255),
        5: (236, 255, 255),
        6: (210, 255, 255),
        7: (118, 246, 254),
        8: (54, 236, 250),
        9: (42, 218, 240),
        10: (30, 198, 226),
    }
    pink_rows = {
        11: (214, 38, 146),
        12: (234, 52, 162),
        13: (252, 64, 178),
        14: (255, 134, 210),
        15: (255, 208, 238),
        16: (255, 232, 246),
        17: (255, 208, 238),
        18: (255, 134, 210),
        19: (252, 64, 178),
        20: (234, 52, 162),
        21: (214, 38, 146),
    }
    gold_rows = {
        22: (224, 174, 32),
        23: (240, 194, 44),
        24: (252, 212, 54),
        25: (255, 232, 126),
        26: (255, 248, 196),
        27: (255, 252, 224),
        28: (255, 248, 196),
        29: (252, 212, 54),
        30: (240, 194, 44),
        31: (224, 174, 32),
    }
    for y in range(32):
        if y <= 10:
            br, bg, bb = cyan_rows[y]
        elif y <= 21:
            br, bg, bb = pink_rows[y]
        else:
            br, bg, bb = gold_rows[y]
        for x in range(32, 64):
            shimmer = int(math.sin((x - 32) * 0.4) * 3)
            px[x, y] = (_clamp8(br + shimmer), _clamp8(bg + shimmer), _clamp8(bb + shimmer))

    # BL (x=0..31, y=32..63): Retro 1990s mall storefront 4x4 glossy ceramic square tiles
    for y in range(32, 64):
        ly = y - 32
        ty = ly % 8
        row_idx = ly // 8
        for x in range(32):
            tx = x % 8
            col_idx = x // 8
            if tx == 7 or ty == 7:
                # Crisp teal grout lines
                px[x, y] = (88, 146, 154)
            else:
                is_cream = (row_idx + col_idx) % 2 == 0
                if is_cream:
                    r, g, b = 218, 222, 226
                    if (tx == 1 and ty in (1, 2)) or (ty == 1 and tx == 2):
                        r, g, b = 248, 250, 252
                    elif tx == 6 or ty == 6:
                        r, g, b = 192, 198, 204
                else:
                    r, g, b = 178, 214, 218
                    if (tx == 1 and ty in (1, 2)) or (ty == 1 and tx == 2):
                        r, g, b = 224, 248, 250
                    elif tx == 6 or ty == 6:
                        r, g, b = 148, 186, 192
                px[x, y] = (r, g, b)

    # BR (x=32..63, y=32..63): Sleek dark slate-plum & brushed-chrome/gold marquee housing & cornice
    for y in range(32, 64):
        ly = y - 32
        for x in range(32, 64):
            lx = x - 32
            brush = ((lx * 7 + ly * 3) % 3 - 1) * 4
            if ly <= 2:
                # Top brushed-silver cornice molding (bleed-safe y=32..33)
                lit = 26 if ly == 1 else 0
                px[x, y] = (_clamp8(198 + lit + brush), _clamp8(206 + lit + brush), _clamp8(218 + lit + brush))
            elif ly == 3:
                # Gold cornice molding pinstripe
                px[x, y] = (232, 194, 82)
            elif ly == 4:
                px[x, y] = (34, 32, 52)
            elif ly <= 26:
                # Sleek dark slate-plum marquee housing (54, 52, 78) w/ architectural ribs
                rib = 8 if (ly % 5 == 0) else (-6 if (ly % 5 == 4) else 0)
                px[x, y] = (_clamp8(54 + rib + brush // 2), _clamp8(52 + rib + brush // 2), _clamp8(78 + rib + brush // 2))
            elif ly == 27:
                px[x, y] = (34, 32, 52)
            elif ly == 28:
                # Lower gold cornice trim
                px[x, y] = (232, 194, 82)
            else:
                # Bottom brushed-silver cornice lip (bleed-safe y=62..63)
                lit = 24 if ly == 30 else 0
                px[x, y] = (_clamp8(198 + lit + brush), _clamp8(206 + lit + brush), _clamp8(218 + lit + brush))

    d = ImageDraw.Draw(img)

    # TL: Bold glowing electric cyan frame, hot-pink & warm gold marquee stripes + retro 90s geometric bursts
    # Bleed-safe 2px midnight-violet margin at 0..1 & 30..31; cyan frame at 3..28
    d.rectangle([3, 3, 28, 28], outline=(54, 244, 250))
    d.rectangle([4, 4, 27, 27], outline=(42, 120, 152))
    # Hot-pink top neon marquee bar (y=7..9)
    d.rectangle([6, 7, 25, 9], fill=(255, 62, 174))
    d.line([(7, 8), (24, 8)], fill=(255, 196, 232))
    # Warm gold bottom neon marquee bar (y=22..24)
    d.rectangle([6, 22, 25, 24], fill=(255, 214, 56))
    d.line([(7, 23), (24, 23)], fill=(255, 248, 196))
    # Retro 90s geometric bursts & bold marquee emblem across center (y=11..20)
    # Central electric cyan diamond burst
    d.polygon([(15, 11), (20, 15), (15, 19), (10, 15)], fill=(54, 244, 250))
    d.polygon([(15, 13), (18, 15), (15, 17), (12, 15)], fill=(255, 214, 56))
    d.point((15, 15), fill=(255, 255, 255))
    # Left & right retro 90s zigzag neon chevrons
    d.line([(6, 13), (9, 15), (6, 18)], fill=(255, 214, 56), width=1)
    d.line([(25, 13), (22, 15), (25, 18)], fill=(255, 62, 174), width=1)
    # Tiny crisp sparkle pips
    for sx, sy, col in ((8, 12, (54, 244, 250)), (23, 12, (255, 214, 56)), (8, 19, (255, 62, 174)), (23, 19, (54, 244, 250))):
        d.point((sx, sy), fill=col)

    return img


def make_floor_asphalt_lot() -> Image.Image:
    """Calm, seamlessly tileable weathered dark parking-lot asphalt (64x64, mean RGB ~(62, 66, 74)).
    Subtle matte aggregate stone speckles (+/-5..9 variance) with ZERO bright clutter so vehicles & carts POP!
    """
    img = Image.new("RGB", (64, 64), (62, 66, 74))
    px = img.load()
    two_pi = 2.0 * math.pi
    for y in range(64):
        vy = (y / 64.0) * two_pi
        for x in range(64):
            vx = (x / 64.0) * two_pi
            # Smooth periodic weathered tar macro-variation (+/-3)
            macro = int(round(
                math.sin(vx + vy) * 1.4
                + math.cos(2.0 * vx - vy) * 1.1
                + math.sin(vx - 2.0 * vy) * 0.9
            ))
            # Isotropic tile-periodic matte aggregate stone speckles (+/-5..9, zero striping)
            v = ((x + 31) * 374761393 + (y + 53) * 668265263) & 0xFFFFFFFF
            v = ((v ^ (v >> 13)) * 1274126177) & 0xFFFFFFFF
            h = (v ^ (v >> 16)) & 255
            if h < 28:
                agg = -7
            elif h < 76:
                agg = -4
            elif h > 228:
                agg = 8
            elif h > 180:
                agg = 4
            else:
                agg = (h % 5) - 2
            tint = 1 if (h & 7) == 0 else (-1 if (h & 7) == 5 else 0)
            r = _clamp8(62 + macro + agg + tint)
            g = _clamp8(66 + macro + agg)
            b = _clamp8(74 + macro + agg - tint)
            px[x, y] = (r, g, b)
    return img


def make_floor_arcade_neon() -> Image.Image:
    """Calm, seamlessly tileable dark-indigo 1990s arcade blacklight carpet (64x64, mean RGB ~(36, 32, 62)).
    Very subtle dark carpet weave + sparse tiny low-contrast retro geometric confetti flecks so cabinets POP!
    """
    img = Image.new("RGB", (64, 64), (35, 31, 61))
    px = img.load()
    two_pi = 2.0 * math.pi
    for y in range(64):
        vy = (y / 64.0) * two_pi
        for x in range(64):
            vx = (x / 64.0) * two_pi
            # Seamless subtle woven dark-indigo carpet texture (+/-2..3)
            weave = 2 if ((x + y) & 1) == 0 else -2
            mottle = int(round(math.sin(vx * 2.0 + vy) * 1.3 + math.cos(vx - vy * 2.0) * 1.1))
            r = _clamp8(35 + weave + mottle)
            g = _clamp8(31 + weave + mottle)
            b = _clamp8(61 + weave + mottle)
            px[x, y] = (r, g, b)

    # Sparse tiny low-contrast retro geometric flecks (muted cyan, muted magenta, muted gold)
    # Modulo-wrapped coordinates guarantee seamless tiling across 64x64 boundaries
    muted_cyan = (68, 148, 174)
    muted_magenta = (152, 66, 136)
    muted_gold = (168, 138, 64)

    def _put(cx: int, cy: int, col: tuple[int, int, int]) -> None:
        px[cx % 64, cy % 64] = col

    # Tiny 3px retro triangles (3 sparse motifs)
    for ox, oy, col in (
        (10, 12, muted_cyan),
        (44, 24, muted_magenta),
        (26, 48, muted_gold),
    ):
        _put(ox, oy, col)
        _put(ox + 1, oy, col)
        _put(ox, oy + 1, col)

    # Tiny 2px confetti dashes (6 sparse motifs)
    for ox, oy, dx, dy, col in (
        (28, 8, 1, 1, muted_gold),
        (56, 10, 1, 0, muted_cyan),
        (16, 32, 0, 1, muted_magenta),
        (52, 44, 1, 1, muted_cyan),
        (8, 54, 1, 0, muted_magenta),
        (38, 58, 0, 1, muted_gold),
    ):
        _put(ox, oy, col)
        _put(ox + dx, oy + dy, col)

    # Tiny 1px retro micro-specks (9 sparse dots)
    for ox, oy, col in (
        (4, 22, muted_gold),
        (20, 18, muted_magenta),
        (36, 14, muted_cyan),
        (60, 30, muted_gold),
        (32, 34, muted_cyan),
        (12, 42, muted_cyan),
        (46, 36, muted_gold),
        (22, 60, muted_magenta),
        (58, 56, muted_magenta),
    ):
        _put(ox, oy, col)

    return img


def make_floor_hardwood_studio() -> Image.Image:
    """Warm honey-oak 1990s apartment wooden floorboards (64x64, seamlessly tileable, mean RGB ~(156, 114, 72)).
    4 horizontal staggered floorboards across 64px w/ soft plank seams & calm gentle woodgrain so micro-props POP!
    """
    img = Image.new("RGB", (64, 64), (156, 114, 72))
    px = img.load()
    two_pi = 2.0 * math.pi

    # Two staggered vertical plank end-joints per 64px row (32px apart) so x=0 & x=63 share the same plank cleanly
    joint_pairs = ((8, 40), (24, 56), (16, 48), (4, 36))
    plank_tone = (-3, 3, -2, 4)
    plank_phase = (0.0, 1.7, 3.1, 4.9)

    for y in range(64):
        row = y // 16
        ly = y % 16
        jx1, jx2 = joint_pairs[row]
        tone = plank_tone[row]
        phase = plank_phase[row]
        for x in range(64):
            vx = (x / 64.0) * two_pi
            # Seamlessly tileable horizontal woodgrain streaks
            grain = int(round(
                math.sin(ly * 0.72 + math.sin(vx + phase) * 1.45 + phase) * 5.0
                + math.sin(ly * 1.55 + vx * 2.0 + phase) * 2.0
            ))
            # Soft plank-to-plank shade shift between the two staggered boards (identical at x=0 and x=63!)
            sub_shift = 3 if (jx1 < x < jx2) else -2
            if ly == 0:
                # Soft horizontal floorboard seam (118, 84, 52)
                px[x, y] = (118, 84, 52)
            elif x == jx1 or x == jx2:
                # Soft staggered vertical plank butt-joint
                px[x, y] = (122, 88, 56)
            else:
                bevel = 4 if (ly == 1 or x == jx1 + 1 or x == jx2 + 1) else (-3 if ly == 15 else 0)
                delta = tone + sub_shift + grain + bevel
                r = _clamp8(158 + delta)
                g = _clamp8(116 + int(round(delta * 0.78)))
                b = _clamp8(73 + int(round(delta * 0.54)))
                px[x, y] = (r, g, b)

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
        # 18 crisp Neo-PS1 props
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
        # 5 climbable furniture, ramp & patrol hazard atlas textures
        "prop_furniture_wood.png": make_furniture_wood(),
        "prop_counter_top.png": make_counter_top(),
        "prop_vhs_rack.png": make_vhs_rack(),
        "prop_ramp_cardboard.png": make_ramp_cardboard(),
        "prop_patrol_bot.png": make_patrol_bot(),
        # 8 new environment prop & accent rug textures
        "prop_bookshelf.png": make_bookshelf(),
        "prop_file_cabinet.png": make_file_cabinet(),
        "prop_plant_ficus.png": make_plant_ficus(),
        "prop_floor_lamp.png": make_floor_lamp(),
        "prop_trash_bin.png": make_trash_bin(),
        "prop_sofa_teal.png": make_sofa_teal(),
        "prop_magazine.png": make_magazine(),
        "rug_90s_accent.png": make_rug_90s_accent(),
        # 6 Phase 2 researched sculpted prop & landmark textures
        "prop_desk_phone.png": make_desk_phone(),
        "prop_cash_register.png": make_cash_register(),
        "prop_shopping_cart.png": make_shopping_cart(),
        "prop_copy_machine.png": make_copy_machine(),
        "prop_mall_bench.png": make_mall_bench(),
        "prop_mall_fountain.png": make_mall_fountain(),
        # 7 Sprint 4 climbable ramp & landmark prop atlas textures
        "prop_skateboard_90s.png": make_skateboard_90s(),
        "prop_book_steps.png": make_book_steps(),
        "prop_binder_office.png": make_binder_office(),
        "prop_ruler_wood.png": make_ruler_wood(),
        "prop_ironing_board.png": make_ironing_board(),
        "prop_pallet_wood.png": make_pallet_wood(),
        "prop_display_pyramid.png": make_display_pyramid(),
        # 13 Sprint 5 sculpted prop & furniture atlas textures
        "prop_paperclip.png": make_paperclip(),
        "prop_tamagotchi.png": make_tamagotchi(),
        "prop_cassette.png": make_cassette(),
        "prop_game_cart.png": make_game_cart(),
        "prop_donut_box.png": make_donut_box(),
        "prop_desk_lamp.png": make_desk_lamp(),
        "prop_lava_lamp.png": make_lava_lamp(),
        "prop_pc_tower.png": make_pc_tower(),
        "prop_printer.png": make_printer(),
        "prop_shopping_basket.png": make_shopping_basket(),
        "prop_loft_bed.png": make_loft_bed(),
        "prop_conference_table.png": make_conference_table(),
        "prop_mall_kiosk.png": make_mall_kiosk(),
        # 7 Sprint 6 architectural mall atlases & seamlessly tileable floor textures
        "prop_escalator.png": make_escalator(),
        "prop_mall_balcony.png": make_mall_balcony(),
        "prop_mall_planter.png": make_mall_planter(),
        "prop_storefront_neon.png": make_storefront_neon(),
        "floor_asphalt_lot.png": make_floor_asphalt_lot(),
        "floor_arcade_neon.png": make_floor_arcade_neon(),
        "floor_hardwood_studio.png": make_floor_hardwood_studio(),
    }
    for name, img in textures.items():
        save_both(name, img)
        print(f"[TEX] {name:28s} {img.size}")


if __name__ == "__main__":
    main()

