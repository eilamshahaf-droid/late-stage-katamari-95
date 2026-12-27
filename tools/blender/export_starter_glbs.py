#!/usr/bin/env python3
"""
Pure-Python glTF 2.0 (.glb) Low-Poly Neo-PS1 Prop Generator.

Generates 14 UV-mapped, flat-shaded, origin-centered low-poly .glb meshes for
the "Chaotic 90s Bedroom / Late-Stage Capitalism" Katamari starter kit so the
Godot 4 project runs immediately with real 3D silhouettes (no placeholder cubes).

Every exported .glb can also be imported straight into Blender for hand-editing,
or regenerated natively inside Blender using `generate_90s_props_blender.py`.

Usage:
  python3 tools/blender/export_starter_glbs.py
"""

from __future__ import annotations

import json
import math
import struct
from pathlib import Path
from typing import List, Tuple

OUT_DIR = Path(__file__).resolve().parents[2] / "godot" / "assets" / "models"

Vec3 = Tuple[float, float, float]
Vec2 = Tuple[float, float]


class LowPolyMeshBuilder:
    """Flat-shaded (faceted) low-poly mesh builder with per-face UVs and crisp normals."""

    def __init__(self) -> None:
        self.positions: List[Vec3] = []
        self.normals: List[Vec3] = []
        self.uvs: List[Vec2] = []
        self.indices: List[int] = []

    @staticmethod
    def _sub(a: Vec3, b: Vec3) -> Vec3:
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

    @staticmethod
    def _cross(a: Vec3, b: Vec3) -> Vec3:
        return (
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0],
        )

    @staticmethod
    def _norm(v: Vec3) -> Vec3:
        l = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
        if l < 1e-8:
            return (0.0, 1.0, 0.0)
        return (v[0] / l, v[1] / l, v[2] / l)

    def add_tri(self, p0: Vec3, p1: Vec3, p2: Vec3, uv0: Vec2, uv1: Vec2, uv2: Vec2) -> None:
        e1 = self._sub(p1, p0)
        e2 = self._sub(p2, p0)
        n = self._norm(self._cross(e1, e2))
        base = len(self.positions)
        self.positions.extend([p0, p1, p2])
        self.normals.extend([n, n, n])
        self.uvs.extend([uv0, uv1, uv2])
        self.indices.extend([base, base + 1, base + 2])

    def add_quad(
        self,
        p0: Vec3,
        p1: Vec3,
        p2: Vec3,
        p3: Vec3,
        uv0: Vec2 = (0.0, 1.0),
        uv1: Vec2 = (1.0, 1.0),
        uv2: Vec2 = (1.0, 0.0),
        uv3: Vec2 = (0.0, 0.0),
    ) -> None:
        """Counter-clockwise quad p0->p1->p2->p3."""
        self.add_tri(p0, p1, p2, uv0, uv1, uv2)
        self.add_tri(p0, p2, p3, uv0, uv2, uv3)

    def add_box(
        self,
        cx: float,
        cy: float,
        cz: float,
        sx: float,
        sy: float,
        sz: float,
        uv_top: Tuple[Vec2, Vec2, Vec2, Vec2] | None = None,
        uv_front: Tuple[Vec2, Vec2, Vec2, Vec2] | None = None,
        uv_side: Tuple[Vec2, Vec2, Vec2, Vec2] | None = None,
    ) -> None:
        hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
        x0, x1 = cx - hx, cx + hx
        y0, y1 = cy - hy, cy + hy
        z0, z1 = cz - hz, cz + hz

        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        t_uv = uv_top or full
        f_uv = uv_front or full
        s_uv = uv_side or full

        # Front (+Z)
        self.add_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), *f_uv)
        # Back (-Z)
        self.add_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), *s_uv)
        # Left (-X)
        self.add_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), *s_uv)
        # Right (+X)
        self.add_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), *s_uv)
        # Top (+Y)
        self.add_quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), *t_uv)
        # Bottom (-Y)
        self.add_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), *s_uv)

    def add_cylinder(
        self,
        cx: float,
        cy: float,
        cz: float,
        r_bottom: float,
        r_top: float,
        height: float,
        segments: int = 10,
        cap_uv_scale: float = 0.45,
        wrap_uv_y: Tuple[float, float] = (1.0, 0.0),
    ) -> None:
        y0 = cy - height * 0.5
        y1 = cy + height * 0.5
        for i in range(segments):
            a0 = (i / segments) * math.tau
            a1 = ((i + 1) / segments) * math.tau
            u0 = i / segments
            u1 = (i + 1) / segments

            bx0, bz0 = cx + math.cos(a0) * r_bottom, cz + math.sin(a0) * r_bottom
            bx1, bz1 = cx + math.cos(a1) * r_bottom, cz + math.sin(a1) * r_bottom
            tx0, tz0 = cx + math.cos(a0) * r_top, cz + math.sin(a0) * r_top
            tx1, tz1 = cx + math.cos(a1) * r_top, cz + math.sin(a1) * r_top

            # Side quad (outward winding)
            self.add_quad(
                (bx1, y0, bz1),
                (bx0, y0, bz0),
                (tx0, y1, tz0),
                (tx1, y1, tz1),
                (u1, wrap_uv_y[0]),
                (u0, wrap_uv_y[0]),
                (u0, wrap_uv_y[1]),
                (u1, wrap_uv_y[1]),
            )

            # Top cap (+Y)
            self.add_tri(
                (cx, y1, cz),
                (tx1, y1, tz1),
                (tx0, y1, tz0),
                (0.5, 0.5),
                (0.5 + math.cos(a1) * cap_uv_scale, 0.5 + math.sin(a1) * cap_uv_scale),
                (0.5 + math.cos(a0) * cap_uv_scale, 0.5 + math.sin(a0) * cap_uv_scale),
            )
            # Bottom cap (-Y)
            self.add_tri(
                (cx, y0, cz),
                (bx0, y0, bz0),
                (bx1, y0, bz1),
                (0.5, 0.5),
                (0.5 + math.cos(a0) * cap_uv_scale, 0.5 + math.sin(a0) * cap_uv_scale),
                (0.5 + math.cos(a1) * cap_uv_scale, 0.5 + math.sin(a1) * cap_uv_scale),
            )

    def add_tapered_frustum(
        self,
        cx: float,
        cy: float,
        cz: float,
        front_w: float,
        front_h: float,
        back_w: float,
        back_h: float,
        depth: float,
        uv_front: Tuple[Vec2, Vec2, Vec2, Vec2] | None = None,
        uv_side: Tuple[Vec2, Vec2, Vec2, Vec2] | None = None,
    ) -> None:
        """Boxy CRT rear tube / tapered monitor shape along Z."""
        zf = cz + depth * 0.5
        zb = cz - depth * 0.5
        fx0, fx1 = cx - front_w * 0.5, cx + front_w * 0.5
        fy0, fy1 = cy - front_h * 0.5, cy + front_h * 0.5
        bx0, bx1 = cx - back_w * 0.5, cx + back_w * 0.5
        by0, by1 = cy - back_h * 0.5, cy + back_h * 0.5

        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        f_uv = uv_front or full
        s_uv = uv_side or ((0.02, 0.12), (0.12, 0.12), (0.12, 0.02), (0.02, 0.02))

        self.add_quad((fx0, fy0, zf), (fx1, fy0, zf), (fx1, fy1, zf), (fx0, fy1, zf), *f_uv)
        self.add_quad((bx1, by0, zb), (bx0, by0, zb), (bx0, by1, zb), (bx1, by1, zb), *s_uv)
        self.add_quad((bx0, by0, zb), (fx0, fy0, zf), (fx0, fy1, zf), (bx0, by1, zb), *s_uv)
        self.add_quad((fx1, fy0, zf), (bx1, by0, zb), (bx1, by1, zb), (fx1, fy1, zf), *s_uv)
        self.add_quad((fx0, fy1, zf), (fx1, fy1, zf), (bx1, by1, zb), (bx0, by1, zb), *s_uv)
        self.add_quad((bx0, by0, zb), (bx1, by0, zb), (fx1, fy0, zf), (fx0, fy0, zf), *s_uv)

    def export_glb(self, path: Path, name: str) -> None:
        pos_bytes = b"".join(struct.pack("<fff", *p) for p in self.positions)
        norm_bytes = b"".join(struct.pack("<fff", *n) for n in self.normals)
        uv_bytes = b"".join(struct.pack("<ff", *u) for u in self.uvs)
        idx_bytes = b"".join(struct.pack("<H", i) for i in self.indices)

        def pad4(b: bytes) -> bytes:
            rem = len(b) % 4
            return b if rem == 0 else b + b"\x00" * (4 - rem)

        pos_offset = 0
        norm_offset = len(pos_bytes)
        uv_offset = norm_offset + len(norm_bytes)
        idx_offset = uv_offset + len(uv_bytes)
        bin_blob = pad4(pos_bytes + norm_bytes + uv_bytes + idx_bytes)

        xs = [p[0] for p in self.positions]
        ys = [p[1] for p in self.positions]
        zs = [p[2] for p in self.positions]

        gltf = {
            "asset": {"version": "2.0", "generator": "late_stage_katamari_glb_builder"},
            "scene": 0,
            "scenes": [{"nodes": [0]}],
            "nodes": [{"name": name, "mesh": 0}],
            "meshes": [
                {
                    "name": name,
                    "primitives": [
                        {
                            "attributes": {
                                "POSITION": 0,
                                "NORMAL": 1,
                                "TEXCOORD_0": 2,
                            },
                            "indices": 3,
                            "mode": 4,
                        }
                    ],
                }
            ],
            "buffers": [{"byteLength": len(bin_blob)}],
            "bufferViews": [
                {"buffer": 0, "byteOffset": pos_offset, "byteLength": len(pos_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": norm_offset, "byteLength": len(norm_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": uv_offset, "byteLength": len(uv_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": idx_offset, "byteLength": len(idx_bytes), "target": 34963},
            ],
            "accessors": [
                {
                    "bufferView": 0,
                    "componentType": 5126,
                    "count": len(self.positions),
                    "type": "VEC3",
                    "min": [min(xs), min(ys), min(zs)],
                    "max": [max(xs), max(ys), max(zs)],
                },
                {
                    "bufferView": 1,
                    "componentType": 5126,
                    "count": len(self.normals),
                    "type": "VEC3",
                },
                {
                    "bufferView": 2,
                    "componentType": 5126,
                    "count": len(self.uvs),
                    "type": "VEC2",
                },
                {
                    "bufferView": 3,
                    "componentType": 5123,
                    "count": len(self.indices),
                    "type": "SCALAR",
                },
            ],
        }

        json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
        json_pad = (4 - (len(json_bytes) % 4)) % 4
        json_chunk = json_bytes + b" " * json_pad

        total_length = 12 + 8 + len(json_chunk) + 8 + len(bin_blob)
        header = struct.pack("<4sII", b"glTF", 2, total_length)
        chunk0 = struct.pack("<I4s", len(json_chunk), b"JSON") + json_chunk
        chunk1 = struct.pack("<I4s", len(bin_blob), b"BIN\x00") + bin_blob

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(header + chunk0 + chunk1)


def build_exposure_buck() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Gently arched $0 Exposure Buck bill
    m.add_box(-0.055, 0.006, 0.0, 0.11, 0.014, 0.12)
    m.add_box(0.055, -0.004, 0.0, 0.11, 0.014, 0.12)
    return m


def build_trial_cd() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.11, 0.11, 0.014, segments=12, cap_uv_scale=0.48)
    return m


def build_rent_bill() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    edge_uv = ((0.02, 0.06), (0.08, 0.06), (0.08, 0.02), (0.02, 0.02))
    m.add_box(0.0, 0.0, 0.0, 0.28, 0.035, 0.32, uv_side=edge_uv, uv_front=edge_uv)
    return m


def build_soda_can() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Main body
    m.add_cylinder(0.0, -0.01, 0.0, 0.085, 0.085, 0.22, segments=10, cap_uv_scale=0.12)
    # Tapered aluminum shoulder & lip
    m.add_cylinder(0.0, 0.115, 0.0, 0.085, 0.068, 0.03, segments=10, cap_uv_scale=0.08, wrap_uv_y=(0.08, 0.02))
    return m


def build_vhs_tape() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = ((0.02, 0.98), (0.14, 0.98), (0.14, 0.02), (0.02, 0.02))
    m.add_box(0.0, 0.0, 0.0, 0.26, 0.065, 0.38, uv_side=side_uv, uv_front=side_uv)
    return m


def build_ramen_cup() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.075, 0.105, 0.22, segments=10, cap_uv_scale=0.18)
    m.add_cylinder(0.0, 0.115, 0.0, 0.112, 0.112, 0.016, segments=10, cap_uv_scale=0.15, wrap_uv_y=(0.08, 0.02))
    return m


def build_sneaker() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Sole
    m.add_box(0.0, -0.085, 0.0, 0.20, 0.06, 0.42)
    # Toe + mid upper
    m.add_box(0.0, -0.02, 0.03, 0.19, 0.09, 0.34)
    # Chunky 90s tongue & ankle collar
    m.add_box(0.0, 0.055, -0.08, 0.18, 0.11, 0.19)
    return m


def build_pizza_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    cardboard_uv = ((0.02, 0.12), (0.12, 0.12), (0.12, 0.02), (0.02, 0.02))
    # Lower box tray
    m.add_box(0.0, -0.015, 0.0, 0.56, 0.07, 0.56, uv_top=cardboard_uv, uv_front=cardboard_uv, uv_side=cardboard_uv)
    # Hero printed lid
    m.add_box(0.0, 0.03, 0.0, 0.58, 0.024, 0.58, uv_front=cardboard_uv, uv_side=cardboard_uv)
    return m


def build_textbook() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    pages_uv = ((0.85, 0.98), (0.98, 0.98), (0.98, 0.85), (0.85, 0.85))
    # Thick textbook block
    m.add_box(0.0, 0.0, 0.0, 0.36, 0.12, 0.46, uv_side=pages_uv, uv_front=pages_uv)
    # Slightly protruding hard covers
    m.add_box(0.0, 0.068, 0.0, 0.38, 0.018, 0.48, uv_side=pages_uv, uv_front=pages_uv)
    m.add_box(0.0, -0.068, 0.0, 0.38, 0.018, 0.48, uv_side=pages_uv, uv_front=pages_uv)
    return m


def build_playdebt_console() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = ((0.05, 0.2), (0.2, 0.2), (0.2, 0.05), (0.05, 0.05))
    # Main console chassis
    m.add_box(0.0, -0.01, 0.0, 0.50, 0.10, 0.38, uv_side=side_uv, uv_front=side_uv)
    # Raised circular CD-ROM lid
    m.add_cylinder(0.0, 0.055, 0.0, 0.145, 0.135, 0.026, segments=10, cap_uv_scale=0.32)
    return m


def build_boombox() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Main rectangular body
    m.add_box(0.0, -0.03, 0.0, 0.72, 0.32, 0.24)
    # Left & right protruding speaker rings
    m.add_cylinder(-0.22, -0.04, 0.13, 0.10, 0.10, 0.03, segments=8)
    m.add_cylinder(0.22, -0.04, 0.13, 0.10, 0.10, 0.03, segments=8)
    # Carry handle posts + top bar
    m.add_box(-0.25, 0.17, 0.0, 0.05, 0.09, 0.05)
    m.add_box(0.25, 0.17, 0.0, 0.05, 0.09, 0.05)
    m.add_box(0.0, 0.21, 0.0, 0.56, 0.045, 0.05)
    return m


def build_crt_tv() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    plastic_uv = ((0.02, 0.08), (0.08, 0.08), (0.08, 0.02), (0.02, 0.02))
    # Front chunky CRT screen bezel + glowing color-bar face (+Z)
    m.add_box(0.0, 0.0, 0.16, 0.88, 0.76, 0.34, uv_top=plastic_uv, uv_side=plastic_uv)
    # Tapered rear CRT vacuum tube housing
    m.add_tapered_frustum(0.0, 0.0, -0.22, 0.78, 0.66, 0.42, 0.38, 0.44, uv_front=plastic_uv, uv_side=plastic_uv)
    # Rabbit-ear antenna base + chunky low-poly V rods
    m.add_box(0.0, 0.41, 0.12, 0.18, 0.06, 0.12, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    m.add_box(-0.16, 0.56, 0.12, 0.03, 0.30, 0.03, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    m.add_box(0.16, 0.56, 0.12, 0.03, 0.30, 0.03, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    return m


def build_nightstand() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Main cabinet body
    m.add_box(0.0, 0.05, 0.0, 0.88, 0.68, 0.70)
    # Overhanging tabletop
    m.add_box(0.0, 0.42, 0.0, 0.96, 0.07, 0.78)
    # Drawer face plates
    m.add_box(0.0, 0.21, 0.365, 0.76, 0.24, 0.03)
    m.add_box(0.0, -0.09, 0.365, 0.76, 0.24, 0.03)
    # 4 short legs
    for lx in (-0.36, 0.36):
        for lz in (-0.28, 0.28):
            m.add_box(lx, -0.37, lz, 0.09, 0.18, 0.09)
    return m


def build_futon_bed() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Seat cushion
    m.add_box(0.0, -0.10, 0.14, 1.80, 0.26, 0.82)
    # Backrest cushion
    m.add_box(0.0, 0.24, -0.34, 1.80, 0.54, 0.26)
    # Chunky side armrests
    m.add_box(-0.95, 0.02, 0.0, 0.14, 0.52, 1.06)
    m.add_box(0.95, 0.02, 0.0, 0.14, 0.52, 1.06)
    # Under-frame slab
    m.add_box(0.0, -0.31, 0.0, 1.86, 0.16, 1.02)
    return m


def build_penny_coin() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.065, 0.065, 0.014, segments=10, cap_uv_scale=0.48)
    return m


def build_sticky_note() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_box(0.0, 0.0, 0.0, 0.14, 0.014, 0.14)
    return m


def build_arcade_token() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.075, 0.075, 0.016, segments=10, cap_uv_scale=0.48)
    return m


def build_battery_pack() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, -0.005, 0.0, 0.045, 0.045, 0.14, segments=8, cap_uv_scale=0.16)
    m.add_cylinder(0.0, 0.073, 0.0, 0.022, 0.022, 0.018, segments=8, cap_uv_scale=0.1, wrap_uv_y=(0.1, 0.02))
    return m


def build_floppy_disk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    edge_uv = ((0.05, 0.12), (0.14, 0.12), (0.14, 0.04), (0.05, 0.04))
    m.add_box(0.0, 0.0, 0.0, 0.19, 0.02, 0.20, uv_front=edge_uv, uv_side=edge_uv)
    return m


def build_coffee_mug() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.085, 0.09, 0.19, segments=10, cap_uv_scale=0.12)
    # Chunky mug handle on +X side
    m.add_box(0.115, 0.045, 0.0, 0.06, 0.025, 0.03)
    m.add_box(0.115, -0.045, 0.0, 0.06, 0.025, 0.03)
    m.add_box(0.14, 0.0, 0.0, 0.025, 0.115, 0.03)
    return m


