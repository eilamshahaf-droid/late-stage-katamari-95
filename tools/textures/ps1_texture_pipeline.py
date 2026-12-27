#!/usr/bin/env python3
"""
Neo-PS1 Texture Pipeline for Godot 4 + AI Image Generation.

Turns high-res AI-generated images into crisp, authentic Neo-PS1 game textures:
  1. Optional seamless edge-wrap blending (for floors/walls/fabrics)
  2. Flat-lighting normalization (reduces harsh AI-baked shadows)
  3. Crisp downscaling to PS1 texel resolutions (64x64, 128x128, 256x256)
  4. Optional 15-bit RGB555 hardware color depth + 4x4 Bayer ordered dithering
  5. Optional adaptive indexed palette quantization (e.g. 24 or 32 colors)

Usage:
  python3 tools/textures/ps1_texture_pipeline.py raw_textures/ godot/assets/textures/ --size 128 --colors 32 --dither bayer
  python3 tools/textures/ps1_texture_pipeline.py input.png output.png --size 128 --seamless --rgb555
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageEnhance, ImageOps

# Classic 4x4 Bayer ordered dithering matrix normalized to [-0.5, 0.5)
BAYER_4X4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


def make_seamless(img: Image.Image, blend_ratio: float = 0.16) -> Image.Image:
    """Create a tileable texture by half-shifting and cross-fading seam bands."""
    w, h = img.size
    rgb = img.convert("RGB")
    shifted = Image.new("RGB", (w, h))
    ox, oy = w // 2, h // 2
    shifted.paste(rgb, (ox, oy))
    shifted.paste(rgb, (ox - w, oy))
    shifted.paste(rgb, (ox, oy - h))
    shifted.paste(rgb, (ox - w, oy - h))

    # Build a radial/edge diamond mask so center comes from shifted and edges from original
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    bw = max(2, int(w * blend_ratio))
    bh = max(2, int(h * blend_ratio))
    for y in range(h):
        dy = min(y, h - 1 - y)
        wy = min(1.0, dy / bh)
        for x in range(w):
            dx = min(x, w - 1 - x)
            wx = min(1.0, dx / bw)
            # Smoothstep feathering
            w_val = min(wx, wy)
            w_val = w_val * w_val * (3.0 - 2.0 * w_val)
            px[x, y] = int(round(w_val * 255))

    return Image.composite(rgb, shifted, mask)


def flatten_ai_lighting(img: Image.Image, saturation: float = 1.12, contrast: float = 1.06) -> Image.Image:
    """Slightly boost retro chroma and compress extreme shadow/highlight mud."""
    out = ImageOps.autocontrast(img.convert("RGB"), cutoff=1)
    out = ImageEnhance.Color(out).enhance(saturation)
    out = ImageEnhance.Contrast(out).enhance(contrast)
    return out


def apply_bayer_rgb555(img: Image.Image, strength: float = 1.0) -> Image.Image:
    """Quantize to PlayStation 1 15-bit color (5 bits per channel: 32 levels) with 4x4 Bayer dithering."""
    rgb = img.convert("RGB")
    w, h = rgb.size
    src = rgb.load()
    out = Image.new("RGB", (w, h))
    dst = out.load()

    step = 255.0 / 31.0  # 5-bit channel step (~8.225)
    for y in range(h):
        row = BAYER_4X4[y & 3]
        for x in range(w):
            bayer_offset = ((row[x & 3] / 16.0) - 0.5) * step * strength
            r, g, b = src[x, y]
            qr = max(0, min(31, int(round((r + bayer_offset) / step))))
            qg = max(0, min(31, int(round((g + bayer_offset) / step))))
            qb = max(0, min(31, int(round((b + bayer_offset) / step))))
            dst[x, y] = (
                int(round(qr * step)),
                int(round(qg * step)),
                int(round(qb * step)),
            )
    return out


def quantize_palette(img: Image.Image, colors: int, dither_mode: str) -> Image.Image:
    """Quantize image into a crisp indexed PS1 CLUT palette (16-64 colors)."""
    rgb = img.convert("RGB")
    if dither_mode == "floyd":
        quantized = rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
    else:
        quantized = rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    return quantized.convert("RGB")


def process_texture(
    src_path: Path,
    dst_path: Path,
    size: int = 128,
    colors: int = 32,
    dither: str = "bayer",
    rgb555: bool = True,
    seamless: bool = False,
    flatten: bool = True,
    sharpen: bool = True,
) -> None:
    img = Image.open(src_path).convert("RGB")

    # Center-crop to square if aspect ratio differs
    w, h = img.size
    if w != h:
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        img = img.crop((left, top, left + side, top + side))

    if seamless:
        img = make_seamless(img)

    if flatten:
        img = flatten_ai_lighting(img)

    # Downscale with LANCZOS for clean edge preservation, then sharpen slightly for chunky texels
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    if sharpen:
        img = ImageEnhance.Sharpness(img).enhance(1.35)

    # Apply PS1 15-bit hardware Bayer dithering
    if rgb555:
        img = apply_bayer_rgb555(img, strength=0.85 if dither == "bayer" else 0.0)

    # Optional CLUT palette reduction (like 4-bit 16-color or 8-bit 32/64-color PS1 TIM textures)
    if colors > 0:
        img = quantize_palette(img, colors=colors, dither_mode="floyd" if dither == "floyd" else "none")

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst_path, format="PNG", optimize=True)


def iter_images(path: Path) -> Iterable[Path]:
    exts = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
    if path.is_file():
        yield path
    else:
        for p in sorted(path.iterdir()):
            if p.is_file() and p.suffix.lower() in exts:
                yield p


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert AI-generated images into Neo-PS1 game textures.")
    parser.add_argument("input", type=Path, help="Input image file or folder of raw textures")
    parser.add_argument("output", type=Path, help="Output image file or folder")
    parser.add_argument("--size", type=int, default=128, help="Target square resolution (default: 128)")
    parser.add_argument("--colors", type=int, default=32, help="Max CLUT palette colors, 0 to skip (default: 32)")
    parser.add_argument("--dither", choices=["bayer", "floyd", "none"], default="bayer", help="Dithering style")
    parser.add_argument("--no-rgb555", action="store_true", help="Disable PS1 15-bit RGB555 channel snapping")
    parser.add_argument("--seamless", action="store_true", help="Apply seamless tileable edge cross-fade")
    parser.add_argument("--no-flatten", action="store_true", help="Skip AI lighting/chroma normalization")
    args = parser.parse_args()

    if args.input.is_file():
        out_file = args.output if args.output.suffix.lower() == ".png" else args.output / (args.input.stem + ".png")
        process_texture(
            args.input,
            out_file,
            size=args.size,
            colors=args.colors,
            dither=args.dither,
            rgb555=not args.no_rgb555,
            seamless=args.seamless,
            flatten=not args.no_flatten,
        )
        print(f"[PS1] {args.input.name} -> {out_file} ({args.size}x{args.size}, {args.colors} colors)")
        return

    args.output.mkdir(parents=True, exist_ok=True)
    for img_path in iter_images(args.input):
        out_file = args.output / f"{img_path.stem}.png"
        process_texture(
            img_path,
            out_file,
            size=args.size,
            colors=args.colors,
            dither=args.dither,
            rgb555=not args.no_rgb555,
            seamless=args.seamless,
            flatten=not args.no_flatten,
        )
        print(f"[PS1] {img_path.name} -> {out_file} ({args.size}x{args.size}, {args.colors} colors)")


if __name__ == "__main__":
    main()
