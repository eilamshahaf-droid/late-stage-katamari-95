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
    }
    for name, img in textures.items():
        save_both(name, img)
        print(f"[TEX] {name:28s} {img.size}")


if __name__ == "__main__":
    main()
