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
    }
    for name, img in textures.items():
        save_both(name, img)
        print(f"[TEX] {name:28s} {img.size}")


if __name__ == "__main__":
    main()


