#!/usr/bin/env python3
"""
Pure-Python glTF 2.0 (.glb) Low-Poly Neo-PS1 Prop & Furniture Generator.

Generates 39 UV-mapped, flat-shaded, origin-centered low-poly .glb meshes for
Late-Stage Katamari '95 (32 micro-to-macro stylized Katamari props + 7 new
architectural furniture, ramp, and patrol hazard meshes), exported to BOTH
`godot/assets/models/` and `docs/assets/models/`.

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
UVQuad = Tuple[Vec2, Vec2, Vec2, Vec2]


def uv_rect(u0: float, v0: float, u1: float, v1: float) -> UVQuad:
    """UV quad tuple matching add_quad order: bottom-left, bottom-right, top-right, top-left (v0=top, v1=bottom)."""
    return ((u0, v1), (u1, v1), (u1, v0), (u0, v0))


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
        uv_top: UVQuad | None = None,
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
        uv_back: UVQuad | None = None,
        uv_bottom: UVQuad | None = None,
    ) -> None:
        hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
        x0, x1 = cx - hx, cx + hx
        y0, y1 = cy - hy, cy + hy
        z0, z1 = cz - hz, cz + hz

        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        t_uv = uv_top or full
        f_uv = uv_front or full
        s_uv = uv_side or full
        b_uv = uv_back or s_uv
        bot_uv = uv_bottom or s_uv

        # Front (+Z)
        self.add_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), *f_uv)
        # Back (-Z)
        self.add_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), *b_uv)
        # Left (-X)
        self.add_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), *s_uv)
        # Right (+X)
        self.add_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), *s_uv)
        # Top (+Y)
        self.add_quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), *t_uv)
        # Bottom (-Y)
        self.add_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), *bot_uv)

    def add_cylinder(
        self,
        cx: float,
        cy: float,
        cz: float,
        r_bottom: float,
        r_top: float,
        height: float,
        segments: int = 12,
        cap_uv_scale: float = 0.45,
        wrap_uv_y: Tuple[float, float] = (1.0, 0.0),
        wrap_uv_x: Tuple[float, float] = (0.0, 1.0),
        cap_uv_center: Vec2 = (0.5, 0.5),
    ) -> None:
        y0 = cy - height * 0.5
        y1 = cy + height * 0.5
        cu, cv = cap_uv_center
        ux0, ux1 = wrap_uv_x
        for i in range(segments):
            a0 = (i / segments) * math.tau
            a1 = ((i + 1) / segments) * math.tau
            u0 = ux0 + (i / segments) * (ux1 - ux0)
            u1 = ux0 + ((i + 1) / segments) * (ux1 - ux0)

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
                (cu, cv),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
            )
            # Bottom cap (-Y)
            self.add_tri(
                (cx, y0, cz),
                (bx0, y0, bz0),
                (bx1, y0, bz1),
                (cu, cv),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
            )

    def add_cylinder_z(
        self,
        cx: float,
        cy: float,
        cz: float,
        r_back: float,
        r_front: float,
        depth: float,
        segments: int = 12,
        cap_uv_scale: float = 0.25,
        wrap_uv_y: Tuple[float, float] = (1.0, 0.0),
        wrap_uv_x: Tuple[float, float] = (0.0, 1.0),
        cap_uv_center: Vec2 = (0.5, 0.5),
    ) -> None:
        """Cylinder oriented along the Z axis (e.g. front-facing boombox speakers)."""
        z0 = cz - depth * 0.5
        z1 = cz + depth * 0.5
        cu, cv = cap_uv_center
        ux0, ux1 = wrap_uv_x
        for i in range(segments):
            a0 = (i / segments) * math.tau
            a1 = ((i + 1) / segments) * math.tau
            u0 = ux0 + (i / segments) * (ux1 - ux0)
            u1 = ux0 + ((i + 1) / segments) * (ux1 - ux0)

            bx0, by0 = cx + math.cos(a0) * r_back, cy + math.sin(a0) * r_back
            bx1, by1 = cx + math.cos(a1) * r_back, cy + math.sin(a1) * r_back
            fx0, fy0 = cx + math.cos(a0) * r_front, cy + math.sin(a0) * r_front
            fx1, fy1 = cx + math.cos(a1) * r_front, cy + math.sin(a1) * r_front

            # Side quad (outward winding)
            self.add_quad(
                (bx0, by0, z0),
                (bx1, by1, z0),
                (fx1, fy1, z1),
                (fx0, fy0, z1),
                (u0, wrap_uv_y[0]),
                (u1, wrap_uv_y[0]),
                (u1, wrap_uv_y[1]),
                (u0, wrap_uv_y[1]),
            )
            # Front cap (+Z)
            self.add_tri(
                (cx, cy, z1),
                (fx0, fy0, z1),
                (fx1, fy1, z1),
                (cu, cv),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
            )
            # Back cap (-Z)
            self.add_tri(
                (cx, cy, z0),
                (bx1, by1, z0),
                (bx0, by0, z0),
                (cu, cv),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
            )

    def add_cylinder_x(
        self,
        cx: float,
        cy: float,
        cz: float,
        r_left: float,
        r_right: float,
        width: float,
        segments: int = 8,
        cap_uv_scale: float = 0.18,
        wrap_uv_y: Tuple[float, float] = (1.0, 0.0),
        wrap_uv_x: Tuple[float, float] = (0.0, 1.0),
        cap_uv_center: Vec2 = (0.5, 0.5),
    ) -> None:
        """Cylinder oriented along the X axis (e.g. chunky side wheels)."""
        x0 = cx - width * 0.5
        x1 = cx + width * 0.5
        cu, cv = cap_uv_center
        ux0, ux1 = wrap_uv_x
        for i in range(segments):
            a0 = (i / segments) * math.tau
            a1 = ((i + 1) / segments) * math.tau
            u0 = ux0 + (i / segments) * (ux1 - ux0)
            u1 = ux0 + ((i + 1) / segments) * (ux1 - ux0)

            ly0, lz0 = cy + math.cos(a0) * r_left, cz + math.sin(a0) * r_left
            ly1, lz1 = cy + math.cos(a1) * r_left, cz + math.sin(a1) * r_left
            ry0, rz0 = cy + math.cos(a0) * r_right, cz + math.sin(a0) * r_right
            ry1, rz1 = cy + math.cos(a1) * r_right, cz + math.sin(a1) * r_right

            # Side tread quad (outward winding)
            self.add_quad(
                (x0, ly0, lz0),
                (x0, ly1, lz1),
                (x1, ry1, rz1),
                (x1, ry0, rz0),
                (u0, wrap_uv_y[0]),
                (u1, wrap_uv_y[0]),
                (u1, wrap_uv_y[1]),
                (u0, wrap_uv_y[1]),
            )
            # Right cap (+X)
            self.add_tri(
                (x1, cy, cz),
                (x1, ry0, rz0),
                (x1, ry1, rz1),
                (cu, cv),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
            )
            # Left cap (-X)
            self.add_tri(
                (x0, cy, cz),
                (x0, ly1, lz1),
                (x0, ly0, lz0),
                (cu, cv),
                (cu + math.cos(a1) * cap_uv_scale, cv + math.sin(a1) * cap_uv_scale),
                (cu + math.cos(a0) * cap_uv_scale, cv + math.sin(a0) * cap_uv_scale),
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
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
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


# =============================================================================
# TIER 0 — MICRO PROPS (ball starts at 18cm diameter)
# =============================================================================


def build_penny_coin() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.032, 0.032, 0.008, segments=12, cap_uv_scale=0.48)
    return m


def build_arcade_token() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.036, 0.036, 0.009, segments=12, cap_uv_scale=0.48)
    return m


def build_battery_pack() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Main cylindrical body (Y: -0.0425..+0.0325)
    m.add_cylinder(0.0, -0.005, 0.0, 0.022, 0.022, 0.075, segments=12, cap_uv_scale=0.16)
    # Positive terminal nub (Y: +0.0325..+0.0425)
    m.add_cylinder(0.0, 0.0375, 0.0, 0.011, 0.011, 0.010, segments=8, cap_uv_scale=0.10, wrap_uv_y=(0.10, 0.02))
    return m


def build_sticky_note() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_box(0.0, 0.0, 0.0, 0.095, 0.008, 0.095)
    return m


def build_floppy_disk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    edge_uv = uv_rect(0.05, 0.04, 0.14, 0.12)
    m.add_box(0.0, 0.0, 0.0, 0.11, 0.012, 0.115, uv_front=edge_uv, uv_side=edge_uv)
    return m


# =============================================================================
# TIER 1 — SMALL PROPS
# =============================================================================


def build_exposure_buck() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Gently arched $0 Exposure Buck bill (0.15 x 0.01 x 0.08m)
    left_uv = uv_rect(0.0, 0.0, 0.5, 1.0)
    right_uv = uv_rect(0.5, 0.0, 1.0, 1.0)
    m.add_box(-0.0375, 0.0015, 0.0, 0.075, 0.007, 0.08, uv_top=left_uv, uv_front=left_uv, uv_bottom=left_uv)
    m.add_box(0.0375, -0.0015, 0.0, 0.075, 0.007, 0.08, uv_top=right_uv, uv_front=right_uv, uv_bottom=right_uv)
    return m


def build_trial_cd() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_cylinder(0.0, 0.0, 0.0, 0.068, 0.068, 0.008, segments=12, cap_uv_scale=0.48)
    return m


def build_coffee_mug() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    ceramic_uv = uv_rect(0.02, 0.14, 0.12, 0.24)
    # Cup body (radius 0.055m, height 0.125m, Y: -0.0625..+0.0625)
    m.add_cylinder(0.0, 0.0, 0.0, 0.053, 0.055, 0.125, segments=12, cap_uv_scale=0.12)
    # Chunky mug handle on +X side
    m.add_box(0.072, 0.030, 0.0, 0.038, 0.016, 0.020, uv_top=ceramic_uv, uv_front=ceramic_uv, uv_side=ceramic_uv)
    m.add_box(0.072, -0.030, 0.0, 0.038, 0.016, 0.020, uv_top=ceramic_uv, uv_front=ceramic_uv, uv_side=ceramic_uv)
    m.add_box(0.086, 0.0, 0.0, 0.016, 0.076, 0.020, uv_top=ceramic_uv, uv_front=ceramic_uv, uv_side=ceramic_uv)
    return m


def build_mouse_ball() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.09 x 0.045 x 0.14m
    m.add_box(0.0, -0.0085, 0.0, 0.09, 0.028, 0.14)
    m.add_box(0.0, 0.014, -0.012, 0.080, 0.017, 0.105)
    return m


def build_stapler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.06 x 0.07 x 0.18m: dark base + red upper lever + back hinge
    m.add_box(0.0, -0.025, 0.0, 0.06, 0.020, 0.18)
    m.add_box(0.0, 0.015, 0.006, 0.056, 0.040, 0.168)
    m.add_box(0.0, -0.005, -0.065, 0.054, 0.032, 0.040)
    return m


def build_rent_bill() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    edge_uv = uv_rect(0.02, 0.02, 0.08, 0.06)
    m.add_box(0.0, 0.0, 0.0, 0.21, 0.016, 0.26, uv_side=edge_uv, uv_front=edge_uv)
    return m


# =============================================================================
# TIER 2 — MEDIUM-SMALL PROPS
# =============================================================================


def build_soda_can() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Radius 0.055m, total height 0.165m (Y: -0.0825..+0.0825)
    m.add_cylinder(0.0, -0.010, 0.0, 0.055, 0.055, 0.145, segments=12, cap_uv_scale=0.12)
    m.add_cylinder(0.0, 0.0725, 0.0, 0.055, 0.044, 0.020, segments=12, cap_uv_scale=0.08, wrap_uv_y=(0.08, 0.02))
    return m


def build_ramen_cup() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # r_bot 0.055m, r_top 0.075m, total height 0.16m (Y: -0.08..+0.08)
    m.add_cylinder(0.0, -0.006, 0.0, 0.055, 0.072, 0.148, segments=12, cap_uv_scale=0.18)
    m.add_cylinder(0.0, 0.074, 0.0, 0.075, 0.075, 0.012, segments=12, cap_uv_scale=0.15, wrap_uv_y=(0.08, 0.02))
    return m


def build_vhs_tape() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.02, 0.02, 0.14, 0.98)
    m.add_box(0.0, 0.0, 0.0, 0.14, 0.038, 0.24, uv_side=side_uv, uv_front=side_uv)
    return m


def build_sneaker() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.14 x 0.15 x 0.30m (sole + upper + tongue/collar)
    m.add_box(0.0, -0.055, 0.0, 0.14, 0.040, 0.30)
    m.add_box(0.0, -0.005, 0.020, 0.132, 0.060, 0.240)
    m.add_box(0.0, 0.040, -0.060, 0.126, 0.070, 0.140)
    return m


def build_keyboard_90s() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    # 0.44 x 0.045 x 0.18m
    m.add_box(0.0, -0.0075, 0.0, 0.44, 0.030, 0.18, uv_front=side_uv, uv_side=side_uv)
    m.add_box(0.0, 0.015, -0.035, 0.42, 0.015, 0.095, uv_front=side_uv, uv_side=side_uv)
    return m


def build_textbook() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    pages_uv = uv_rect(0.85, 0.85, 0.98, 0.98)
    # 0.26 x 0.085 x 0.34m (pages block + protruding hard covers)
    m.add_box(0.0, 0.0, 0.0, 0.244, 0.061, 0.324, uv_side=pages_uv, uv_front=pages_uv)
    m.add_box(0.0, 0.0365, 0.0, 0.26, 0.012, 0.34, uv_side=pages_uv, uv_front=pages_uv)
    m.add_box(0.0, -0.0365, 0.0, 0.26, 0.012, 0.34, uv_side=pages_uv, uv_front=pages_uv)
    return m


def build_cardboard_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    m.add_box(0.0, 0.0, 0.0, 0.50, 0.44, 0.50)
    return m


# =============================================================================
# TIER 3 — APPLIANCES & OFFICE GEAR
# =============================================================================


def build_playdebt_console() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.05, 0.05, 0.20, 0.20)
    # 0.36 x 0.085 x 0.28m (chassis + raised circular CD lid)
    m.add_box(0.0, -0.0085, 0.0, 0.36, 0.068, 0.28, uv_side=side_uv, uv_front=side_uv)
    m.add_cylinder(0.0, 0.034, 0.0, 0.105, 0.098, 0.017, segments=12, cap_uv_scale=0.32)
    return m


def build_pizza_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    cardboard_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    # 0.46 x 0.075 x 0.46m (tray + hero printed lid)
    m.add_box(0.0, -0.0095, 0.0, 0.444, 0.056, 0.444, uv_top=cardboard_uv, uv_front=cardboard_uv, uv_side=cardboard_uv)
    m.add_box(0.0, 0.028, 0.0, 0.46, 0.019, 0.46, uv_front=cardboard_uv, uv_side=cardboard_uv)
    return m


def build_crt_monitor() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    beige_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    # 0.48 x 0.46 x 0.46m (front bezel + tapered CRT hump + swivel neck & pedestal base)
    m.add_box(0.0, 0.050, 0.125, 0.48, 0.36, 0.21, uv_top=beige_uv, uv_side=beige_uv)
    m.add_tapered_frustum(0.0, 0.050, -0.105, 0.42, 0.32, 0.24, 0.20, 0.25, uv_front=beige_uv, uv_side=beige_uv)
    m.add_cylinder(0.0, -0.160, 0.02, 0.095, 0.080, 0.065, segments=8, cap_uv_scale=0.08, wrap_uv_y=(0.12, 0.02))
    m.add_box(0.0, -0.210, 0.02, 0.34, 0.040, 0.30, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    return m


def build_microwave() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    m.add_box(0.0, 0.0, 0.0, 0.58, 0.36, 0.42, uv_top=side_uv, uv_side=side_uv)
    return m


def build_boombox() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.62 x 0.30 x 0.22m (body + front speaker rings along Z + carry handle)
    m.add_box(0.0, -0.035, -0.010, 0.62, 0.23, 0.20)
    # Left & right protruding speaker rings oriented along +Z
    m.add_cylinder_z(-0.185, -0.035, 0.100, 0.082, 0.078, 0.020, segments=12, cap_uv_scale=0.22)
    m.add_cylinder_z(0.185, -0.035, 0.100, 0.082, 0.078, 0.020, segments=12, cap_uv_scale=0.22)
    # Carry handle posts + top bar
    m.add_box(-0.21, 0.105, -0.010, 0.042, 0.055, 0.042)
    m.add_box(0.21, 0.105, -0.010, 0.042, 0.055, 0.042)
    m.add_box(0.0, 0.134, -0.010, 0.47, 0.032, 0.042)
    return m


def build_office_chair() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    metal_uv = uv_rect(0.02, 0.02, 0.08, 0.08)
    # 0.64 x 0.94 x 0.64m (seat + backrest + armrests + pole + 4 caster legs)
    m.add_box(0.0, -0.05, 0.04, 0.54, 0.10, 0.52)
    m.add_box(0.0, 0.23, -0.21, 0.48, 0.48, 0.10)
    m.add_box(-0.28, 0.08, 0.02, 0.06, 0.22, 0.34, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.28, 0.08, 0.02, 0.06, 0.22, 0.34, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_cylinder(0.0, -0.27, 0.0, 0.045, 0.045, 0.34, segments=8, cap_uv_scale=0.05)
    m.add_box(0.0, -0.44, 0.0, 0.64, 0.06, 0.085, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.0, -0.44, 0.0, 0.085, 0.06, 0.64, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    return m


def build_water_cooler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    white_uv = uv_rect(0.05, 0.65, 0.25, 0.95)
    # 0.46 x 1.18 x 0.46m (dispenser body + blue 5-gallon jug)
    m.add_box(0.0, -0.21, 0.0, 0.46, 0.76, 0.46, uv_top=white_uv, uv_side=white_uv)
    m.add_cylinder(0.0, 0.38, 0.0, 0.185, 0.185, 0.42, segments=12, cap_uv_scale=0.14, wrap_uv_y=(0.45, 0.02))
    return m


# =============================================================================
# TIER 4 — LARGE FURNITURE & MACHINES
# =============================================================================


def build_crt_tv() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    plastic_uv = uv_rect(0.02, 0.02, 0.08, 0.08)
    # 0.82 x 0.72 x 0.78m (Y-centered -0.36..+0.36, classic 4:3 CRT + rabbit ears)
    m.add_box(0.0, -0.06, 0.22, 0.82, 0.60, 0.34, uv_top=plastic_uv, uv_side=plastic_uv)
    m.add_tapered_frustum(0.0, -0.06, -0.17, 0.72, 0.52, 0.38, 0.30, 0.44, uv_front=plastic_uv, uv_side=plastic_uv)
    # Rabbit-ear antenna base + low-poly V rods reaching Y=+0.36
    m.add_box(0.0, 0.26, 0.16, 0.16, 0.04, 0.10, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    m.add_box(-0.14, 0.315, 0.16, 0.028, 0.09, 0.028, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    m.add_box(0.14, 0.315, 0.16, 0.028, 0.09, 0.028, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    return m


def build_nightstand() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.84 x 0.78 x 0.66m (cabinet + overhanging top + 2 drawer plates + 4 legs)
    m.add_box(0.0, 0.02, -0.015, 0.76, 0.60, 0.57)
    m.add_box(0.0, 0.355, 0.0, 0.84, 0.07, 0.66)
    m.add_box(0.0, 0.16, 0.285, 0.66, 0.22, 0.03)
    m.add_box(0.0, -0.10, 0.285, 0.66, 0.22, 0.03)
    for lx in (-0.31, 0.31):
        for lz in (-0.23, 0.20):
            m.add_box(lx, -0.335, lz, 0.08, 0.11, 0.08)
    return m


def build_arcade_cabinet() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.02, 0.02, 0.14, 0.16)
    # 0.88 x 1.82 x 0.84m (upright body + control deck + marquee hood)
    m.add_box(0.0, 0.0, -0.06, 0.84, 1.82, 0.72, uv_top=side_uv, uv_side=side_uv)
    m.add_box(0.0, -0.06, 0.31, 0.88, 0.14, 0.22, uv_top=side_uv, uv_front=side_uv, uv_side=side_uv)
    m.add_box(0.0, 0.79, 0.32, 0.88, 0.24, 0.18, uv_top=side_uv, uv_side=side_uv)
    return m


def build_vending_machine() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    red_uv = uv_rect(0.02, 0.02, 0.10, 0.12)
    m.add_box(0.0, 0.0, 0.0, 1.12, 2.02, 0.88, uv_top=red_uv, uv_side=red_uv)
    return m


def build_futon_bed() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.15 x 0.96 x 1.12m (seat + backrest + armrests + under-frame)
    m.add_box(0.0, -0.11, 0.15, 1.85, 0.28, 0.82)
    m.add_box(0.0, 0.21, -0.39, 1.85, 0.54, 0.28)
    m.add_box(-0.995, -0.04, 0.0, 0.16, 0.56, 1.12)
    m.add_box(0.995, -0.04, 0.0, 0.16, 0.56, 1.12)
    m.add_box(0.0, -0.38, 0.0, 1.94, 0.20, 1.06)
    return m


# =============================================================================
# TIER 5 — MACRO SHOWSTOPPERS
# =============================================================================


def build_executive_desk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    wood_uv = uv_rect(0.02, 0.02, 0.18, 0.18)
    # 2.25 x 0.88 x 1.15m (tabletop + 2 drawer pedestals + modesty panel)
    m.add_box(0.0, 0.38, 0.0, 2.25, 0.12, 1.15, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(-0.78, -0.06, 0.0, 0.56, 0.76, 1.00, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.78, -0.06, 0.0, 0.56, 0.76, 1.00, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.0, -0.04, -0.42, 1.40, 0.70, 0.10, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    return m


def build_retro_sedan() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    paint_uv = uv_rect(0.10, 0.40, 0.90, 0.65)
    glass_uv = uv_rect(0.10, 0.05, 0.90, 0.35)
    wheel_uv = uv_rect(0.10, 0.78, 0.30, 0.95)
    # 1.82 x 1.30 x 3.65m (true boxy 1994 car scale: lower chassis + cabin + 4 tires)
    m.add_box(0.0, -0.08, 0.0, 1.76, 0.64, 3.65, uv_top=paint_uv, uv_side=paint_uv)
    m.add_box(0.0, 0.445, -0.18, 1.52, 0.41, 1.78, uv_top=paint_uv, uv_front=glass_uv, uv_side=glass_uv)
    for wx in (-0.80, 0.80):
        for wz in (-1.12, 1.12):
            m.add_box(wx, -0.40, wz, 0.22, 0.50, 0.56, uv_top=wheel_uv, uv_front=wheel_uv, uv_side=wheel_uv)
    return m


# =============================================================================
# ARCHITECTURAL FURNITURE, RAMPS & HAZARDS (7 NEW MODELS)
# =============================================================================


def build_study_desk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.60 x 0.76 x 0.84m (Y: -0.38..+0.38), texture: prop_furniture_wood.png
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    drawer_uv = uv_rect(0.02, 0.54, 0.98, 0.98)

    # Full tabletop slab at top y=+0.35 (Y: +0.32..+0.38)
    m.add_box(0.0, 0.35, 0.0, 1.60, 0.06, 0.84, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Left side panel (Y: -0.38..+0.32)
    m.add_box(-0.72, -0.03, 0.0, 0.08, 0.70, 0.78, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Right drawer pedestal body (Y: -0.38..+0.32)
    m.add_box(0.50, -0.03, -0.01, 0.52, 0.70, 0.76, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # 3 protruding drawer face plates on +Z front
    for dy in (0.19, -0.03, -0.25):
        m.add_box(0.50, dy, 0.385, 0.46, 0.19, 0.03, uv_top=wood_uv, uv_front=drawer_uv, uv_side=wood_uv)
    # Back modesty panel
    m.add_box(-0.22, 0.02, -0.35, 0.92, 0.56, 0.06, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    return m


def build_coffee_table() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.40 x 0.42 x 0.82m (Y: -0.21..+0.21), texture: prop_furniture_wood.png
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)

    # Top slab (Y: +0.16..+0.21)
    m.add_box(0.0, 0.185, 0.0, 1.40, 0.05, 0.82, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # 4 chunky corner legs extending down to y=-0.21
    for lx in (-0.61, 0.61):
        for lz in (-0.32, 0.32):
            m.add_box(lx, -0.025, lz, 0.09, 0.37, 0.09, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Lower magazine shelf slab
    m.add_box(0.0, -0.08, 0.0, 1.22, 0.04, 0.66, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    return m


def build_kitchen_counter() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.40 x 0.86 x 0.86m (Y: -0.43..+0.43), texture: prop_counter_top.png
    formica_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    cabinet_uv = uv_rect(0.02, 0.54, 0.48, 0.98)
    metal_uv = uv_rect(0.54, 0.54, 0.98, 0.98)
    body_uv = uv_rect(0.04, 0.56, 0.16, 0.72)

    # Lower cabinet base (2.32 x 0.78 x 0.78, Y: -0.43..+0.35)
    m.add_box(0.0, -0.04, -0.02, 2.32, 0.78, 0.78, uv_top=body_uv, uv_front=cabinet_uv, uv_side=body_uv)
    # 4 cabinet door plates along +Z front
    for dx in (-0.84, -0.28, 0.28, 0.84):
        m.add_box(dx, -0.02, 0.382, 0.52, 0.66, 0.025, uv_top=body_uv, uv_front=cabinet_uv, uv_side=body_uv)
    # Overhanging speckled formica countertop (Y: +0.35..+0.422, flush sink rim tops at +0.430)
    m.add_box(0.0, 0.386, 0.0, 2.40, 0.072, 0.86, uv_top=formica_uv, uv_front=formica_uv, uv_side=formica_uv)
    # Low-poly stainless sink basin + subtle rim + flush faucet nub (climbable top at Y=+0.43)
    m.add_box(0.48, 0.424, 0.02, 0.60, 0.004, 0.44, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.48, 0.426, 0.24, 0.64, 0.008, 0.04, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.48, 0.426, -0.20, 0.64, 0.008, 0.04, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.18, 0.426, 0.02, 0.04, 0.008, 0.40, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.78, 0.426, 0.02, 0.04, 0.008, 0.40, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.48, 0.426, -0.27, 0.14, 0.008, 0.06, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    return m


def build_vhs_shelf() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.60 x 1.52 x 0.52m (Y: -0.76..+0.76), texture: prop_vhs_rack.png
    navy_uv = uv_rect(0.02, 0.02, 0.14, 0.14)
    header_uv = uv_rect(0.02, 0.02, 0.98, 0.22)

    # Top marquee header (Y: +0.56..+0.76)
    m.add_box(0.0, 0.66, 0.0, 2.60, 0.20, 0.52, uv_top=navy_uv, uv_front=header_uv, uv_back=header_uv, uv_side=navy_uv)
    # Bottom kickplate (Y: -0.76..-0.64)
    m.add_box(0.0, -0.70, 0.0, 2.60, 0.12, 0.52, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)
    # Left & right end panels (Y: -0.64..+0.56)
    m.add_box(-1.26, -0.04, 0.0, 0.08, 1.20, 0.52, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)
    m.add_box(1.26, -0.04, 0.0, 0.08, 1.20, 0.52, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)
    # Center divider spine
    m.add_box(0.0, -0.04, 0.0, 2.44, 1.20, 0.08, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)

    # 2 internal shelf decks + 3 tiers of packed VHS tape rows facing BOTH +Z and -Z
    m.add_box(0.0, -0.26, 0.0, 2.44, 0.04, 0.50, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)
    m.add_box(0.0, 0.14, 0.0, 2.44, 0.04, 0.50, uv_top=navy_uv, uv_front=navy_uv, uv_side=navy_uv)

    tiers = [
        (-0.49, 0.75, 0.98),  # Bottom shelf tapes (Y: -0.64..-0.34)
        (-0.09, 0.50, 0.73),  # Middle shelf tapes (Y: -0.24..+0.06)
        (0.31, 0.24, 0.48),   # Top shelf tapes (Y: +0.16..+0.46)
    ]
    for cy, v0, v1 in tiers:
        tape_uv = uv_rect(0.02, v0, 0.98, v1)
        for bx in (-0.60, 0.60):
            # +Z facing cassette row
            m.add_box(bx, cy, 0.13, 1.16, 0.30, 0.18, uv_top=navy_uv, uv_front=tape_uv, uv_back=tape_uv, uv_side=navy_uv)
            # -Z facing cassette row
            m.add_box(bx, cy, -0.13, 1.16, 0.30, 0.18, uv_top=navy_uv, uv_front=tape_uv, uv_back=tape_uv, uv_side=navy_uv)
    return m


def build_dining_table() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.26 x 0.72 x 1.26m (Y: -0.36..+0.36), texture: prop_counter_top.png
    formica_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    metal_uv = uv_rect(0.54, 0.54, 0.98, 0.98)

    # Square food-court tabletop (Y: +0.30..+0.36)
    m.add_box(0.0, 0.33, 0.0, 1.26, 0.06, 1.26, uv_top=formica_uv, uv_front=formica_uv, uv_side=formica_uv)
    # Sturdy central brushed-metal pedestal column (Y: -0.30..+0.30)
    m.add_cylinder(
        0.0,
        0.0,
        0.0,
        0.09,
        0.09,
        0.60,
        segments=8,
        cap_uv_scale=0.18,
        wrap_uv_y=(0.98, 0.54),
        wrap_uv_x=(0.54, 0.98),
        cap_uv_center=(0.76, 0.76),
    )
    # Wide cross floor base extending down to y=-0.36
    m.add_box(0.0, -0.33, 0.0, 0.74, 0.06, 0.18, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.0, -0.33, 0.0, 0.18, 0.06, 0.74, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    m.add_box(0.0, -0.315, 0.0, 0.30, 0.09, 0.30, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    return m


def build_ramp_wedge() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.10 x 0.42 x 1.40m (X: -0.55..+0.55, Y: -0.21..+0.21, Z: -0.70..+0.70)
    # Rises linearly from Y=-0.21 at Z=+0.70 (low end) up to Y=+0.21 at Z=-0.70 (high end)
    x0, x1 = -0.55, 0.55
    y0, y1 = -0.21, 0.21
    z_back, z_front = -0.70, 0.70

    fl = (x0, y0, z_front)
    fr = (x1, y0, z_front)
    bl = (x0, y0, z_back)
    br = (x1, y0, z_back)
    tl = (x0, y1, z_back)
    tr = (x1, y1, z_back)

    cardboard_uv = uv_rect(0.14, 0.04, 0.28, 0.18)

    # 1. Sloped top deck: (u=0..1, v=1) at low +Z edge, (u=0..1, v=0) at high -Z edge
    m.add_quad(fl, fr, tr, tl, (0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
    # 2. Vertical back wall (Z = -0.70, normal -Z)
    m.add_quad(br, bl, tl, tr, *cardboard_uv)
    # 3. Bottom face (Y = -0.21, normal -Y)
    m.add_quad(bl, br, fr, fl, *cardboard_uv)
    # 4. Left triangle (X = -0.55, normal -X)
    m.add_tri(bl, fl, tl, (0.14, 0.18), (0.28, 0.18), (0.14, 0.04))
    # 5. Right triangle (X = +0.55, normal +X)
    m.add_tri(fr, br, tr, (0.14, 0.18), (0.28, 0.18), (0.28, 0.04))
    return m


def build_patrol_hazard() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.64 x 0.40 x 0.72m (Y: -0.20..+0.20), texture: prop_patrol_bot.png
    # Facing +Z: armored chassis + front bumper + 4 side wheels + glowing red beacon dome
    body_uv = uv_rect(0.02, 0.54, 0.98, 0.96)
    body_top_uv = uv_rect(0.06, 0.54, 0.94, 0.72)
    bumper_uv = uv_rect(0.54, 0.04, 0.96, 0.46)

    # Main armored chassis body
    m.add_box(0.0, -0.02, -0.03, 0.52, 0.22, 0.58, uv_top=body_top_uv, uv_front=body_uv, uv_back=body_uv, uv_side=body_uv)
    # Protruding front rubber bumper (+Z to +0.36) + rear bumper (-Z to -0.36)
    m.add_box(0.0, -0.06, 0.31, 0.58, 0.12, 0.10, uv_top=bumper_uv, uv_front=bumper_uv, uv_side=bumper_uv)
    m.add_box(0.0, -0.06, -0.34, 0.54, 0.10, 0.04, uv_top=bumper_uv, uv_front=bumper_uv, uv_side=bumper_uv)
    # 4 chunky side wheels extending to Y=-0.20 and X=±0.32
    for wx in (-0.28, 0.28):
        for wz in (-0.18, 0.16):
            m.add_cylinder_x(
                wx,
                -0.10,
                wz,
                0.10,
                0.10,
                0.08,
                segments=8,
                cap_uv_scale=0.18,
                wrap_uv_y=(0.46, 0.04),
                wrap_uv_x=(0.54, 0.96),
                cap_uv_center=(0.75, 0.25),
            )
    # Dark collar + faceted glowing red alert dome reaching Y=+0.20
    m.add_cylinder(
        0.0,
        0.105,
        -0.02,
        0.12,
        0.11,
        0.03,
        segments=8,
        cap_uv_scale=0.16,
        wrap_uv_y=(0.46, 0.04),
        wrap_uv_x=(0.54, 0.96),
        cap_uv_center=(0.75, 0.25),
    )
    m.add_cylinder(
        0.0,
        0.150,
        -0.02,
        0.095,
        0.088,
        0.06,
        segments=8,
        cap_uv_scale=0.18,
        wrap_uv_y=(0.46, 0.04),
        wrap_uv_x=(0.04, 0.46),
        cap_uv_center=(0.25, 0.25),
    )
    m.add_cylinder(
        0.0,
        0.190,
        -0.02,
        0.088,
        0.050,
        0.02,
        segments=8,
        cap_uv_scale=0.18,
        wrap_uv_y=(0.30, 0.04),
        wrap_uv_x=(0.04, 0.46),
        cap_uv_center=(0.25, 0.25),
    )
    return m


def main() -> None:
    docs_out = Path(__file__).resolve().parents[2] / "docs" / "assets" / "models"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    docs_out.mkdir(parents=True, exist_ok=True)
    builders = {
        # Tier 0 — Micro props
        "penny_coin": build_penny_coin,
        "arcade_token": build_arcade_token,
        "battery_pack": build_battery_pack,
        "sticky_note": build_sticky_note,
        "floppy_disk": build_floppy_disk,
        # Tier 1 — Small props
        "exposure_buck": build_exposure_buck,
        "trial_cd": build_trial_cd,
        "coffee_mug": build_coffee_mug,
        "mouse_ball": build_mouse_ball,
        "stapler": build_stapler,
        "rent_bill": build_rent_bill,
        # Tier 2 — Medium-small props
        "soda_can": build_soda_can,
        "ramen_cup": build_ramen_cup,
        "vhs_tape": build_vhs_tape,
        "sneaker": build_sneaker,
        "keyboard_90s": build_keyboard_90s,
        "textbook": build_textbook,
        "cardboard_box": build_cardboard_box,
        # Tier 3 — Appliances & office gear
        "playdebt_console": build_playdebt_console,
        "pizza_box": build_pizza_box,
        "crt_monitor": build_crt_monitor,
        "microwave": build_microwave,
        "boombox": build_boombox,
        "office_chair": build_office_chair,
        "water_cooler": build_water_cooler,
        # Tier 4 — Large furniture & machines
        "crt_tv": build_crt_tv,
        "nightstand": build_nightstand,
        "arcade_cabinet": build_arcade_cabinet,
        "vending_machine": build_vending_machine,
        "futon_bed": build_futon_bed,
        # Tier 5 — Macro showstoppers
        "executive_desk": build_executive_desk,
        "retro_sedan": build_retro_sedan,
        # 7 new architectural furniture, ramp & patrol hazard meshes
        "study_desk": build_study_desk,
        "coffee_table": build_coffee_table,
        "kitchen_counter": build_kitchen_counter,
        "vhs_shelf": build_vhs_shelf,
        "dining_table": build_dining_table,
        "ramp_wedge": build_ramp_wedge,
        "patrol_hazard": build_patrol_hazard,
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