def build_stapler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Dark base + red angled top lever
    m.add_box(0.0, -0.04, 0.0, 0.09, 0.035, 0.28)
    m.add_box(0.0, 0.015, 0.01, 0.085, 0.06, 0.26)
    m.add_box(0.0, -0.01, -0.10, 0.08, 0.05, 0.06)
    return m


def build_mouse_ball() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_box(0.0, -0.01, 0.0, 0.15, 0.055, 0.23)
    m.add_box(0.0, 0.028, -0.02, 0.135, 0.032, 0.17)
    return m


def build_keyboard_90s() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = ((0.02, 0.12), (0.12, 0.12), (0.12, 0.02), (0.02, 0.02))
    m.add_box(0.0, -0.01, 0.0, 0.48, 0.048, 0.21, uv_front=side_uv, uv_side=side_uv)
    m.add_box(0.0, 0.018, -0.04, 0.46, 0.025, 0.11, uv_front=side_uv, uv_side=side_uv)
    return m


def build_cardboard_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_box(0.0, 0.0, 0.0, 0.56, 0.50, 0.56)
    return m


def build_crt_monitor() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    beige_uv = ((0.02, 0.12), (0.12, 0.12), (0.12, 0.02), (0.02, 0.02))
    # Monitor screen chassis (+Z front)
    m.add_box(0.0, 0.06, 0.10, 0.58, 0.50, 0.26, uv_top=beige_uv, uv_side=beige_uv)
    # Tapered CRT rear hump
    m.add_tapered_frustum(0.0, 0.06, -0.16, 0.50, 0.42, 0.28, 0.26, 0.28, uv_front=beige_uv, uv_side=beige_uv)
    # Swivel neck & pedestal base
    m.add_cylinder(0.0, -0.22, 0.02, 0.12, 0.10, 0.09, segments=8, cap_uv_scale=0.08, wrap_uv_y=(0.12, 0.02))
    m.add_box(0.0, -0.275, 0.02, 0.40, 0.045, 0.36, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    return m


def build_office_chair() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    metal_uv = ((0.02, 0.08), (0.08, 0.08), (0.08, 0.02), (0.02, 0.02))
    # Seat cushion
    m.add_box(0.0, -0.02, 0.04, 0.56, 0.11, 0.54)
    # Backrest
    m.add_box(0.0, 0.34, -0.22, 0.50, 0.52, 0.11)
    # Armrests
    m.add_box(-0.29, 0.14, 0.02, 0.07, 0.24, 0.36, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.29, 0.14, 0.02, 0.07, 0.24, 0.36, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    # Center pneumatic pole + 4 caster legs
    m.add_cylinder(0.0, -0.24, 0.0, 0.05, 0.05, 0.36, segments=8, cap_uv_scale=0.05)
    m.add_box(0.0, -0.43, 0.0, 0.64, 0.06, 0.09, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.0, -0.43, 0.0, 0.09, 0.06, 0.64, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    return m


def build_microwave() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = ((0.02, 0.12), (0.12, 0.12), (0.12, 0.02), (0.02, 0.02))
    m.add_box(0.0, 0.0, 0.0, 0.68, 0.42, 0.48, uv_top=side_uv, uv_side=side_uv)
    return m


def build_water_cooler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    white_uv = ((0.05, 0.95), (0.25, 0.95), (0.25, 0.65), (0.05, 0.65))
    # Lower dispenser body
    m.add_box(0.0, -0.22, 0.0, 0.46, 0.78, 0.46, uv_top=white_uv, uv_side=white_uv)
    # Upper blue 5-gallon water jug
    m.add_cylinder(0.0, 0.38, 0.0, 0.19, 0.19, 0.44, segments=10, cap_uv_scale=0.14, wrap_uv_y=(0.45, 0.02))
    return m


def build_arcade_cabinet() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = ((0.02, 0.16), (0.14, 0.16), (0.14, 0.02), (0.02, 0.02))
    # Main upright body (+Z front displays marquee, screen & buttons)
    m.add_box(0.0, 0.0, -0.04, 0.86, 1.66, 0.78, uv_top=side_uv, uv_side=side_uv)
    # Protruding control deck shelf
    m.add_box(0.0, -0.06, 0.40, 0.88, 0.14, 0.24, uv_top=side_uv, uv_front=side_uv, uv_side=side_uv)
    # Overhanging top marquee hood
    m.add_box(0.0, 0.72, 0.36, 0.88, 0.22, 0.16, uv_top=side_uv, uv_side=side_uv)
    return m


def build_vending_machine() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    red_uv = ((0.02, 0.12), (0.10, 0.12), (0.10, 0.02), (0.02, 0.02))
    m.add_box(0.0, 0.0, 0.0, 1.06, 1.84, 0.84, uv_top=red_uv, uv_side=red_uv)
    return m


def build_executive_desk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    wood_uv = ((0.02, 0.18), (0.18, 0.18), (0.18, 0.02), (0.02, 0.02))
    # Wide mahogany tabletop with green leather blotter UV on top
    m.add_box(0.0, 0.36, 0.0, 1.94, 0.12, 1.06, uv_front=wood_uv, uv_side=wood_uv)
    # Left & right drawer pedestals
    m.add_box(-0.68, -0.06, 0.0, 0.52, 0.74, 0.94, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.68, -0.06, 0.0, 0.52, 0.74, 0.94, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Modesty panel across back
    m.add_box(0.0, -0.04, -0.38, 1.24, 0.68, 0.10, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    return m


def build_retro_sedan() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    paint_uv = ((0.1, 0.65), (0.9, 0.65), (0.9, 0.40), (0.1, 0.40))
    glass_uv = ((0.1, 0.35), (0.9, 0.35), (0.9, 0.05), (0.1, 0.05))
    wheel_uv = ((0.1, 0.95), (0.3, 0.95), (0.3, 0.78), (0.1, 0.78))
    # Lower boxy 1994 sedan chassis (+Z front has headlights/grille)
    m.add_box(0.0, -0.08, 0.0, 1.54, 0.54, 2.52, uv_top=paint_uv, uv_side=paint_uv)
    # Upper greenhouse cabin
    m.add_box(0.0, 0.36, -0.10, 1.32, 0.44, 1.24, uv_top=paint_uv, uv_front=glass_uv, uv_side=glass_uv)
    # 4 chunky low-poly tires
    for wx in (-0.74, 0.74):
        for wz in (-0.76, 0.76):
            m.add_box(wx, -0.34, wz, 0.22, 0.38, 0.42, uv_top=wheel_uv, uv_front=wheel_uv, uv_side=wheel_uv)
    return m


def main() -> None:
    docs_out = Path(__file__).resolve().parents[2] / "docs" / "assets" / "models"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    docs_out.mkdir(parents=True, exist_ok=True)
    builders = {
        "exposure_buck": build_exposure_buck,
        "trial_cd": build_trial_cd,
        "rent_bill": build_rent_bill,
        "soda_can": build_soda_can,
        "vhs_tape": build_vhs_tape,
        "ramen_cup": build_ramen_cup,
        "sneaker": build_sneaker,
        "pizza_box": build_pizza_box,
        "textbook": build_textbook,
        "playdebt_console": build_playdebt_console,
        "boombox": build_boombox,
        "crt_tv": build_crt_tv,
        "nightstand": build_nightstand,
        "futon_bed": build_futon_bed,
        # 18 new multi-scale props
        "penny_coin": build_penny_coin,
        "sticky_note": build_sticky_note,
        "arcade_token": build_arcade_token,
        "battery_pack": build_battery_pack,
        "floppy_disk": build_floppy_disk,
        "coffee_mug": build_coffee_mug,
        "stapler": build_stapler,
        "mouse_ball": build_mouse_ball,
        "keyboard_90s": build_keyboard_90s,
        "cardboard_box": build_cardboard_box,
        "crt_monitor": build_crt_monitor,
        "office_chair": build_office_chair,
        "microwave": build_microwave,
        "water_cooler": build_water_cooler,
        "arcade_cabinet": build_arcade_cabinet,
        "vending_machine": build_vending_machine,
        "executive_desk": build_executive_desk,
        "retro_sedan": build_retro_sedan,
    }
    for name, fn in builders.items():
        mesh = fn()
        out_path = OUT_DIR / f"{name}.glb"
        mesh.export_glb(out_path, name)
        mesh.export_glb(docs_out / f"{name}.glb", name)
        tri_count = len(mesh.indices) // 3
        print(f"[GLB] {out_path.name:22s} | {tri_count:3d} tris | {out_path.stat().st_size:5d} bytes")


if __name__ == "__main__":
    main()
