#!/usr/bin/env python3
"""
Pure-Python glTF 2.0 (.glb) Low-Poly Neo-PS1 Prop & Furniture Generator.

Generates 79 UV-mapped, flat-shaded, origin-centered sculpted low-poly .glb
meshes for Late-Stage Katamari '95 (32 stylized Katamari props + 7
architectural furniture, ramp, and patrol hazard meshes + 8 lived-in 90s
furniture, decor, and clutter meshes + 6 researched landmark & prop meshes +
6 natural climb/bridge objects + 2 central vertical zone landmarks + 10
sculpted 90s nostalgia props + 4 big over-and-under architectural landmarks +
4 1990s shopping mall architectural landmarks), exported to BOTH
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

    def add_rotated_box_y(
        self,
        cx: float,
        cy: float,
        cz: float,
        sx: float,
        sy: float,
        sz: float,
        yaw: float,
        uv_top: UVQuad | None = None,
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
        uv_back: UVQuad | None = None,
        uv_bottom: UVQuad | None = None,
    ) -> None:
        """Box rotated around the Y axis by `yaw` radians about its center (cx, cy, cz)."""
        hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
        c, s = math.cos(yaw), math.sin(yaw)

        def rot(lx: float, ly: float, lz: float) -> Vec3:
            return (cx + lx * c + lz * s, cy + ly, cz - lx * s + lz * c)

        p000 = rot(-hx, -hy, -hz)
        p100 = rot(hx, -hy, -hz)
        p110 = rot(hx, hy, -hz)
        p010 = rot(-hx, hy, -hz)
        p001 = rot(-hx, -hy, hz)
        p101 = rot(hx, -hy, hz)
        p111 = rot(hx, hy, hz)
        p011 = rot(-hx, hy, hz)

        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        t_uv = uv_top or full
        f_uv = uv_front or full
        s_uv = uv_side or full
        b_uv = uv_back or s_uv
        bot_uv = uv_bottom or s_uv

        # Front (+Z local)
        self.add_quad(p001, p101, p111, p011, *f_uv)
        # Back (-Z local)
        self.add_quad(p100, p000, p010, p110, *b_uv)
        # Left (-X local)
        self.add_quad(p000, p001, p011, p010, *s_uv)
        # Right (+X local)
        self.add_quad(p101, p100, p110, p111, *s_uv)
        # Top (+Y local)
        self.add_quad(p011, p111, p110, p010, *t_uv)
        # Bottom (-Y local)
        self.add_quad(p000, p100, p101, p001, *bot_uv)

    def add_octahedron(
        self,
        cx: float,
        cy: float,
        cz: float,
        rx: float,
        ry: float,
        rz: float,
        yaw: float = 0.0,
        uv: UVQuad | None = None,
    ) -> None:
        """Faceted 8-triangle octahedron (e.g. crumpled paper wads) with outward winding."""
        c, s = math.cos(yaw), math.sin(yaw)

        def rot(lx: float, ly: float, lz: float) -> Vec3:
            return (cx + lx * c + lz * s, cy + ly, cz - lx * s + lz * c)

        top = rot(0.0, ry, 0.0)
        bot = rot(0.0, -ry, 0.0)
        px = rot(rx, 0.0, 0.0)
        nx = rot(-rx, 0.0, 0.0)
        pz = rot(0.0, 0.0, rz)
        nz = rot(0.0, 0.0, -rz)

        quad = uv or ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        uv_bl, uv_br, uv_tr, uv_tl = quad
        uv_top = ((uv_tl[0] + uv_tr[0]) * 0.5, (uv_tl[1] + uv_tr[1]) * 0.5)

        # Upper 4 outward-facing triangles
        self.add_tri(pz, px, top, uv_bl, uv_br, uv_top)
        self.add_tri(px, nz, top, uv_bl, uv_br, uv_top)
        self.add_tri(nz, nx, top, uv_bl, uv_br, uv_top)
        self.add_tri(nx, pz, top, uv_bl, uv_br, uv_top)
        # Lower 4 outward-facing triangles
        self.add_tri(px, pz, bot, uv_bl, uv_br, uv_top)
        self.add_tri(nz, px, bot, uv_bl, uv_br, uv_top)
        self.add_tri(nx, nz, bot, uv_bl, uv_br, uv_top)
        self.add_tri(pz, nx, bot, uv_bl, uv_br, uv_top)

    def add_hex(
        self,
        b00: Vec3,
        b10: Vec3,
        b11: Vec3,
        b01: Vec3,
        t00: Vec3,
        t10: Vec3,
        t11: Vec3,
        t01: Vec3,
        uv_top: UVQuad | None = None,
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
        uv_back: UVQuad | None = None,
        uv_bottom: UVQuad | None = None,
    ) -> None:
        """General 8-corner hexahedron with outward winding (00=-X-Z, 10=+X-Z, 11=+X+Z, 01=-X+Z)."""
        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        t_uv = uv_top or full
        f_uv = uv_front or full
        s_uv = uv_side or full
        b_uv = uv_back or s_uv
        bot_uv = uv_bottom or s_uv

        self.add_quad(b01, b11, t11, t01, *f_uv)   # Front (+Z)
        self.add_quad(b10, b00, t00, t10, *b_uv)   # Back (-Z)
        self.add_quad(b00, b01, t01, t00, *s_uv)   # Left (-X)
        self.add_quad(b11, b10, t10, t11, *s_uv)   # Right (+X)
        self.add_quad(t01, t11, t10, t00, *t_uv)   # Top (+Y)
        self.add_quad(b00, b10, b11, b01, *bot_uv) # Bottom (-Y)

    def add_sloped_prism(
        self,
        cx: float,
        y_bot: float,
        cz: float,
        sx_back: float,
        sx_front: float,
        sy_back: float,
        sy_front: float,
        sz: float,
        top_z_back: float | None = None,
        top_z_front: float | None = None,
        top_sx_back: float | None = None,
        top_sx_front: float | None = None,
        uv_top: UVQuad | None = None,
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
        uv_back: UVQuad | None = None,
        uv_bottom: UVQuad | None = None,
    ) -> None:
        """Sloped/tapered trapezoidal prism resting on y_bot (front=+Z, back=-Z)."""
        zb = cz - sz * 0.5
        zf = cz + sz * 0.5
        tzb = zb if top_z_back is None else top_z_back
        tzf = zf if top_z_front is None else top_z_front
        hxb = sx_back * 0.5
        hxf = sx_front * 0.5
        thxb = (sx_back if top_sx_back is None else top_sx_back) * 0.5
        thxf = (sx_front if top_sx_front is None else top_sx_front) * 0.5
        ytb = y_bot + sy_back
        ytf = y_bot + sy_front

        self.add_hex(
            (cx - hxb, y_bot, zb),
            (cx + hxb, y_bot, zb),
            (cx + hxf, y_bot, zf),
            (cx - hxf, y_bot, zf),
            (cx - thxb, ytb, tzb),
            (cx + thxb, ytb, tzb),
            (cx + thxf, ytf, tzf),
            (cx - thxf, ytf, tzf),
            uv_top=uv_top,
            uv_front=uv_front,
            uv_side=uv_side,
            uv_back=uv_back,
            uv_bottom=uv_bottom,
        )

    def add_beveled_box(
        self,
        cx: float,
        cy: float,
        cz: float,
        sx: float,
        sy: float,
        sz: float,
        bevel: float = 0.015,
        bevel_y: float | None = None,
        bevel_bottom: bool = True,
        uv_top: UVQuad | None = None,
        uv_front: UVQuad | None = None,
        uv_side: UVQuad | None = None,
        uv_back: UVQuad | None = None,
        uv_bottom: UVQuad | None = None,
    ) -> None:
        """Chamfered low-poly box with exact outer AABB sx x sy x sz and crisp bevel highlights."""
        bx = min(bevel, sx * 0.35)
        bz = min(bevel, sz * 0.35)
        by = min(bevel if bevel_y is None else bevel_y, sy * 0.35)

        hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
        x0, x1 = cx - hx, cx + hx
        ix0, ix1 = x0 + bx, x1 - bx
        z0, z1 = cz - hz, cz + hz
        iz0, iz1 = z0 + bz, z1 - bz
        y0, y1 = cy - hy, cy + hy
        y_hi = y1 - by
        y_lo = y0 + by if bevel_bottom else y0

        full = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        t_uv = uv_top or full
        f_uv = uv_front or full
        s_uv = uv_side or full
        b_uv = uv_back or s_uv
        bot_uv = uv_bottom or s_uv

        # Inset top cap (+Y)
        self.add_quad((ix0, y1, iz1), (ix1, y1, iz1), (ix1, y1, iz0), (ix0, y1, iz0), *t_uv)
        # 4 sloped top chamfer faces
        self.add_quad((x0, y_hi, z1), (x1, y_hi, z1), (ix1, y1, iz1), (ix0, y1, iz1), *f_uv)
        self.add_quad((x1, y_hi, z0), (x0, y_hi, z0), (ix0, y1, iz0), (ix1, y1, iz0), *b_uv)
        self.add_quad((x0, y_hi, z0), (x0, y_hi, z1), (ix0, y1, iz1), (ix0, y1, iz0), *s_uv)
        self.add_quad((x1, y_hi, z1), (x1, y_hi, z0), (ix1, y1, iz0), (ix1, y1, iz1), *s_uv)

        # 4 vertical main perimeter faces
        self.add_quad((x0, y_lo, z1), (x1, y_lo, z1), (x1, y_hi, z1), (x0, y_hi, z1), *f_uv)
        self.add_quad((x1, y_lo, z0), (x0, y_lo, z0), (x0, y_hi, z0), (x1, y_hi, z0), *b_uv)
        self.add_quad((x0, y_lo, z0), (x0, y_lo, z1), (x0, y_hi, z1), (x0, y_hi, z0), *s_uv)
        self.add_quad((x1, y_lo, z1), (x1, y_lo, z0), (x1, y_hi, z0), (x1, y_hi, z1), *s_uv)

        if bevel_bottom:
            # 4 sloped bottom chamfer faces
            self.add_quad((ix0, y0, iz1), (ix1, y0, iz1), (x1, y_lo, z1), (x0, y_lo, z1), *f_uv)
            self.add_quad((ix1, y0, iz0), (ix0, y0, iz0), (x0, y_lo, z0), (x1, y_lo, z0), *b_uv)
            self.add_quad((ix0, y0, iz0), (ix0, y0, iz1), (x0, y_lo, z1), (x0, y_lo, z0), *s_uv)
            self.add_quad((ix1, y0, iz1), (ix1, y0, iz0), (x1, y_lo, z0), (x1, y_lo, z1), *s_uv)
            # Inset bottom cap (-Y)
            self.add_quad((ix0, y0, iz0), (ix1, y0, iz0), (ix1, y0, iz1), (ix0, y0, iz1), *bot_uv)
        else:
            self.add_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), *bot_uv)

    def add_lathe(
        self,
        cx: float,
        cz: float,
        profile: List[Tuple[float, ...]],
        segments: int = 12,
        wrap_uv_x: Tuple[float, float] = (0.0, 1.0),
        wrap_uv_y: Tuple[float, float] = (1.0, 0.0),
        cap_bottom: bool = True,
        cap_top: bool = True,
        cap_uv_center: Vec2 = (0.5, 0.5),
        cap_uv_scale: float = 0.18,
        cap_top_uv_center: Vec2 | None = None,
        cap_top_uv_scale: float | None = None,
    ) -> None:
        """Multi-ring revolved solid from [(y, r), ...] or [(y, r, v), ...] with outward normals."""
        pts: List[Tuple[float, float, float]] = []
        if len(profile[0]) == 3:
            pts = [(float(p[0]), float(p[1]), float(p[2])) for p in profile]
        else:
            arc = [0.0]
            for k in range(1, len(profile)):
                dy = profile[k][0] - profile[k - 1][0]
                dr = profile[k][1] - profile[k - 1][1]
                arc.append(arc[-1] + math.hypot(dy, dr))
            total = max(arc[-1], 1e-6)
            v0, v1 = wrap_uv_y
            for k, (y, r) in enumerate(profile):
                t = arc[k] / total
                pts.append((float(y), float(r), v0 + t * (v1 - v0)))

        ux0, ux1 = wrap_uv_x
        for k in range(len(pts) - 1):
            y0, r0, v0 = pts[k]
            y1, r1, v1 = pts[k + 1]
            if abs(y1 - y0) < 1e-7 and abs(r1 - r0) < 1e-7:
                continue
            for i in range(segments):
                a0 = (i / segments) * math.tau
                a1 = ((i + 1) / segments) * math.tau
                u0 = ux0 + (i / segments) * (ux1 - ux0)
                u1 = ux0 + ((i + 1) / segments) * (ux1 - ux0)
                ca0, sa0 = math.cos(a0), math.sin(a0)
                ca1, sa1 = math.cos(a1), math.sin(a1)

                bx0, bz0 = cx + ca0 * r0, cz + sa0 * r0
                bx1, bz1 = cx + ca1 * r0, cz + sa1 * r0
                tx0, tz0 = cx + ca0 * r1, cz + sa0 * r1
                tx1, tz1 = cx + ca1 * r1, cz + sa1 * r1

                if r0 < 1e-6 and r1 >= 1e-6:
                    self.add_tri((cx, y0, cz), (tx0, y1, tz0), (tx1, y1, tz1), ((u0 + u1) * 0.5, v0), (u0, v1), (u1, v1))
                elif r1 < 1e-6 and r0 >= 1e-6:
                    self.add_tri((bx1, y0, bz1), (bx0, y0, bz0), (cx, y1, cz), (u1, v0), (u0, v0), ((u0 + u1) * 0.5, v1))
                elif r0 >= 1e-6 and r1 >= 1e-6:
                    self.add_quad(
                        (bx1, y0, bz1),
                        (bx0, y0, bz0),
                        (tx0, y1, tz0),
                        (tx1, y1, tz1),
                        (u1, v0),
                        (u0, v0),
                        (u0, v1),
                        (u1, v1),
                    )

        b_cu, b_cv = cap_uv_center
        t_cu, t_cv = cap_top_uv_center or cap_uv_center
        t_scale = cap_uv_scale if cap_top_uv_scale is None else cap_top_uv_scale

        if cap_bottom and pts[0][1] >= 1e-6:
            y0, r0, _ = pts[0]
            for i in range(segments):
                a0 = (i / segments) * math.tau
                a1 = ((i + 1) / segments) * math.tau
                self.add_tri(
                    (cx, y0, cz),
                    (cx + math.cos(a0) * r0, y0, cz + math.sin(a0) * r0),
                    (cx + math.cos(a1) * r0, y0, cz + math.sin(a1) * r0),
                    (b_cu, b_cv),
                    (b_cu + math.cos(a0) * cap_uv_scale, b_cv + math.sin(a0) * cap_uv_scale),
                    (b_cu + math.cos(a1) * cap_uv_scale, b_cv + math.sin(a1) * cap_uv_scale),
                )

        if cap_top and pts[-1][1] >= 1e-6:
            y1, r1, _ = pts[-1]
            for i in range(segments):
                a0 = (i / segments) * math.tau
                a1 = ((i + 1) / segments) * math.tau
                self.add_tri(
                    (cx, y1, cz),
                    (cx + math.cos(a1) * r1, y1, cz + math.sin(a1) * r1),
                    (cx + math.cos(a0) * r1, y1, cz + math.sin(a0) * r1),
                    (t_cu, t_cv),
                    (t_cu + math.cos(a1) * t_scale, t_cv + math.sin(a1) * t_scale),
                    (t_cu + math.cos(a0) * t_scale, t_cv + math.sin(a0) * t_scale),
                )

    def add_curved_strip(
        self,
        pts: List[Vec3],
        width: float,
        thickness: float,
        up_hint: Vec3 = (0.0, 0.0, 1.0),
        uv: UVQuad | None = None,
        closed_caps: bool = True,
    ) -> None:
        """Sweeps a rectangular tube/strip (width x thickness) along a 3D polyline."""
        if len(pts) < 2:
            return
        quad = uv or ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
        hw, ht = width * 0.5, thickness * 0.5
        rings: List[Tuple[Vec3, Vec3, Vec3, Vec3]] = []

        for i, p in enumerate(pts):
            if i == 0:
                t = self._norm(self._sub(pts[1], pts[0]))
            elif i == len(pts) - 1:
                t = self._norm(self._sub(pts[-1], pts[-2]))
            else:
                t1 = self._norm(self._sub(pts[i], pts[i - 1]))
                t2 = self._norm(self._sub(pts[i + 1], pts[i]))
                t = self._norm((t1[0] + t2[0], t1[1] + t2[1], t1[2] + t2[2]))
                if math.sqrt(t[0] * t[0] + t[1] * t[1] + t[2] * t[2]) < 1e-4:
                    t = t2

            s = self._cross(up_hint, t)
            if math.sqrt(s[0] * s[0] + s[1] * s[1] + s[2] * s[2]) < 1e-5:
                alt = (1.0, 0.0, 0.0) if abs(t[0]) < 0.8 else (0.0, 1.0, 0.0)
                s = self._cross(alt, t)
            s = self._norm(s)
            n = self._norm(self._cross(t, s))

            def pt(su: float, nu: float) -> Vec3:
                return (
                    p[0] + s[0] * su + n[0] * nu,
                    p[1] + s[1] * su + n[1] * nu,
                    p[2] + s[2] * su + n[2] * nu,
                )

            rings.append((pt(hw, ht), pt(-hw, ht), pt(-hw, -ht), pt(hw, -ht)))

        for i in range(len(rings) - 1):
            a = rings[i]
            b = rings[i + 1]
            for k in range(4):
                kn = (k + 1) % 4
                self.add_quad(a[k], a[kn], b[kn], b[k], *quad)

        if closed_caps:
            r0 = rings[0]
            rn = rings[-1]
            self.add_quad(r0[0], r0[3], r0[2], r0[1], *quad)
            self.add_quad(rn[0], rn[1], rn[2], rn[3], *quad)

    def add_arched_frond(
        self,
        angle: float,
        stations: List[Tuple[float, float, float, float]],
        thickness: float = 0.014,
        uv_bounds: Tuple[float, float, float, float] = (0.03, 0.03, 0.65, 0.47),
        cx: float = 0.0,
        cz: float = 0.0,
    ) -> None:
        """Multi-segment arched, creased 3D diamond leaf frond.

        `stations`: list of (r, y_edge, y_ridge_lift, half_w) from stem base (half_w=0)
        through 1+ wide mid stations to pointed tip (half_w=0).
        """
        ca, sa = math.cos(angle), math.sin(angle)
        u0, v0, u1, v1 = uv_bounds
        um = (u0 + u1) * 0.5
        n_st = len(stations)

        def to_world(r: float, y: float, lat: float) -> Vec3:
            # Local forward F=(ca, 0, sa), local right R=(-sa, 0, ca)
            return (cx + ca * r - sa * lat, y, cz + sa * r + ca * lat)

        def uv_at(idx: int, side: int) -> Vec2:
            # v1 = base, v0 = tip; side: -1 left, 0 center, +1 right
            t = idx / max(n_st - 1, 1)
            v = v1 + t * (v0 - v1)
            u = u0 if side < 0 else (u1 if side > 0 else um)
            return (u, v)

        ht = thickness * 0.5
        for i in range(n_st - 1):
            r_a, ye_a, lift_a, w_a = stations[i]
            r_b, ye_b, lift_b, w_b = stations[i + 1]

            if w_a < 1e-6 and w_b > 1e-6:
                # Base point to first wide ring
                p_base = to_world(r_a, ye_a, 0.0)
                p_r = to_world(r_b, ye_b, w_b)
                p_l = to_world(r_b, ye_b, -w_b)
                p_mt = to_world(r_b, ye_b + lift_b + ht, 0.0)
                p_mb = to_world(r_b, ye_b + lift_b - ht, 0.0)

                ub, ur, ul, uc = uv_at(i, 0), uv_at(i + 1, 1), uv_at(i + 1, -1), uv_at(i + 1, 0)
                self.add_tri(p_base, p_r, p_mt, ub, ur, uc)
                self.add_tri(p_l, p_base, p_mt, ul, ub, uc)
                self.add_tri(p_base, p_mb, p_r, ub, uc, ur)
                self.add_tri(p_l, p_mb, p_base, ul, uc, ub)
            elif w_a > 1e-6 and w_b < 1e-6:
                # Last wide ring to pointed tip
                p_r = to_world(r_a, ye_a, w_a)
                p_l = to_world(r_a, ye_a, -w_a)
                p_mt = to_world(r_a, ye_a + lift_a + ht, 0.0)
                p_mb = to_world(r_a, ye_a + lift_a - ht, 0.0)
                p_tip = to_world(r_b, ye_b, 0.0)

                ur, ul, uc, ut = uv_at(i, 1), uv_at(i, -1), uv_at(i, 0), uv_at(i + 1, 0)
                self.add_tri(p_r, p_tip, p_mt, ur, ut, uc)
                self.add_tri(p_tip, p_l, p_mt, ut, ul, uc)
                self.add_tri(p_r, p_mb, p_tip, ur, uc, ut)
                self.add_tri(p_tip, p_mb, p_l, ut, uc, ul)
            elif w_a > 1e-6 and w_b > 1e-6:
                # Mid quad strip on both left & right halves, top & bottom
                ra_p, la_p = to_world(r_a, ye_a, w_a), to_world(r_a, ye_a, -w_a)
                rb_p, lb_p = to_world(r_b, ye_b, w_b), to_world(r_b, ye_b, -w_b)
                mta = to_world(r_a, ye_a + lift_a + ht, 0.0)
                mtb = to_world(r_b, ye_b + lift_b + ht, 0.0)
                mba = to_world(r_a, ye_a + lift_a - ht, 0.0)
                mbb = to_world(r_b, ye_b + lift_b - ht, 0.0)

                ura, ula, uca = uv_at(i, 1), uv_at(i, -1), uv_at(i, 0)
                urb, ulb, ucb = uv_at(i + 1, 1), uv_at(i + 1, -1), uv_at(i + 1, 0)
                # Top faces (+Y)
                self.add_quad(ra_p, rb_p, mtb, mta, ura, urb, ucb, uca)
                self.add_quad(mta, mtb, lb_p, la_p, uca, ucb, ulb, ula)
                # Bottom faces (-Y)
                self.add_quad(mba, mbb, rb_p, ra_p, uca, ucb, urb, ura)
                self.add_quad(la_p, lb_p, mbb, mba, ula, ulb, ucb, uca)

    def add_octagonal_basin(
        self,
        cx: float,
        cy_bot: float,
        cz: float,
        r_outer: float,
        r_inner: float,
        h_wall: float,
        bevel: float = 0.05,
        segments: int = 8,
        water_y: float | None = None,
        stone_uv_x: Tuple[float, float] = (0.03, 0.47),
        stone_uv_y: Tuple[float, float] = (0.47, 0.03),
        frieze_uv_x: Tuple[float, float] = (0.52, 0.98),
        frieze_uv_y: Tuple[float, float] = (0.48, 0.02),
        water_uv_center: Vec2 = (0.25, 0.75),
        water_uv_scale: float = 0.20,
    ) -> None:
        """Hollow 8-sided stone fountain basin with frieze wall, beveled ledge & optional water pool."""
        y_top = cy_bot + h_wall
        y_plinth = cy_bot + h_wall * 0.22
        y_ledge_lo = y_top - bevel * 1.4
        y_floor = cy_bot + h_wall * 0.24
        stone_cap = ((stone_uv_x[0] + stone_uv_x[1]) * 0.5, (stone_uv_y[0] + stone_uv_y[1]) * 0.5)

        # Lower outer stone plinth + bottom cap
        self.add_lathe(
            cx,
            cz,
            [(cy_bot, r_outer * 0.97), (y_plinth, r_outer * 0.97)],
            segments=segments,
            wrap_uv_x=stone_uv_x,
            wrap_uv_y=stone_uv_y,
            cap_bottom=True,
            cap_top=False,
            cap_uv_center=stone_cap,
            cap_uv_scale=0.16,
        )
        # Decorative glazed tile frieze wall band around outer perimeter
        self.add_lathe(
            cx,
            cz,
            [(y_plinth, r_outer * 0.955), (y_ledge_lo, r_outer * 0.955)],
            segments=segments,
            wrap_uv_x=frieze_uv_x,
            wrap_uv_y=frieze_uv_y,
            cap_bottom=False,
            cap_top=False,
        )
        # Beveled projecting stone sitting rim ledge -> rolling down inside to basin floor
        self.add_lathe(
            cx,
            cz,
            [
                (y_ledge_lo, r_outer * 0.955),
                (y_ledge_lo + bevel * 0.35, r_outer),
                (y_top - bevel * 0.45, r_outer),
                (y_top, r_outer - bevel * 0.55),
                (y_top, r_inner + bevel * 0.45),
                (y_top - bevel * 0.45, r_inner),
                (y_floor, r_inner),
            ],
            segments=segments,
            wrap_uv_x=stone_uv_x,
            wrap_uv_y=stone_uv_y,
            cap_bottom=False,
            cap_top=True,
            cap_top_uv_center=stone_cap,
            cap_top_uv_scale=0.16,
        )
        # Depressed turquoise water surface disc inside basin
        if water_y is not None:
            wcu, wcv = water_uv_center
            wr = r_inner + 0.005
            for i in range(segments):
                a0 = (i / segments) * math.tau
                a1 = ((i + 1) / segments) * math.tau
                self.add_tri(
                    (cx, water_y, cz),
                    (cx + math.cos(a1) * wr, water_y, cz + math.sin(a1) * wr),
                    (cx + math.cos(a0) * wr, water_y, cz + math.sin(a0) * wr),
                    (wcu, wcv),
                    (wcu + math.cos(a1) * water_uv_scale, wcv + math.sin(a1) * water_uv_scale),
                    (wcu + math.cos(a0) * water_uv_scale, wcv + math.sin(a0) * water_uv_scale),
                )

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
    # Exact 0.074 x 0.012 x 0.074m (r=0.037, Y: -0.006..+0.006) with clean beveled coin rim
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.0060, 0.0355, 0.96),
            (-0.0046, 0.0370, 0.84),
            (0.0046, 0.0370, 0.16),
            (0.0060, 0.0355, 0.04),
        ],
        segments=12,
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.5, 0.5),
        cap_uv_scale=0.48,
    )
    return m


def build_arcade_token() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.080 x 0.013 x 0.080m (r=0.040, Y: -0.0065..+0.0065) with clean beveled token rim
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.0065, 0.0384, 0.96),
            (-0.0050, 0.0400, 0.84),
            (0.0050, 0.0400, 0.16),
            (0.0065, 0.0384, 0.04),
        ],
        segments=12,
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.5, 0.5),
        cap_uv_scale=0.48,
    )
    return m


def build_battery_pack() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.050 x 0.095 x 0.050m (r=0.025, Y: -0.0475..+0.0475)
    # Main cylindrical body (h=0.084, Y: -0.0475..+0.0365) with crimped end bevels
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.0475, 0.0235, 0.99),
            (-0.0445, 0.0250, 0.95),
            (0.0335, 0.0250, 0.06),
            (0.0365, 0.0230, 0.02),
        ],
        segments=12,
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.5, 0.5),
        cap_uv_scale=0.16,
    )
    # Positive terminal nub (h=0.011, r=0.0125, Y: +0.0365..+0.0475)
    m.add_cylinder(0.0, 0.0420, 0.0, 0.0125, 0.0125, 0.011, segments=8, cap_uv_scale=0.10, wrap_uv_y=(0.10, 0.02))
    return m


def build_sticky_note() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.105 x 0.012 x 0.105m (Y: -0.006..+0.006): crisp beveled pad + subtly curled top leaf
    side_uv = uv_rect(0.04, 0.86, 0.96, 0.96)
    full_uv = ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))
    # Main beveled sticky note pad stack (Y: -0.006..+0.0032)
    m.add_beveled_box(
        0.0,
        -0.0014,
        0.0,
        0.105,
        0.0092,
        0.105,
        bevel=0.0016,
        bevel_bottom=False,
        uv_top=full_uv,
        uv_front=side_uv,
        uv_side=side_uv,
        uv_back=side_uv,
        uv_bottom=side_uv,
    )
    # Gently lifted/curled top note leaf rising cleanly from glued -Z edge to exact Y=+0.006 at +Z front
    hx, hz = 0.0525, 0.0525
    m.add_hex(
        (-hx, 0.0028, -hz),
        (hx, 0.0028, -hz),
        (hx, 0.0044, hz),
        (-hx, 0.0044, hz),
        (-hx, 0.0040, -hz),
        (hx, 0.0040, -hz),
        (hx, 0.0060, hz),
        (-hx, 0.0060, hz),
        uv_top=full_uv,
        uv_front=side_uv,
        uv_side=side_uv,
        uv_back=side_uv,
        uv_bottom=side_uv,
    )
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
    # X: -0.055..+0.094, Y: -0.0625..+0.0625, Z: -0.055..+0.055; texture: prop_coffee_mug.png
    ceramic_uv = uv_rect(0.04, 0.16, 0.14, 0.26)
    # Lathe-turned tapered ceramic cup with rounded rim lip and recessed coffee well
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.0625, 0.046, 0.99),
            (-0.0560, 0.052, 0.94),
            (0.0560, 0.055, 0.06),
            (0.0625, 0.054, 0.02),
            (0.0625, 0.049, 0.02),
            (0.0420, 0.046, 0.56),
        ],
        segments=12,
        cap_uv_center=(0.08, 0.20),
        cap_uv_scale=0.05,
        cap_top_uv_center=(0.50, 0.58),
        cap_top_uv_scale=0.04,
    )
    # Curved 6-point sculpted C-handle reaching exact X=+0.094
    m.add_curved_strip(
        [
            (0.048, 0.038, 0.0),
            (0.078, 0.032, 0.0),
            (0.089, 0.015, 0.0),
            (0.089, -0.015, 0.0),
            (0.078, -0.032, 0.0),
            (0.048, -0.038, 0.0),
        ],
        width=0.010,
        thickness=0.018,
        up_hint=(0.0, 0.0, 1.0),
        uv=ceramic_uv,
    )
    return m


def build_mouse_ball() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.090 x 0.045 x 0.140m (Y: -0.0225..+0.0225); texture: prop_mouse_ball.png
    body_uv = uv_rect(0.08, 0.50, 0.92, 0.92)
    lbtn_uv = uv_rect(0.06, 0.06, 0.46, 0.40)
    rbtn_uv = uv_rect(0.54, 0.06, 0.94, 0.40)
    cord_uv = uv_rect(0.46, 0.04, 0.54, 0.12)

    # Beveled contoured lower mouse chassis (Z: -0.070..+0.065)
    m.add_beveled_box(0.0, -0.0135, -0.0025, 0.090, 0.018, 0.135, bevel=0.006, uv_top=body_uv, uv_front=body_uv, uv_side=body_uv)
    # Sculpted ergonomic sloped palm dome (peaks Y=+0.0225 toward rear-mid)
    m.add_sloped_prism(
        0.0,
        -0.006,
        -0.028,
        0.084,
        0.082,
        0.0285,
        0.0210,
        0.076,
        top_z_back=-0.056,
        top_z_front=0.008,
        top_sx_back=0.064,
        top_sx_front=0.072,
        uv_top=body_uv,
        uv_front=body_uv,
        uv_side=body_uv,
    )
    # Split left & right sculpted push-buttons on front (+Z) with crisp center gap
    m.add_sloped_prism(
        -0.0205,
        -0.006,
        0.036,
        0.038,
        0.035,
        0.020,
        0.010,
        0.054,
        top_sx_back=0.034,
        top_sx_front=0.030,
        uv_top=lbtn_uv,
        uv_front=lbtn_uv,
        uv_side=body_uv,
    )
    m.add_sloped_prism(
        0.0205,
        -0.006,
        0.036,
        0.038,
        0.035,
        0.020,
        0.010,
        0.054,
        top_sx_back=0.034,
        top_sx_front=0.030,
        uv_top=rbtn_uv,
        uv_front=rbtn_uv,
        uv_side=body_uv,
    )
    # Front strain-relief cord nub reaching exact Z=+0.070
    m.add_box(0.0, -0.014, 0.066, 0.014, 0.010, 0.008, uv_top=cord_uv, uv_front=cord_uv, uv_side=cord_uv)
    return m


def build_stapler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.060 x 0.070 x 0.180m (Y: -0.035..+0.035); texture: prop_stapler.png
    red_uv = uv_rect(0.10, 0.06, 0.90, 0.54)
    red_hi_uv = uv_rect(0.12, 0.12, 0.88, 0.25)
    metal_uv = uv_rect(0.08, 0.60, 0.92, 0.68)
    dark_uv = uv_rect(0.08, 0.72, 0.92, 0.96)

    # Beveled dark rubber base pad (Y: -0.035..-0.020, full 0.060 x 0.180)
    m.add_beveled_box(0.0, -0.0275, 0.0, 0.060, 0.015, 0.180, bevel=0.004, uv_top=dark_uv, uv_front=dark_uv, uv_side=dark_uv)
    # Metallic staple anvil plate on front of base
    m.add_box(0.0, -0.0175, 0.052, 0.044, 0.005, 0.052, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    # Rear hinge housing
    m.add_beveled_box(0.0, -0.004, -0.068, 0.052, 0.034, 0.040, bevel=0.005, uv_top=dark_uv, uv_front=dark_uv, uv_side=dark_uv)
    # Sloped red upper stapler lever arm
    m.add_sloped_prism(
        0.0,
        -0.004,
        0.002,
        0.054,
        0.056,
        0.022,
        0.035,
        0.166,
        top_sx_back=0.048,
        top_sx_front=0.050,
        uv_top=red_uv,
        uv_front=red_uv,
        uv_side=red_uv,
    )
    # Sculpted curved finger-rest pad on front-top reaching exact Y=+0.035
    m.add_beveled_box(0.0, 0.030, 0.048, 0.052, 0.010, 0.068, bevel=0.004, uv_top=red_hi_uv, uv_front=red_uv, uv_side=red_uv)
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
    # 0.110 x 0.165 x 0.110m (Y: -0.0825..+0.0825); texture: prop_soda_can_90s.png
    tab_uv = uv_rect(0.04, 0.02, 0.14, 0.08)
    # Lathe-turned can with bottom chime bevel, straight label wall, tapered aluminum shoulder & recessed lid
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.0825, 0.044, 0.98),
            (-0.0740, 0.055, 0.92),
            (0.0580, 0.055, 0.10),
            (0.0760, 0.044, 0.04),
            (0.0825, 0.046, 0.02),
            (0.0825, 0.042, 0.02),
            (0.0770, 0.041, 0.05),
        ],
        segments=12,
        cap_uv_center=(0.50, 0.05),
        cap_uv_scale=0.05,
        cap_top_uv_center=(0.50, 0.05),
        cap_top_uv_scale=0.05,
    )
    # Sculpted aluminum pull-tab bump inside recessed top
    m.add_box(0.0, 0.0795, 0.010, 0.016, 0.004, 0.026, uv_top=tab_uv, uv_front=tab_uv, uv_side=tab_uv)
    return m


def build_ramen_cup() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.150 x 0.160 x 0.150m (Y: -0.080..+0.080); texture: prop_ramen_cup.png
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.080, 0.051, 0.98),
            (-0.072, 0.055, 0.92),
            (0.064, 0.072, 0.10),
            (0.070, 0.075, 0.06),
            (0.078, 0.075, 0.03),
            (0.080, 0.071, 0.02),
        ],
        segments=12,
        cap_uv_center=(0.50, 0.50),
        cap_uv_scale=0.14,
        cap_top_uv_center=(0.50, 0.06),
        cap_top_uv_scale=0.05,
    )
    return m


def build_vhs_tape() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    side_uv = uv_rect(0.02, 0.02, 0.14, 0.98)
    m.add_box(0.0, 0.0, 0.0, 0.14, 0.038, 0.24, uv_side=side_uv, uv_front=side_uv)
    return m


def build_sneaker() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.140 x 0.150 x 0.300m (Y: -0.075..+0.075); texture: prop_sneaker_90s.png
    sole_uv = uv_rect(0.04, 0.78, 0.96, 0.98)
    upper_uv = uv_rect(0.04, 0.06, 0.96, 0.72)
    collar_uv = uv_rect(0.10, 0.04, 0.90, 0.34)

    # Contoured midsole & heel sole (Z: -0.150..+0.060, Y: -0.075..-0.037)
    m.add_beveled_box(0.0, -0.056, -0.045, 0.140, 0.038, 0.210, bevel=0.008, uv_top=sole_uv, uv_front=sole_uv, uv_side=sole_uv)
    # Gently upturned toe-spring forefoot sole (Z: +0.055..+0.150)
    m.add_sloped_prism(
        0.0,
        -0.072,
        0.1025,
        0.138,
        0.102,
        0.035,
        0.034,
        0.095,
        top_sx_back=0.134,
        top_sx_front=0.096,
        uv_top=sole_uv,
        uv_front=sole_uv,
        uv_side=sole_uv,
    )
    # Rounded sloped rubber toe-cap & vamp (Z: +0.020..+0.148)
    m.add_sloped_prism(
        0.0,
        -0.040,
        0.084,
        0.132,
        0.096,
        0.062,
        0.026,
        0.128,
        top_sx_back=0.112,
        top_sx_front=0.074,
        uv_top=upper_uv,
        uv_front=upper_uv,
        uv_side=upper_uv,
    )
    # Sculpted midfoot body & angled lace-ridge tongue (Z: -0.085..+0.030)
    m.add_sloped_prism(
        0.0,
        -0.039,
        -0.0275,
        0.130,
        0.132,
        0.086,
        0.064,
        0.115,
        top_sx_back=0.112,
        top_sx_front=0.112,
        uv_top=upper_uv,
        uv_front=upper_uv,
        uv_side=upper_uv,
    )
    # Raised central tongue & lace ridge
    m.add_sloped_prism(
        0.0,
        0.022,
        -0.015,
        0.072,
        0.068,
        0.042,
        0.014,
        0.075,
        top_sx_back=0.060,
        top_sx_front=0.058,
        uv_top=collar_uv,
        uv_front=collar_uv,
        uv_side=collar_uv,
    )
    # Scooped U-shaped padded high-top ankle collar + heel tab reaching exact Y=+0.075
    m.add_beveled_box(-0.046, 0.025, -0.092, 0.032, 0.082, 0.106, bevel=0.008, uv_top=collar_uv, uv_front=upper_uv, uv_side=upper_uv)
    m.add_beveled_box(0.046, 0.025, -0.092, 0.032, 0.082, 0.106, bevel=0.008, uv_top=collar_uv, uv_front=upper_uv, uv_side=upper_uv)
    m.add_beveled_box(0.0, 0.029, -0.130, 0.124, 0.092, 0.034, bevel=0.009, uv_top=collar_uv, uv_front=collar_uv, uv_side=upper_uv)
    return m


def build_keyboard_90s() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.440 x 0.045 x 0.180m (Y: -0.0225..+0.0225); texture: prop_keyboard.png
    side_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    qwerty_uv = uv_rect(0.06, 0.14, 0.72, 0.92)
    numpad_uv = uv_rect(0.72, 0.14, 0.96, 0.92)
    fkey_uv = uv_rect(0.08, 0.04, 0.92, 0.16)

    # Proper sloped 90s wedge chassis (taller at back -Z, low wrist rest at front +Z)
    m.add_sloped_prism(
        0.0,
        -0.0225,
        0.0,
        0.440,
        0.440,
        0.035,
        0.017,
        0.180,
        top_sx_back=0.428,
        top_sx_front=0.428,
        uv_top=side_uv,
        uv_front=side_uv,
        uv_side=side_uv,
    )
    # Sculpted raised key-bank islands (F-row, QWERTY deck, numpad) reaching exact Y=+0.0225
    m.add_sloped_prism(
        0.0,
        0.008,
        -0.064,
        0.404,
        0.404,
        0.0145,
        0.012,
        0.028,
        top_sx_back=0.396,
        top_sx_front=0.396,
        uv_top=fkey_uv,
        uv_front=side_uv,
        uv_side=side_uv,
    )
    m.add_sloped_prism(
        -0.056,
        -0.003,
        0.012,
        0.292,
        0.292,
        0.020,
        0.011,
        0.104,
        top_sx_back=0.282,
        top_sx_front=0.282,
        uv_top=qwerty_uv,
        uv_front=side_uv,
        uv_side=side_uv,
    )
    m.add_sloped_prism(
        0.152,
        -0.003,
        0.012,
        0.098,
        0.098,
        0.020,
        0.011,
        0.104,
        top_sx_back=0.090,
        top_sx_front=0.090,
        uv_top=numpad_uv,
        uv_front=side_uv,
        uv_side=side_uv,
    )
    return m


def build_textbook() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    pages_uv = uv_rect(0.85, 0.85, 0.98, 0.98)
    # 0.26 x 0.085 x 0.34m (pages block + protruding beveled hard covers)
    m.add_box(0.0, 0.0, 0.0, 0.244, 0.061, 0.324, uv_side=pages_uv, uv_front=pages_uv)
    m.add_beveled_box(0.0, 0.0365, 0.0, 0.26, 0.012, 0.34, bevel=0.003, uv_side=pages_uv, uv_front=pages_uv)
    m.add_beveled_box(0.0, -0.0365, 0.0, 0.26, 0.012, 0.34, bevel=0.003, uv_side=pages_uv, uv_front=pages_uv)
    return m


def build_cardboard_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.500 x 0.440 x 0.500m (Y: -0.220..+0.220); texture: prop_cardboard_box.png
    tape_uv = uv_rect(0.41, 0.02, 0.59, 0.98)
    flap_l_uv = uv_rect(0.02, 0.02, 0.45, 0.98)
    flap_r_uv = uv_rect(0.55, 0.02, 0.98, 0.98)

    # Slightly beveled corrugated carton body (Y: -0.220..+0.198)
    m.add_beveled_box(0.0, -0.011, 0.0, 0.500, 0.418, 0.500, bevel=0.014)
    # Twin cinched top flaps meeting at center seam
    m.add_beveled_box(-0.123, 0.205, 0.0, 0.238, 0.014, 0.480, bevel=0.005, bevel_bottom=False, uv_top=flap_l_uv, uv_front=flap_l_uv, uv_side=flap_l_uv)
    m.add_beveled_box(0.123, 0.205, 0.0, 0.238, 0.014, 0.480, bevel=0.005, bevel_bottom=False, uv_top=flap_r_uv, uv_front=flap_r_uv, uv_side=flap_r_uv)
    # Central raised packing-tape seam ridge reaching exact Y=+0.220
    m.add_box(0.0, 0.214, 0.0, 0.090, 0.012, 0.486, uv_top=tape_uv, uv_front=tape_uv, uv_side=tape_uv)
    return m


# =============================================================================
# TIER 3 — APPLIANCES & OFFICE GEAR
# =============================================================================


def build_playdebt_console() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.360 x 0.085 x 0.280m (Y: -0.0425..+0.0425); texture: prop_console_plastic.png
    side_uv = uv_rect(0.05, 0.05, 0.20, 0.20)
    btn_uv = uv_rect(0.24, 0.24, 0.42, 0.42)

    # Beveled retro grey PS1 console chassis (Y: -0.0425..+0.0235)
    m.add_beveled_box(0.0, -0.0095, 0.0, 0.360, 0.066, 0.280, bevel=0.010, uv_side=side_uv, uv_front=side_uv)
    # Lathe-turned beveled circular CD lid reaching exact Y=+0.0425
    m.add_lathe(
        0.0,
        0.0,
        [(0.0235, 0.108, 0.32), (0.0365, 0.104, 0.18), (0.0425, 0.095, 0.08)],
        segments=12,
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.50, 0.50),
        cap_top_uv_scale=0.30,
    )
    # Twin sculpted round POWER / OPEN buttons flanking CD lid
    for bx in (-0.135, 0.135):
        m.add_cylinder(bx, 0.026, 0.055, 0.023, 0.020, 0.012, segments=8, cap_uv_center=(0.33, 0.33), cap_uv_scale=0.08)
    # Twin front controller port bays on +Z
    for px in (-0.088, 0.088):
        m.add_box(px, -0.014, 0.134, 0.072, 0.024, 0.012, uv_top=btn_uv, uv_front=btn_uv, uv_side=side_uv)
    return m


def build_pizza_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    cardboard_uv = uv_rect(0.02, 0.02, 0.12, 0.12)
    # 0.46 x 0.075 x 0.46m (tray + beveled hero printed lid)
    m.add_box(0.0, -0.0095, 0.0, 0.444, 0.056, 0.444, uv_top=cardboard_uv, uv_front=cardboard_uv, uv_side=cardboard_uv)
    m.add_beveled_box(0.0, 0.028, 0.0, 0.46, 0.019, 0.46, bevel=0.005, bevel_bottom=False, uv_front=cardboard_uv, uv_side=cardboard_uv)
    return m


def build_crt_monitor() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.480 x 0.460 x 0.460m (Y: -0.230..+0.230); texture: prop_crt_monitor.png
    beige_uv = uv_rect(0.03, 0.03, 0.11, 0.11)
    screen_uv = uv_rect(0.12, 0.12, 0.87, 0.76)

    # Beveled front monitor bezel casing (Z: +0.030..+0.214, Y: -0.130..+0.230)
    m.add_beveled_box(0.0, 0.050, 0.122, 0.480, 0.360, 0.184, bevel=0.018, uv_top=beige_uv, uv_side=beige_uv)
    # Gently bowed convex CRT glass face reaching exact Z=+0.230
    m.add_beveled_box(0.0, 0.062, 0.218, 0.384, 0.264, 0.024, bevel=0.008, uv_top=beige_uv, uv_front=screen_uv, uv_side=beige_uv)
    # Tapered rear cathode-ray tube housing reaching exact Z=-0.230
    m.add_tapered_frustum(0.0, 0.050, -0.100, 0.430, 0.320, 0.230, 0.195, 0.260, uv_front=beige_uv, uv_side=beige_uv)
    # Lathe-turned tilt/swivel neck column
    m.add_lathe(
        0.0,
        0.02,
        [(-0.190, 0.105, 0.10), (-0.160, 0.072, 0.06), (-0.128, 0.092, 0.03)],
        segments=8,
        wrap_uv_x=(0.03, 0.11),
        cap_uv_center=(0.07, 0.07),
        cap_uv_scale=0.03,
    )
    # Beveled pedestal base resting at exact Y=-0.230
    m.add_beveled_box(0.0, -0.210, 0.02, 0.340, 0.040, 0.300, bevel=0.010, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    return m


def build_microwave() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.580 x 0.360 x 0.420m (Y: -0.180..+0.180); texture: prop_microwave.png
    side_uv = uv_rect(0.03, 0.03, 0.10, 0.10)
    door_uv = uv_rect(0.08, 0.14, 0.67, 0.86)
    pad_uv = uv_rect(0.70, 0.14, 0.94, 0.86)
    handle_uv = uv_rect(0.20, 0.20, 0.40, 0.40)

    # 4 short rubber feet touching exact Y=-0.180
    for fx in (-0.23, 0.23):
        for fz in (-0.15, 0.13):
            m.add_box(fx, -0.174, fz, 0.045, 0.012, 0.045, uv_top=handle_uv, uv_front=handle_uv, uv_side=handle_uv)
    # Beveled appliance shell (Z: -0.210..+0.182, Y: -0.168..+0.180)
    m.add_beveled_box(0.0, 0.006, -0.014, 0.580, 0.348, 0.392, bevel=0.016, uv_top=side_uv, uv_side=side_uv)
    # Protruding framed oven door on front-left
    m.add_beveled_box(-0.085, 0.006, 0.188, 0.355, 0.285, 0.020, bevel=0.007, uv_top=side_uv, uv_front=door_uv, uv_side=side_uv)
    # Sculpted vertical door handle reaching exact Z=+0.210
    m.add_beveled_box(0.068, 0.006, 0.202, 0.022, 0.215, 0.016, bevel=0.004, uv_top=handle_uv, uv_front=handle_uv, uv_side=handle_uv)
    # Raised keypad & green digital clock panel on front-right
    m.add_beveled_box(0.195, 0.006, 0.186, 0.135, 0.285, 0.016, bevel=0.005, uv_top=side_uv, uv_front=pad_uv, uv_side=side_uv)
    return m


def build_boombox() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.620 x 0.300 x 0.220m (Y: -0.150..+0.150); texture: prop_console_plastic.png
    body_uv = uv_rect(0.06, 0.06, 0.94, 0.94)
    trim_uv = uv_rect(0.08, 0.08, 0.28, 0.28)
    chrome_uv = uv_rect(0.35, 0.35, 0.65, 0.65)

    # Beveled retro boombox chassis (Y: -0.150..+0.076, Z: -0.110..+0.080)
    m.add_beveled_box(0.0, -0.037, -0.015, 0.620, 0.226, 0.190, bevel=0.014, uv_top=body_uv, uv_front=body_uv, uv_side=trim_uv)
    # Recessed/framed center dual cassette deck + upper tuner dial strip
    m.add_beveled_box(0.0, -0.056, 0.084, 0.162, 0.118, 0.018, bevel=0.005, uv_top=trim_uv, uv_front=body_uv, uv_side=trim_uv)
    m.add_box(0.0, 0.036, 0.083, 0.210, 0.042, 0.014, uv_top=trim_uv, uv_front=chrome_uv, uv_side=trim_uv)
    # Twin sculpted speaker cones + center dust-caps reaching exact Z=+0.110
    for sx_pos in (-0.185, 0.185):
        m.add_cylinder_z(sx_pos, -0.037, 0.092, 0.084, 0.076, 0.024, segments=12, cap_uv_scale=0.22)
        m.add_cylinder_z(sx_pos, -0.037, 0.105, 0.044, 0.028, 0.010, segments=8, cap_uv_scale=0.14)
    # Smooth curved arched carry handle sweeping to exact Y=+0.150
    m.add_curved_strip(
        [
            (-0.220, 0.072, -0.015),
            (-0.210, 0.126, -0.015),
            (-0.140, 0.139, -0.015),
            (0.140, 0.139, -0.015),
            (0.210, 0.126, -0.015),
            (0.220, 0.072, -0.015),
        ],
        width=0.022,
        thickness=0.034,
        up_hint=(0.0, 0.0, 1.0),
        uv=trim_uv,
    )
    # Angled chrome telescopic antenna along rear top edge
    m.add_curved_strip(
        [(-0.245, 0.078, -0.088), (0.185, 0.136, -0.088)],
        width=0.010,
        thickness=0.010,
        up_hint=(0.0, 0.0, 1.0),
        uv=chrome_uv,
    )
    return m


def build_office_chair() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.640 x 0.940 x 0.640m (Y: -0.470..+0.470); texture: prop_office_chair.png
    fabric_uv = uv_rect(0.06, 0.06, 0.94, 0.94)
    metal_uv = uv_rect(0.02, 0.02, 0.08, 0.08)

    # Contoured beveled ergonomic seat cushion
    m.add_beveled_box(0.0, -0.050, 0.040, 0.520, 0.100, 0.490, bevel=0.022, uv_top=fabric_uv, uv_front=fabric_uv, uv_side=fabric_uv)
    # Under-seat tilt housing
    m.add_box(0.0, -0.115, 0.010, 0.220, 0.040, 0.240, uv_top=metal_uv, uv_front=metal_uv, uv_side=metal_uv)
    # Angled ergonomic lumbar backrest reaching exact Y=+0.470 and Z=-0.320
    m.add_sloped_prism(
        0.0,
        0.050,
        -0.210,
        0.470,
        0.470,
        0.420,
        0.415,
        0.100,
        top_z_back=-0.320,
        top_z_front=-0.225,
        top_sx_back=0.430,
        top_sx_front=0.430,
        uv_top=fabric_uv,
        uv_front=fabric_uv,
        uv_side=fabric_uv,
    )
    # Curved rear spine bracket connecting under-seat to lumbar backrest
    m.add_curved_strip(
        [(0.0, -0.115, -0.050), (0.0, -0.100, -0.220), (0.0, 0.050, -0.255), (0.0, 0.220, -0.275)],
        width=0.065,
        thickness=0.026,
        up_hint=(1.0, 0.0, 0.0),
        uv=metal_uv,
    )
    # Twin sculpted curved L-loop armrests
    for ax in (-0.275, 0.275):
        m.add_curved_strip(
            [(ax * 0.82, -0.095, 0.020), (ax, -0.050, 0.020), (ax, 0.145, 0.020), (ax, 0.155, 0.175)],
            width=0.042,
            thickness=0.032,
            up_hint=(1.0, 0.0, 0.0),
            uv=metal_uv,
        )
    # Lathe-turned pneumatic gas lift cylinder
    m.add_lathe(
        0.0,
        -0.015,
        [(-0.410, 0.055, 0.07), (-0.370, 0.045, 0.06), (-0.110, 0.034, 0.03)],
        segments=8,
        wrap_uv_x=(0.02, 0.08),
        cap_uv_center=(0.05, 0.05),
        cap_uv_scale=0.02,
    )
    # 5-star spoked wheelbase + 5 rolling caster wheels touching exact Y=-0.470 & X=+-0.320, Z=+0.320
    hub_z = -0.023
    spoke_r = 0.315
    for k in range(5):
        ang = math.radians(90.0 + k * 72.0)
        wx = math.cos(ang) * spoke_r
        wz = hub_z + math.sin(ang) * spoke_r
        m.add_curved_strip(
            [(0.0, -0.378, hub_z), (wx * 0.96, -0.418, hub_z + (wz - hub_z) * 0.96)],
            width=0.042,
            thickness=0.034,
            up_hint=(0.0, 1.0, 0.0),
            uv=metal_uv,
        )
        m.add_cylinder_x(
            wx,
            -0.442,
            wz,
            0.028,
            0.028,
            0.040,
            segments=8,
            cap_uv_center=(0.05, 0.05),
            cap_uv_scale=0.02,
            wrap_uv_x=(0.02, 0.08),
            wrap_uv_y=(0.08, 0.02),
        )
    return m


def build_water_cooler() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.460 x 1.180 x 0.460m (Y: -0.590..+0.590); texture: prop_water_cooler.png
    white_uv = uv_rect(0.05, 0.65, 0.25, 0.95)
    alcove_uv = uv_rect(0.05, 0.52, 0.95, 0.95)
    hot_uv = uv_rect(0.30, 0.61, 0.39, 0.70)
    cold_uv = uv_rect(0.61, 0.61, 0.70, 0.70)

    # Beveled white dispenser cabinet body (Y: -0.590..+0.150)
    m.add_beveled_box(0.0, -0.220, 0.0, 0.460, 0.740, 0.460, bevel=0.018, uv_top=white_uv, uv_front=alcove_uv, uv_side=white_uv)
    # Protruding drip tray shelf on +Z
    m.add_beveled_box(0.0, -0.105, 0.205, 0.280, 0.028, 0.050, bevel=0.006, uv_top=white_uv, uv_front=white_uv, uv_side=white_uv)
    # Sculpted Hot (red) & Cold (blue) spigot levers
    m.add_box(-0.075, 0.022, 0.220, 0.036, 0.052, 0.020, uv_top=hot_uv, uv_front=hot_uv, uv_side=hot_uv)
    m.add_box(0.075, 0.022, 0.220, 0.036, 0.052, 0.020, uv_top=cold_uv, uv_front=cold_uv, uv_side=cold_uv)
    # Lathe-turned ribbed 5-gallon translucent blue water jug (Y: +0.150..+0.590)
    m.add_lathe(
        0.0,
        0.0,
        [
            (0.150, 0.072, 0.44),
            (0.185, 0.075, 0.40),
            (0.220, 0.165, 0.34),
            (0.260, 0.185, 0.28),
            (0.320, 0.185, 0.22),
            (0.345, 0.175, 0.19),
            (0.370, 0.185, 0.16),
            (0.455, 0.185, 0.10),
            (0.480, 0.175, 0.08),
            (0.505, 0.185, 0.06),
            (0.555, 0.172, 0.04),
            (0.590, 0.115, 0.02),
        ],
        segments=12,
        wrap_uv_x=(0.04, 0.96),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.50, 0.22),
        cap_top_uv_scale=0.14,
    )
    return m


# =============================================================================
# TIER 4 — LARGE FURNITURE & MACHINES
# =============================================================================


def build_crt_tv() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.820 x 0.720 x 0.780m (Y: -0.360..+0.360); texture: prop_crt_screen_90s.png
    plastic_uv = uv_rect(0.02, 0.02, 0.08, 0.08)
    screen_uv = uv_rect(0.08, 0.08, 0.92, 0.92)

    # Beveled front CRT television cabinet (Y: -0.360..+0.240, Z: +0.050..+0.360)
    m.add_beveled_box(0.0, -0.060, 0.205, 0.820, 0.600, 0.310, bevel=0.026, uv_top=plastic_uv, uv_side=plastic_uv)
    # Gently bowed convex 4:3 CRT glass screen reaching exact Z=+0.390
    m.add_beveled_box(-0.035, -0.045, 0.374, 0.620, 0.455, 0.032, bevel=0.012, uv_top=plastic_uv, uv_front=screen_uv, uv_side=plastic_uv)
    # Chunky channel & volume tuning knobs on front-right panel
    for ky in (0.08, -0.04):
        m.add_cylinder_z(0.345, ky, 0.364, 0.026, 0.022, 0.022, segments=8, cap_uv_center=(0.05, 0.05), cap_uv_scale=0.02)
    # Stepped tapered rear CRT tube reaching exact Z=-0.390
    m.add_tapered_frustum(0.0, -0.060, -0.170, 0.720, 0.520, 0.380, 0.300, 0.440, uv_front=plastic_uv, uv_side=plastic_uv)
    # Sculpted antenna mount + angled V-shaped rabbit-ear rods reaching exact Y=+0.360
    m.add_beveled_box(0.0, 0.256, 0.16, 0.170, 0.036, 0.110, bevel=0.008, uv_top=plastic_uv, uv_front=plastic_uv, uv_side=plastic_uv)
    m.add_curved_strip([(-0.025, 0.268, 0.16), (-0.195, 0.348, 0.16)], width=0.018, thickness=0.018, up_hint=(0.0, 0.0, 1.0), uv=plastic_uv)
    m.add_curved_strip([(0.025, 0.268, 0.16), (0.195, 0.348, 0.16)], width=0.018, thickness=0.018, up_hint=(0.0, 0.0, 1.0), uv=plastic_uv)
    m.add_octahedron(-0.198, 0.348, 0.16, 0.014, 0.012, 0.014, uv=plastic_uv)
    m.add_octahedron(0.198, 0.348, 0.16, 0.014, 0.012, 0.014, uv=plastic_uv)
    return m


def build_nightstand() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.84 x 0.78 x 0.66m (cabinet + beveled overhanging top + 2 drawer plates + 4 legs)
    m.add_box(0.0, 0.02, -0.015, 0.76, 0.60, 0.57)
    m.add_beveled_box(0.0, 0.355, 0.0, 0.84, 0.07, 0.66, bevel=0.014)
    m.add_beveled_box(0.0, 0.16, 0.285, 0.66, 0.22, 0.03, bevel=0.006)
    m.add_beveled_box(0.0, -0.10, 0.285, 0.66, 0.22, 0.03, bevel=0.006)
    for lx in (-0.31, 0.31):
        for lz in (-0.23, 0.20):
            m.add_box(lx, -0.335, lz, 0.08, 0.11, 0.08)
    return m


def build_arcade_cabinet() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.880 x 1.820 x 0.840m (Y: -0.910..+0.910); texture: prop_arcade_cabinet.png
    side_uv = uv_rect(0.02, 0.02, 0.10, 0.12)
    marquee_uv = uv_rect(0.06, 0.05, 0.94, 0.23)
    screen_uv = uv_rect(0.10, 0.26, 0.88, 0.68)
    deck_uv = uv_rect(0.08, 0.72, 0.90, 0.92)
    red_btn_uv = uv_rect(0.20, 0.76, 0.30, 0.86)
    cyan_btn_uv = uv_rect(0.54, 0.78, 0.62, 0.86)
    yel_btn_uv = uv_rect(0.69, 0.78, 0.77, 0.86)

    # Lower cabinet pedestal (Y: -0.910..-0.140, Z: -0.420..+0.280)
    m.add_box(0.0, -0.525, -0.070, 0.840, 0.770, 0.700, uv_top=side_uv, uv_front=side_uv, uv_side=side_uv)
    # Recessed/framed front coin door + twin glowing red coin return slots
    m.add_beveled_box(0.0, -0.500, 0.292, 0.420, 0.440, 0.028, bevel=0.008, uv_top=side_uv, uv_front=side_uv, uv_side=side_uv)
    for cx_slot in (-0.08, 0.08):
        m.add_box(cx_slot, -0.440, 0.312, 0.060, 0.080, 0.016, uv_top=red_btn_uv, uv_front=red_btn_uv, uv_side=red_btn_uv)
    # Rear upper cabinet body behind recessed CRT (Y: -0.140..+0.670, Z: -0.420..+0.080)
    m.add_box(0.0, 0.265, -0.170, 0.840, 0.810, 0.500, uv_top=side_uv, uv_front=side_uv, uv_side=side_uv)
    # Twin sculpted side cheek panels framing the recessed tilted CRT monitor
    for sx_cheek in (-0.395, 0.395):
        m.add_sloped_prism(
            sx_cheek,
            -0.020,
            0.160,
            0.050,
            0.050,
            0.700,
            0.690,
            0.220,
            top_z_back=0.060,
            top_z_front=0.330,
            uv_top=side_uv,
            uv_front=side_uv,
            uv_side=side_uv,
        )
    # Deeply recessed tilted CRT screen panel
    m.add_sloped_prism(
        0.0,
        0.020,
        0.130,
        0.740,
        0.740,
        0.630,
        0.610,
        0.140,
        top_z_back=0.040,
        top_z_front=0.100,
        uv_top=side_uv,
        uv_front=screen_uv,
        uv_side=side_uv,
    )
    # Protruding angled control deck reaching exact X=+-0.440 & Z=+0.420
    m.add_sloped_prism(
        0.0,
        -0.160,
        0.240,
        0.880,
        0.880,
        0.200,
        0.155,
        0.360,
        uv_top=deck_uv,
        uv_front=side_uv,
        uv_side=side_uv,
    )
    # 2 sculpted ball-top joysticks + 4 chunky arcade buttons on control deck
    for jx, j_uv in ((-0.23, red_btn_uv), (0.06, cyan_btn_uv)):
        m.add_cylinder(jx, 0.045, 0.28, 0.012, 0.012, 0.065, segments=6, cap_uv_center=(0.05, 0.05), cap_uv_scale=0.02)
        m.add_octahedron(jx, 0.088, 0.28, 0.032, 0.032, 0.032, uv=j_uv)
    for bx, bz, b_uv in ((-0.10, 0.30, cyan_btn_uv), (-0.03, 0.27, yel_btn_uv), (0.19, 0.30, red_btn_uv), (0.26, 0.27, yel_btn_uv)):
        m.add_cylinder(bx, 0.026, bz, 0.024, 0.022, 0.022, segments=8, cap_uv_center=(0.58, 0.82), cap_uv_scale=0.03)
    # Overhanging backlit neon marquee hood reaching exact Y=+0.910
    m.add_sloped_prism(
        0.0,
        0.660,
        -0.015,
        0.880,
        0.880,
        0.250,
        0.250,
        0.810,
        top_z_back=-0.420,
        top_z_front=0.350,
        uv_top=side_uv,
        uv_front=marquee_uv,
        uv_side=side_uv,
    )
    return m


def build_vending_machine() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.120 x 2.020 x 0.880m (Y: -1.010..+1.010); texture: prop_vending_machine.png
    red_uv = uv_rect(0.03, 0.03, 0.09, 0.11)
    glass_uv = uv_rect(0.08, 0.08, 0.70, 0.70)
    coin_uv = uv_rect(0.74, 0.20, 0.90, 0.58)
    chute_uv = uv_rect(0.12, 0.76, 0.72, 0.92)
    dark_uv = uv_rect(0.76, 0.24, 0.86, 0.34)

    # 4 heavy leveling feet touching exact Y=-1.010
    for fx in (-0.46, 0.46):
        for fz in (-0.34, 0.32):
            m.add_box(fx, -0.985, fz, 0.10, 0.05, 0.10, uv_top=dark_uv, uv_front=dark_uv, uv_side=dark_uv)
    # Beveled red steel cabinet body (Y: -0.960..+1.010, Z: -0.440..+0.410)
    m.add_beveled_box(0.0, 0.025, -0.015, 1.120, 1.970, 0.850, bevel=0.028, uv_top=red_uv, uv_side=red_uv)
    # Protruding framed glass snack display bezel reaching exact Z=+0.440
    m.add_beveled_box(-0.12, 0.22, 0.422, 0.72, 1.24, 0.036, bevel=0.012, uv_top=red_uv, uv_front=glass_uv, uv_side=red_uv)
    # Raised coin/bill & keypad control column on front-right
    m.add_beveled_box(0.39, 0.18, 0.420, 0.22, 0.72, 0.032, bevel=0.009, uv_top=dark_uv, uv_front=coin_uv, uv_side=dark_uv)
    # Hooded lower pickup chute bin
    m.add_beveled_box(-0.12, -0.66, 0.420, 0.72, 0.30, 0.034, bevel=0.010, uv_top=dark_uv, uv_front=chute_uv, uv_side=dark_uv)
    return m


def build_futon_bed() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.150 x 0.960 x 1.120m (Y: -0.480..+0.480); texture: prop_futon_plaid_90s.png
    plaid_uv = uv_rect(0.03, 0.03, 0.97, 0.97)
    wood_uv = uv_rect(0.04, 0.04, 0.22, 0.22)

    # Open slatted wooden base frame (Y: -0.480..-0.280) with visible under-bed clearance
    for fx in (-0.995, 0.995):
        for fz in (-0.49, 0.49):
            m.add_box(fx, -0.255, fz, 0.14, 0.45, 0.14, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.0, -0.320, 0.44, 1.88, 0.10, 0.10, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.0, -0.320, -0.44, 1.88, 0.10, 0.10, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.0, -0.280, 0.0, 1.88, 0.05, 0.84, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Sculpted beveled wooden armrests reaching exact X=+-1.075 & Z=+-0.560
    for ax in (-0.995, 0.995):
        m.add_beveled_box(ax, 0.010, 0.0, 0.16, 0.10, 1.12, bevel=0.018, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
        m.add_box(ax, -0.150, 0.0, 0.07, 0.06, 0.92, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Deeply beveled tufted plaid seat mattress
    m.add_beveled_box(0.0, -0.115, 0.15, 1.85, 0.28, 0.82, bevel=0.048, uv_top=plaid_uv, uv_front=plaid_uv, uv_side=plaid_uv)
    # Deeply beveled tufted plaid backrest mattress reaching exact Y=+0.480
    m.add_beveled_box(0.0, 0.210, -0.39, 1.85, 0.54, 0.28, bevel=0.048, uv_top=plaid_uv, uv_front=plaid_uv, uv_side=plaid_uv)
    return m


# =============================================================================
# TIER 5 — MACRO SHOWSTOPPERS
# =============================================================================


def build_executive_desk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    wood_uv = uv_rect(0.02, 0.02, 0.18, 0.18)
    # 2.25 x 0.88 x 1.15m (beveled mahogany tabletop + 2 drawer pedestals + modesty panel)
    m.add_beveled_box(0.0, 0.38, 0.0, 2.25, 0.12, 1.15, bevel=0.020, uv_front=wood_uv, uv_side=wood_uv)
    m.add_beveled_box(-0.78, -0.06, 0.0, 0.56, 0.76, 1.00, bevel=0.014, bevel_bottom=False, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_beveled_box(0.78, -0.06, 0.0, 0.56, 0.76, 1.00, bevel=0.014, bevel_bottom=False, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.0, -0.04, -0.42, 1.40, 0.70, 0.10, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    return m


def build_retro_sedan() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.820 x 1.300 x 3.650m (Y: -0.650..+0.650, Z: -1.825..+1.825); texture: prop_retro_sedan.png
    paint_uv = uv_rect(0.06, 0.40, 0.94, 0.70)
    glass_uv = uv_rect(0.06, 0.04, 0.94, 0.34)
    bumper_uv = uv_rect(0.06, 0.78, 0.94, 0.96)
    headlight_uv = uv_rect(0.10, 0.48, 0.27, 0.60)
    grille_uv = uv_rect(0.36, 0.51, 0.64, 0.61)

    # Central sculpted cabin lower body & doors
    m.add_beveled_box(0.0, -0.095, -0.040, 1.760, 0.530, 1.860, bevel=0.040, uv_top=paint_uv, uv_front=paint_uv, uv_side=paint_uv)
    # Sloped aerodynamic 1994 front hood (Z: +0.86..+1.77)
    m.add_sloped_prism(
        0.0,
        -0.340,
        1.315,
        1.740,
        1.640,
        0.500,
        0.390,
        0.910,
        top_sx_back=1.660,
        top_sx_front=1.520,
        uv_top=paint_uv,
        uv_front=paint_uv,
        uv_side=paint_uv,
    )
    # Front grille & glowing headlight insets
    m.add_box(0.0, -0.090, 1.765, 0.680, 0.130, 0.040, uv_top=grille_uv, uv_front=grille_uv, uv_side=grille_uv)
    for hx in (-0.58, 0.58):
        m.add_box(hx, -0.080, 1.765, 0.340, 0.140, 0.040, uv_top=headlight_uv, uv_front=headlight_uv, uv_side=headlight_uv)
    # Tapered rear trunk deck (Z: -1.77..-0.95)
    m.add_sloped_prism(
        0.0,
        -0.340,
        -1.360,
        1.660,
        1.740,
        0.450,
        0.500,
        0.820,
        top_sx_back=1.540,
        top_sx_front=1.660,
        uv_top=paint_uv,
        uv_front=paint_uv,
        uv_side=paint_uv,
    )
    # Rear taillight strip
    for hx in (-0.58, 0.58):
        m.add_box(hx, -0.070, -1.765, 0.360, 0.130, 0.040, uv_top=headlight_uv, uv_front=headlight_uv, uv_back=headlight_uv, uv_side=headlight_uv)
    # Sculpted greenhouse cabin with slanted windshield & rear fastback reaching exact Y=+0.650
    m.add_sloped_prism(
        0.0,
        0.150,
        -0.140,
        1.560,
        1.560,
        0.500,
        0.500,
        1.840,
        top_z_back=-0.760,
        top_z_front=0.420,
        top_sx_back=1.320,
        top_sx_front=1.320,
        uv_top=paint_uv,
        uv_front=glass_uv,
        uv_back=glass_uv,
        uv_side=glass_uv,
    )
    # Protruding front & rear dark-plastic bumpers reaching exact Z=+-1.825
    m.add_beveled_box(0.0, -0.255, 1.745, 1.740, 0.170, 0.160, bevel=0.025, uv_top=bumper_uv, uv_front=bumper_uv, uv_side=bumper_uv)
    m.add_beveled_box(0.0, -0.255, -1.745, 1.740, 0.170, 0.160, bevel=0.025, uv_top=bumper_uv, uv_front=bumper_uv, uv_side=bumper_uv)
    # Twin side-view wing mirrors
    for mx in (-0.86, 0.86):
        m.add_box(mx, 0.210, 0.520, 0.100, 0.085, 0.130, uv_top=bumper_uv, uv_front=bumper_uv, uv_side=bumper_uv)
    # 4 cylindrical tires tucked under fenders touching exact Y=-0.650 & X=+-0.910
    for wx in (-0.79, 0.79):
        for wz in (-1.12, 1.12):
            m.add_cylinder_x(
                wx,
                -0.365,
                wz,
                0.285,
                0.285,
                0.240,
                segments=8,
                cap_uv_scale=0.08,
                wrap_uv_x=(0.06, 0.94),
                wrap_uv_y=(0.96, 0.78),
                cap_uv_center=(0.50, 0.87),
            )
    return m


# =============================================================================
# ARCHITECTURAL FURNITURE, RAMPS & HAZARDS (7 MODELS)
# =============================================================================


def build_study_desk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 1.600 x 0.760 x 0.840m (Y: -0.38..+0.38), texture: prop_furniture_wood.png
    # Open center knee-well X=-0.705..+0.705, Y=-0.38..+0.28 -> 0.66m clear under-height!
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    drawer_uv = uv_rect(0.02, 0.54, 0.98, 0.98)
    dark_wood_uv = uv_rect(0.11, 0.58, 0.32, 0.69)

    # Beveled tabletop slab (Y: +0.32..+0.38)
    m.add_beveled_box(
        0.0,
        0.35,
        0.0,
        1.600,
        0.060,
        0.840,
        bevel=0.012,
        bevel_bottom=False,
        uv_top=wood_uv,
        uv_front=wood_uv,
        uv_side=wood_uv,
        uv_back=wood_uv,
        uv_bottom=dark_wood_uv,
    )
    # Thin left & right end-panels at X=+-0.74 (thickness 0.07, depth 0.78, Y: -0.38..+0.32)
    for sx_pos in (-0.74, 0.74):
        m.add_beveled_box(
            sx_pos,
            -0.03,
            0.0,
            0.070,
            0.700,
            0.780,
            bevel=0.008,
            bevel_bottom=False,
            uv_top=wood_uv,
            uv_front=wood_uv,
            uv_side=wood_uv,
            uv_back=wood_uv,
            uv_bottom=dark_wood_uv,
        )
    # Recessed narrow top apron strictly at Y=+0.28..+0.32 (leaving 0.66m clear below!)
    m.add_box(
        0.0,
        0.30,
        0.0,
        1.410,
        0.040,
        0.720,
        uv_top=dark_wood_uv,
        uv_front=drawer_uv,
        uv_side=dark_wood_uv,
        uv_back=dark_wood_uv,
        uv_bottom=dark_wood_uv,
    )
    # Slim shallow beveled front drawer strip accents strictly within Y=+0.282..+0.318
    for dx in (-0.34, 0.34):
        m.add_beveled_box(
            dx,
            0.30,
            0.369,
            0.600,
            0.036,
            0.018,
            bevel=0.004,
            uv_top=wood_uv,
            uv_front=drawer_uv,
            uv_side=wood_uv,
            uv_back=dark_wood_uv,
            uv_bottom=dark_wood_uv,
        )
    return m


def build_coffee_table() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 1.400 x 0.420 x 0.820m (Y: -0.21..+0.21), texture: prop_furniture_wood.png
    # No blocking lower shelf — clean 0.34m clear under-height (Y=-0.21..+0.13)!
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    dark_wood_uv = uv_rect(0.11, 0.58, 0.32, 0.69)

    # Beveled tabletop slab (Y: +0.15..+0.21)
    m.add_beveled_box(
        0.0,
        0.18,
        0.0,
        1.400,
        0.060,
        0.820,
        bevel=0.012,
        bevel_bottom=False,
        uv_top=wood_uv,
        uv_front=wood_uv,
        uv_side=wood_uv,
        uv_back=wood_uv,
        uv_bottom=dark_wood_uv,
    )
    # Slim recessed apron strictly at Y=+0.13..+0.15
    m.add_box(
        0.0,
        0.14,
        0.0,
        1.220,
        0.020,
        0.640,
        uv_top=dark_wood_uv,
        uv_front=dark_wood_uv,
        uv_side=dark_wood_uv,
        uv_back=dark_wood_uv,
        uv_bottom=dark_wood_uv,
    )
    # 4 crisp corner legs (0.08 x 0.08 at X=+-0.61, Z=+-0.32, Y: -0.21..+0.15)
    for lx in (-0.61, 0.61):
        for lz in (-0.32, 0.32):
            m.add_beveled_box(
                lx,
                -0.03,
                lz,
                0.080,
                0.360,
                0.080,
                bevel=0.006,
                bevel_bottom=False,
                uv_top=wood_uv,
                uv_front=wood_uv,
                uv_side=wood_uv,
                uv_back=wood_uv,
                uv_bottom=dark_wood_uv,
            )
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
    # Exact 1.260 x 0.720 x 1.260m (Y: -0.36..+0.36), texture: prop_counter_top.png
    # Clean 0.64m clear under-height from floor (Y=-0.36..+0.28)!
    formica_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    metal_uv = uv_rect(0.54, 0.54, 0.98, 0.98)

    # Beveled thin food-court tabletop (Y: +0.30..+0.36)
    m.add_beveled_box(
        0.0,
        0.33,
        0.0,
        1.260,
        0.060,
        1.260,
        bevel=0.014,
        bevel_bottom=False,
        uv_top=formica_uv,
        uv_front=formica_uv,
        uv_side=formica_uv,
        uv_back=formica_uv,
        uv_bottom=metal_uv,
    )
    # Slim recessed mounting under-plate strictly at Y=+0.28..+0.30
    m.add_box(
        0.0,
        0.29,
        0.0,
        0.480,
        0.020,
        0.480,
        uv_top=metal_uv,
        uv_front=metal_uv,
        uv_side=metal_uv,
        uv_back=metal_uv,
        uv_bottom=metal_uv,
    )
    # Sleek slim central metal pedestal (r=0.065, Y: -0.335..+0.28, h=0.615)
    m.add_cylinder(
        0.0,
        -0.0275,
        0.0,
        0.065,
        0.065,
        0.615,
        segments=8,
        cap_uv_scale=0.16,
        wrap_uv_y=(0.98, 0.54),
        wrap_uv_x=(0.54, 0.98),
        cap_uv_center=(0.76, 0.76),
    )
    # Sleek low-profile cross base (Y: -0.36..-0.335, h=0.025) + central collar flange
    m.add_beveled_box(
        0.0,
        -0.3475,
        0.0,
        0.720,
        0.025,
        0.110,
        bevel=0.006,
        bevel_bottom=False,
        uv_top=metal_uv,
        uv_front=metal_uv,
        uv_side=metal_uv,
        uv_back=metal_uv,
        uv_bottom=metal_uv,
    )
    m.add_beveled_box(
        0.0,
        -0.3475,
        0.0,
        0.110,
        0.025,
        0.720,
        bevel=0.006,
        bevel_bottom=False,
        uv_top=metal_uv,
        uv_front=metal_uv,
        uv_side=metal_uv,
        uv_back=metal_uv,
        uv_bottom=metal_uv,
    )
    m.add_cylinder(
        0.0,
        -0.3475,
        0.0,
        0.110,
        0.095,
        0.025,
        segments=8,
        cap_uv_scale=0.16,
        wrap_uv_y=(0.98, 0.54),
        wrap_uv_x=(0.54, 0.98),
        cap_uv_center=(0.76, 0.76),
    )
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


# =============================================================================
# LIVED-IN 90s FURNITURE, DECOR & CLUTTER (8 SCULPTED MODELS)
# =============================================================================


def build_bookshelf() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.30 x 1.72 x 0.42m (X: -0.65..+0.65, Y: -0.86..+0.86, Z: -0.21..+0.21)
    # texture: prop_bookshelf.png
    wood_uv = uv_rect(0.03, 0.03, 0.97, 0.39)
    back_uv = uv_rect(0.03, 0.42, 0.97, 0.48)
    pages_uv = uv_rect(0.04, 0.90, 0.96, 0.98)

    # Beveled crown top cornice (Y: +0.79..+0.86, full 1.30 x 0.42m footprint)
    m.add_beveled_box(0.0, 0.825, 0.0, 1.30, 0.07, 0.42, bevel=0.014, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Bottom kickplate (Y: -0.86..-0.76)
    m.add_box(0.0, -0.81, 0.0, 1.12, 0.10, 0.36, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Left & right upright side panels (Y: -0.86..+0.79)
    m.add_box(-0.595, -0.035, 0.0, 0.07, 1.65, 0.38, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(0.595, -0.035, 0.0, 0.07, 1.65, 0.38, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Recessed back panel (front +Z shows dark wood interior)
    m.add_box(0.0, 0.015, -0.17, 1.12, 1.55, 0.04, uv_top=wood_uv, uv_front=back_uv, uv_back=wood_uv, uv_side=wood_uv)
    # 3 interior shelves creating 4 shelf bays
    for sy in (-0.38, 0.02, 0.42):
        m.add_box(0.0, sy, 0.01, 1.12, 0.04, 0.34, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)

    # 10 varied-height chunky book blocks across all 4 shelves
    books = [
        (-0.28, -0.615, 0.01, 0.52, 0.29, 0.28, 0.02, 0.48),
        (0.275, -0.635, 0.00, 0.51, 0.25, 0.25, 0.50, 0.98),
        (-0.36, -0.225, 0.01, 0.36, 0.27, 0.26, 0.04, 0.36),
        (0.02, -0.205, 0.02, 0.36, 0.31, 0.29, 0.36, 0.68),
        (0.38, -0.250, 0.00, 0.30, 0.22, 0.24, 0.68, 0.97),
        (-0.37, 0.155, 0.00, 0.32, 0.23, 0.25, 0.18, 0.48),
        (-0.01, 0.190, 0.02, 0.34, 0.30, 0.28, 0.48, 0.80),
        (0.36, 0.170, 0.01, 0.36, 0.26, 0.26, 0.02, 0.34),
        (-0.29, 0.580, 0.01, 0.50, 0.28, 0.27, 0.28, 0.74),
        (0.28, 0.560, 0.00, 0.48, 0.24, 0.24, 0.54, 0.98),
    ]
    for cx, cy, cz, sx, sy, sz, u0, u1 in books:
        spine_uv = uv_rect(u0, 0.52, u1, 0.86)
        m.add_box(
            cx,
            cy,
            cz,
            sx,
            sy,
            sz,
            uv_top=pages_uv,
            uv_front=spine_uv,
            uv_side=pages_uv,
            uv_back=pages_uv,
            uv_bottom=pages_uv,
        )
    return m


def build_file_cabinet() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.54 x 1.24 x 0.62m (X: -0.27..+0.27, Y: -0.62..+0.62, Z: -0.31..+0.31)
    # texture: prop_file_cabinet.png
    body_uv = uv_rect(0.06, 0.06, 0.44, 0.46)
    handle_uv = uv_rect(0.06, 0.58, 0.44, 0.92)
    drawer_uvs = [
        (0.39, uv_rect(0.52, 0.02, 0.98, 0.32)),   # Drawer 1 (top)
        (0.00, uv_rect(0.52, 0.35, 0.98, 0.65)),   # Drawer 2 (middle)
        (-0.39, uv_rect(0.52, 0.68, 0.98, 0.98)),  # Drawer 3 (bottom)
    ]

    # Beveled steel cabinet body (Z: -0.31..+0.26)
    m.add_beveled_box(0.0, 0.0, -0.025, 0.54, 1.24, 0.57, bevel=0.012, uv_top=body_uv, uv_front=body_uv, uv_side=body_uv)
    # 3 protruding beveled drawer front panels + sculpted pull handles & label frames reaching Z=+0.31
    for dy, d_uv in drawer_uvs:
        m.add_beveled_box(0.0, dy, 0.275, 0.48, 0.355, 0.03, bevel=0.006, uv_top=body_uv, uv_front=d_uv, uv_side=body_uv)
        m.add_beveled_box(0.0, dy + 0.08, 0.30, 0.20, 0.035, 0.02, bevel=0.004, uv_top=handle_uv, uv_front=handle_uv, uv_side=handle_uv)
        m.add_box(0.0, dy - 0.02, 0.296, 0.14, 0.06, 0.012, uv_top=handle_uv, uv_front=handle_uv, uv_side=handle_uv)
    return m


def build_potted_plant() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.52 x 1.15 x 0.52m (X: -0.26..+0.26, Y: -0.575..+0.575, Z: -0.26..+0.26)
    # texture: prop_plant_ficus.png

    # Lathe-turned 8-sided terracotta planter with curved belly, rolled flared lip & recessed soil well
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.575, 0.135, 0.96),
            (-0.550, 0.145, 0.92),
            (-0.320, 0.186, 0.66),
            (-0.285, 0.188, 0.62),
            (-0.270, 0.205, 0.59),
            (-0.238, 0.205, 0.55),
            (-0.232, 0.194, 0.54),
            (-0.242, 0.178, 0.58),
        ],
        segments=8,
        wrap_uv_x=(0.04, 0.64),
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.34, 0.75),
        cap_uv_scale=0.16,
        cap_top_uv_center=(0.84, 0.75),
        cap_top_uv_scale=0.10,
    )
    # Slightly mounded dark potting soil center
    m.add_lathe(
        0.0,
        0.0,
        [(-0.242, 0.175, 0.80), (-0.224, 0.090, 0.75), (-0.218, 0.0, 0.70)],
        segments=8,
        wrap_uv_x=(0.74, 0.94),
        cap_bottom=False,
        cap_top=False,
    )
    # Tapered woody trunk + 2 subtle sub-branches
    m.add_lathe(
        0.0,
        0.0,
        [(-0.235, 0.040, 0.46), (-0.100, 0.032, 0.34), (0.140, 0.026, 0.18), (0.340, 0.016, 0.04)],
        segments=6,
        wrap_uv_x=(0.72, 0.96),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.84, 0.25),
        cap_top_uv_scale=0.06,
    )
    bark_uv = uv_rect(0.74, 0.06, 0.94, 0.44)
    m.add_curved_strip([(0.0, 0.08, 0.0), (0.045, 0.17, 0.030)], width=0.020, thickness=0.020, up_hint=(0.0, 1.0, 0.0), uv=bark_uv)
    m.add_curved_strip([(0.0, 0.12, 0.0), (-0.042, 0.22, -0.028)], width=0.018, thickness=0.018, up_hint=(0.0, 1.0, 0.0), uv=bark_uv)

    # 3 lush tiers of gracefully arching multi-segment palm/ficus fronds (12 fronds total)
    # Tier 1 (lower drooping ring at cardinal axes -> exact X/Z = +-0.260)
    for k in range(4):
        m.add_arched_frond(
            k * (math.tau / 4.0),
            [
                (0.018, 0.070, 0.0, 0.0),
                (0.095, 0.165, 0.018, 0.062),
                (0.185, 0.155, 0.016, 0.056),
                (0.260, 0.065, 0.0, 0.0),
            ],
            thickness=0.012,
        )
    # Tier 2 (middle wide diagonal canopy ring)
    for k in range(4):
        m.add_arched_frond(
            (k + 0.5) * (math.tau / 4.0),
            [
                (0.016, 0.200, 0.0, 0.0),
                (0.090, 0.335, 0.018, 0.060),
                (0.175, 0.345, 0.015, 0.052),
                (0.250, 0.260, 0.0, 0.0),
            ],
            thickness=0.012,
        )
    # Tier 3 (upper crown fronds arching up to exact Y = +0.575)
    for k in range(4):
        m.add_arched_frond(
            (k + 0.25) * (math.tau / 4.0),
            [
                (0.010, 0.315, 0.0, 0.0),
                (0.068, 0.475, 0.016, 0.052),
                (0.130, 0.545, 0.012, 0.036),
                (0.172, 0.575, 0.0, 0.0),
            ],
            thickness=0.010,
        )
    return m


def build_floor_lamp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.42 x 1.62 x 0.42m (X: -0.21..+0.21, Y: -0.81..+0.81, Z: -0.21..+0.21)
    # texture: prop_floor_lamp.png

    # Lathe-turned weighted stepped bronze base (Y: -0.81..-0.715)
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.810, 0.195, 0.96),
            (-0.785, 0.195, 0.88),
            (-0.770, 0.175, 0.82),
            (-0.755, 0.105, 0.72),
            (-0.735, 0.078, 0.62),
            (-0.715, 0.038, 0.54),
        ],
        segments=12,
        wrap_uv_x=(0.54, 0.96),
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.75, 0.75),
        cap_uv_scale=0.18,
    )
    # Lathe-turned slender brass pole with decorative mid-shaft ring & upper collar
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.715, 0.024, 0.96),
            (-0.180, 0.022, 0.80),
            (-0.160, 0.036, 0.76),
            (-0.140, 0.022, 0.72),
            (0.290, 0.022, 0.62),
            (0.315, 0.044, 0.58),
            (0.355, 0.034, 0.54),
        ],
        segments=8,
        wrap_uv_x=(0.04, 0.46),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.25, 0.75),
        cap_top_uv_scale=0.14,
    )
    # Lathe-turned flared pleated tapered warm-glowing lampshade with subtle recessed underside (Y: +0.34..+0.81)
    m.add_lathe(
        0.0,
        0.0,
        [
            (0.390, 0.178, 0.34),
            (0.340, 0.198, 0.46),
            (0.340, 0.210, 0.48),
            (0.365, 0.208, 0.45),
            (0.795, 0.147, 0.04),
            (0.810, 0.145, 0.02),
            (0.810, 0.132, 0.02),
        ],
        segments=12,
        wrap_uv_x=(0.02, 0.98),
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.50, 0.25),
        cap_uv_scale=0.18,
    )
    return m


def build_trash_bin() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.34 x 0.44 x 0.34m (X: -0.17..+0.17, Y: -0.22..+0.22, Z: -0.17..+0.17)
    # texture: prop_trash_bin.png
    paper_uv = uv_rect(0.03, 0.03, 0.97, 0.31)

    # Lathe-turned 8-sided tapered ribbed plastic wastebasket with rolled top rim lip & hollow interior
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.220, 0.116, 0.98),
            (-0.200, 0.122, 0.94),
            (0.130, 0.162, 0.46),
            (0.140, 0.170, 0.40),
            (0.165, 0.170, 0.36),
            (0.165, 0.156, 0.38),
            (0.085, 0.146, 0.62),
        ],
        segments=8,
        wrap_uv_x=(0.02, 0.98),
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.50, 0.84),
        cap_uv_scale=0.12,
    )
    # 4 faceted crumpled paper wads peeking out the top (Y: +0.11..+0.22, r <= 0.13)
    m.add_octahedron(-0.02, 0.165, 0.015, 0.062, 0.055, 0.058, yaw=0.35, uv=paper_uv)
    m.add_octahedron(0.055, 0.155, 0.045, 0.050, 0.048, 0.048, yaw=1.10, uv=paper_uv)
    m.add_octahedron(-0.055, 0.158, -0.045, 0.052, 0.050, 0.046, yaw=2.05, uv=paper_uv)
    m.add_octahedron(0.045, 0.148, -0.055, 0.046, 0.042, 0.044, yaw=0.75, uv=paper_uv)
    return m


def build_couch_sofa() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.10 x 0.92 x 0.98m (X: -1.05..+1.05, Y: -0.46..+0.46, Z: -0.49..+0.49)
    # texture: prop_sofa_teal.png
    fabric_uv = uv_rect(0.03, 0.03, 0.97, 0.72)
    skirt_uv = uv_rect(0.03, 0.78, 0.47, 0.97)
    wood_uv = uv_rect(0.54, 0.78, 0.96, 0.97)

    # 4 tapered wooden corner feet (Y: -0.46..-0.38)
    for lx in (-0.95, 0.95):
        for lz in (-0.39, 0.37):
            m.add_cylinder(
                lx,
                -0.42,
                lz,
                0.036,
                0.048,
                0.08,
                segments=6,
                cap_uv_scale=0.06,
                wrap_uv_x=(0.54, 0.96),
                wrap_uv_y=(0.97, 0.78),
                cap_uv_center=(0.75, 0.87),
            )
    # Chamfered upholstered base skirt frame (Y: -0.38..-0.16)
    m.add_beveled_box(0.0, -0.27, -0.01, 2.06, 0.22, 0.92, bevel=0.020, uv_top=skirt_uv, uv_front=skirt_uv, uv_side=skirt_uv)
    # Rear structural backrest frame (Z: -0.49..-0.33)
    m.add_beveled_box(0.0, 0.10, -0.41, 2.06, 0.52, 0.16, bevel=0.022, uv_top=fabric_uv, uv_front=fabric_uv, uv_side=fabric_uv)
    # 3 deeply chamfered plump seat cushions protruding to exact Z=+0.49
    for sx_pos in (-0.55, 0.0, 0.55):
        m.add_beveled_box(sx_pos, -0.07, 0.09, 0.54, 0.18, 0.80, bevel=0.034, uv_top=fabric_uv, uv_front=fabric_uv, uv_side=fabric_uv)
    # 3 deeply chamfered plush backrest cushions reaching exact Y=+0.46
    for sx_pos in (-0.55, 0.0, 0.55):
        m.add_beveled_box(sx_pos, 0.24, -0.23, 0.54, 0.44, 0.24, bevel=0.036, uv_top=fabric_uv, uv_front=fabric_uv, uv_side=fabric_uv)
    # 2 chunky armrests with smooth 8-sided cylindrical rolled bolster tops (X: +-0.83..+-1.05)
    for ax in (-0.94, 0.94):
        m.add_beveled_box(ax, -0.02, -0.01, 0.22, 0.28, 0.92, bevel=0.018, uv_top=fabric_uv, uv_front=fabric_uv, uv_side=fabric_uv)
        m.add_cylinder_z(
            ax,
            0.12,
            -0.01,
            0.11,
            0.11,
            0.94,
            segments=8,
            cap_uv_scale=0.25,
            wrap_uv_x=(0.03, 0.97),
            wrap_uv_y=(0.72, 0.03),
            cap_uv_center=(0.50, 0.375),
        )
    return m


def build_tv_stand() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.30 x 0.56 x 0.60m (X: -0.65..+0.65, Y: -0.28..+0.28, Z: -0.30..+0.30)
    # texture: prop_furniture_wood.png
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    door_uv = uv_rect(0.02, 0.54, 0.98, 0.98)
    cubby_back_uv = uv_rect(0.12, 0.56, 0.28, 0.72)

    # Beveled flat top shelf (Y: +0.23..+0.28, 1.30 x 0.05 x 0.60m)
    m.add_beveled_box(0.0, 0.255, 0.0, 1.30, 0.05, 0.60, bevel=0.010, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Bottom plinth (Y: -0.28..-0.22)
    m.add_box(0.0, -0.25, -0.01, 1.24, 0.06, 0.56, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    # Left & right enclosed side cabinets (Y: -0.22..+0.23) + protruding beveled doors on +Z
    for cx in (-0.45, 0.45):
        m.add_box(cx, 0.005, -0.01, 0.34, 0.45, 0.54, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
        m.add_beveled_box(cx, 0.005, 0.275, 0.31, 0.41, 0.03, bevel=0.006, uv_top=wood_uv, uv_front=door_uv, uv_side=wood_uv)
    # Open 2-tier center VCR cubby: middle shelf + recessed dark back panel
    m.add_box(0.0, 0.005, -0.01, 0.56, 0.035, 0.52, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)
    m.add_box(
        0.0,
        0.005,
        -0.26,
        0.56,
        0.45,
        0.04,
        uv_top=wood_uv,
        uv_front=cubby_back_uv,
        uv_back=wood_uv,
        uv_side=wood_uv,
    )
    return m


def build_magazine_pile() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.26 x 0.08 x 0.32m (X: -0.13..+0.13, Y: -0.04..+0.04, Z: -0.16..+0.16)
    # texture: prop_magazine.png
    cover_uv = uv_rect(0.01, 0.01, 0.86, 0.99)
    pages_uv = uv_rect(0.89, 0.02, 0.99, 0.98)

    # 3 fanned glossy 90s gaming magazines; union AABB = exact 0.26 x 0.08 x 0.32m
    slabs = [
        (0.0, -0.0265, 0.0, 0.2190, 0.027, 0.2905, -0.15),
        (0.004, 0.0000, -0.004, 0.2160, 0.026, 0.2860, 0.03),
        (0.0, 0.0265, 0.0, 0.2190, 0.027, 0.2905, 0.15),
    ]
    for cx, cy, cz, sx, sy, sz, yaw in slabs:
        m.add_rotated_box_y(
            cx,
            cy,
            cz,
            sx,
            sy,
            sz,
            yaw,
            uv_top=cover_uv,
            uv_front=pages_uv,
            uv_side=pages_uv,
            uv_back=pages_uv,
            uv_bottom=cover_uv,
        )
    return m


# =============================================================================
# RESEARCHED SCULPTED PROPS & LANDMARKS (6 NEW MODELS -> 53 TOTAL)
# =============================================================================


def build_desk_phone() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.240 x 0.140 x 0.220m (X: -0.120..+0.120, Y: -0.070..+0.070, Z: -0.110..+0.110)
    # texture: prop_desk_phone.png
    body_uv = uv_rect(0.03, 0.03, 0.47, 0.47)
    keypad_uv = uv_rect(0.52, 0.02, 0.98, 0.48)
    handset_uv = uv_rect(0.03, 0.53, 0.47, 0.97)
    cord_uv = uv_rect(0.54, 0.54, 0.96, 0.96)

    # Sloped corporate 90s wedge base (X: -0.095..+0.120, Y_bot=-0.070, Z: -0.110..+0.110)
    m.add_sloped_prism(
        0.0125,
        -0.070,
        0.0,
        0.215,
        0.215,
        0.092,
        0.032,
        0.220,
        top_sx_back=0.202,
        top_sx_front=0.202,
        uv_top=body_uv,
        uv_front=body_uv,
        uv_side=body_uv,
    )
    # Angled recessed/framed keypad & LCD deck on front-right
    m.add_sloped_prism(
        0.048,
        -0.036,
        0.008,
        0.118,
        0.118,
        0.056,
        0.012,
        0.168,
        top_sx_back=0.110,
        top_sx_front=0.110,
        uv_top=keypad_uv,
        uv_front=body_uv,
        uv_side=body_uv,
    )
    # Twin raised handset cradle ears on left side
    for cz_ear in (-0.046, 0.038):
        m.add_box(-0.058, 0.014, cz_ear, 0.048, 0.028, 0.014, uv_top=body_uv, uv_front=body_uv, uv_side=body_uv)
    # Sculpted barbell handset resting on left cradle (ear cup + mouth cup + arched bridge to exact Y=+0.070)
    m.add_beveled_box(-0.058, 0.044, -0.070, 0.056, 0.042, 0.064, bevel=0.010, uv_top=handset_uv, uv_front=handset_uv, uv_side=handset_uv)
    m.add_beveled_box(-0.058, 0.024, 0.070, 0.056, 0.040, 0.064, bevel=0.010, uv_top=handset_uv, uv_front=handset_uv, uv_side=handset_uv)
    m.add_curved_strip(
        [
            (-0.058, 0.048, -0.048),
            (-0.058, 0.061, -0.014),
            (-0.058, 0.054, 0.024),
            (-0.058, 0.034, 0.052),
        ],
        width=0.018,
        thickness=0.030,
        up_hint=(1.0, 0.0, 0.0),
        uv=handset_uv,
    )
    # 4-segment zig-zag coiled cord loop on -X reaching exact X=-0.120
    m.add_curved_strip(
        [
            (-0.076, 0.010, 0.060),
            (-0.1125, -0.012, 0.032),
            (-0.098, -0.024, 0.000),
            (-0.1125, -0.036, -0.032),
            (-0.088, -0.046, -0.060),
        ],
        width=0.014,
        thickness=0.014,
        up_hint=(0.0, 1.0, 0.0),
        uv=cord_uv,
    )
    return m


def build_cash_register() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.460 x 0.340 x 0.420m (X: -0.230..+0.230, Y: -0.170..+0.170, Z: -0.210..+0.210)
    # texture: prop_cash_register.png
    body_uv = uv_rect(0.03, 0.03, 0.47, 0.47)
    keypad_uv = uv_rect(0.52, 0.02, 0.98, 0.48)
    led_uv = uv_rect(0.02, 0.52, 0.48, 0.73)
    drawer_uv = uv_rect(0.02, 0.76, 0.48, 0.98)
    receipt_uv = uv_rect(0.53, 0.53, 0.97, 0.97)

    # Lower steel cash-drawer plinth (Y: -0.170..-0.060, Z: -0.210..+0.200)
    m.add_beveled_box(0.0, -0.115, -0.005, 0.460, 0.110, 0.410, bevel=0.008, uv_top=body_uv, uv_front=body_uv, uv_side=body_uv)
    # Protruding front cash-drawer face plate on +Z reaching exact Z=+0.210
    m.add_beveled_box(0.0, -0.115, 0.202, 0.420, 0.084, 0.016, bevel=0.004, uv_top=body_uv, uv_front=drawer_uv, uv_side=body_uv)
    # Sloped POS console body
    m.add_sloped_prism(
        0.0,
        -0.062,
        -0.010,
        0.430,
        0.430,
        0.155,
        0.052,
        0.370,
        top_sx_back=0.412,
        top_sx_front=0.412,
        uv_top=body_uv,
        uv_front=body_uv,
        uv_side=body_uv,
    )
    # Raised colorful POS keypad deck sitting flush on the sloped front-right
    m.add_sloped_prism(
        0.052,
        -0.008,
        0.052,
        0.268,
        0.268,
        0.076,
        0.016,
        0.215,
        top_sx_back=0.256,
        top_sx_front=0.256,
        uv_top=keypad_uv,
        uv_front=body_uv,
        uv_side=body_uv,
    )
    # Elevated swiveled LED display turret on right-back reaching exact Y=+0.170
    m.add_cylinder(
        0.115,
        0.095,
        -0.135,
        0.026,
        0.024,
        0.042,
        segments=8,
        wrap_uv_x=(0.03, 0.47),
        wrap_uv_y=(0.47, 0.03),
        cap_uv_center=(0.25, 0.25),
        cap_uv_scale=0.10,
    )
    m.add_beveled_box(
        0.115,
        0.140,
        -0.135,
        0.172,
        0.060,
        0.066,
        bevel=0.008,
        uv_top=body_uv,
        uv_front=led_uv,
        uv_back=led_uv,
        uv_side=body_uv,
    )
    # Left receipt printer hood + curled thermal receipt paper stub
    m.add_beveled_box(-0.138, 0.082, -0.105, 0.142, 0.068, 0.140, bevel=0.010, uv_top=body_uv, uv_front=body_uv, uv_side=body_uv)
    m.add_curved_strip(
        [
            (-0.138, 0.110, -0.105),
            (-0.138, 0.148, -0.085),
            (-0.138, 0.156, -0.048),
        ],
        width=0.006,
        thickness=0.062,
        up_hint=(1.0, 0.0, 0.0),
        uv=receipt_uv,
    )
    return m


def build_shopping_cart() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.620 x 0.960 x 0.980m (X: -0.310..+0.310, Y: -0.480..+0.480, Z: -0.490..+0.490)
    # texture: prop_shopping_cart.png
    chrome_uv = uv_rect(0.03, 0.03, 0.97, 0.47)
    red_uv = uv_rect(0.03, 0.53, 0.47, 0.97)

    # 4 offset dark rubber caster wheels touching exact Y=-0.480
    casters = [
        (-0.205, -0.425, 0.360),
        (0.205, -0.425, 0.360),
        (-0.255, -0.425, -0.340),
        (0.255, -0.425, -0.340),
    ]
    for wx, wy, wz in casters:
        m.add_cylinder_x(
            wx,
            wy,
            wz,
            0.055,
            0.055,
            0.040,
            segments=8,
            cap_uv_scale=0.16,
            wrap_uv_x=(0.54, 0.96),
            wrap_uv_y=(0.96, 0.54),
            cap_uv_center=(0.75, 0.75),
        )
        m.add_box(wx, -0.382, wz, 0.022, 0.055, 0.024, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)

    # Lower tubular chrome A-frame chassis + swept rear handle uprights
    for sgn in (-1.0, 1.0):
        m.add_curved_strip(
            [
                (sgn * 0.205, -0.352, 0.375),
                (sgn * 0.255, -0.352, -0.355),
                (sgn * 0.285, 0.015, -0.358),
                (sgn * 0.295, 0.395, -0.420),
                (sgn * 0.295, 0.460, -0.472),
            ],
            width=0.024,
            thickness=0.024,
            up_hint=(1.0, 0.0, 0.0),
            uv=chrome_uv,
        )
        # Angled front chassis-to-basket support strut
        m.add_curved_strip(
            [(sgn * 0.215, -0.352, 0.255), (sgn * 0.242, -0.015, 0.080)],
            width=0.022,
            thickness=0.022,
            up_hint=(1.0, 0.0, 0.0),
            uv=chrome_uv,
        )
    # Lower frame cross-bars (front, mid, rear)
    m.add_box(0.0, -0.352, 0.360, 0.420, 0.022, 0.022, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)
    m.add_box(0.0, -0.352, 0.000, 0.460, 0.020, 0.020, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)
    m.add_box(0.0, -0.352, -0.345, 0.520, 0.024, 0.024, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)

    # Open tapered trapezoidal wire basket (wider rear X=+-0.285, narrower nose X=+-0.220, real air gaps!)
    z_rear, z_front = -0.340, 0.480
    y_floor = -0.015
    y_top_rear, y_top_front = 0.400, 0.325
    x_rear_bot, x_front_bot = 0.270, 0.205
    x_rear_top, x_front_top = 0.285, 0.220

    # Side perimeter rails (bottom, 2 mid wires, top rim) + corner & vertical side struts
    for sgn in (-1.0, 1.0):
        for frac, thick in ((0.0, 0.020), (0.34, 0.012), (0.68, 0.012), (1.0, 0.022)):
            xr = sgn * (x_rear_bot + frac * (x_rear_top - x_rear_bot))
            xf = sgn * (x_front_bot + frac * (x_front_top - x_front_bot))
            yr = y_floor + frac * (y_top_rear - y_floor)
            yf = y_floor + frac * (y_top_front - y_floor)
            m.add_curved_strip([(xr, yr, z_rear), (xf, yf, z_front)], width=thick, thickness=thick, up_hint=(0.0, 1.0, 0.0), uv=chrome_uv)
        # 4 vertical wire ribs along each side (rear corner, 2 mid ribs, front corner)
        for z_frac, thick in ((0.0, 0.020), (0.35, 0.012), (0.68, 0.012), (1.0, 0.020)):
            z_p = z_rear + z_frac * (z_front - z_rear)
            xb = sgn * (x_rear_bot + z_frac * (x_front_bot - x_rear_bot))
            xt = sgn * (x_rear_top + z_frac * (x_front_top - x_rear_top))
            yt = y_top_rear + z_frac * (y_top_front - y_top_rear)
            m.add_curved_strip([(xb, y_floor, z_p), (xt, yt, z_p)], width=thick, thickness=thick, up_hint=(0.0, 0.0, 1.0), uv=chrome_uv)

    # Front nose horizontal wires (reaching exact Z=+0.490) + 2 vertical front grille wires
    for frac, thick in ((0.0, 0.020), (0.35, 0.012), (0.68, 0.012), (1.0, 0.020)):
        xf = x_front_bot + frac * (x_front_top - x_front_bot)
        yf = y_floor + frac * (y_top_front - y_floor)
        m.add_box(0.0, yf, z_front, xf * 2.0, thick, thick, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)
    for fx_bar in (-0.075, 0.075):
        m.add_box(fx_bar, (y_floor + y_top_front) * 0.5, z_front, 0.012, y_top_front - y_floor, 0.012, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)

    # Open basket floor cross-bars + rear basket wire gate
    for z_frac in (0.0, 0.25, 0.50, 0.75):
        z_p = z_rear + z_frac * (z_front - z_rear)
        xw = (x_rear_bot + z_frac * (x_front_bot - x_rear_bot)) * 2.0
        m.add_box(0.0, y_floor, z_p, xw, 0.014, 0.014, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)
    m.add_box(0.0, y_top_rear, z_rear, x_rear_top * 2.0, 0.022, 0.022, uv_top=red_uv, uv_front=red_uv, uv_side=red_uv)
    # Hinged red-trimmed child-seat flap inside rear of basket
    m.add_beveled_box(0.0, 0.175, -0.240, 0.510, 0.024, 0.180, bevel=0.006, uv_top=red_uv, uv_front=red_uv, uv_side=red_uv)
    m.add_box(0.0, 0.275, -0.155, 0.510, 0.190, 0.016, uv_top=chrome_uv, uv_front=chrome_uv, uv_side=chrome_uv)

    # Molded red push-handle bar reaching exact X=+-0.310, Y=+0.480, Z=-0.490
    m.add_cylinder_x(
        0.0,
        0.462,
        -0.472,
        0.018,
        0.018,
        0.620,
        segments=8,
        cap_uv_scale=0.16,
        wrap_uv_x=(0.03, 0.47),
        wrap_uv_y=(0.97, 0.53),
        cap_uv_center=(0.25, 0.75),
    )
    return m


def build_copy_machine() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.080 x 1.180 x 0.780m (X: -0.540..+0.540, Y: -0.590..+0.590, Z: -0.390..+0.390)
    # texture: prop_copy_machine.png
    beige_uv = uv_rect(0.03, 0.03, 0.47, 0.47)
    panel_uv = uv_rect(0.52, 0.02, 0.98, 0.48)
    grey_uv = uv_rect(0.03, 0.53, 0.47, 0.97)
    paper_uv = uv_rect(0.54, 0.54, 0.96, 0.96)

    # 4 caster wheels touching exact Y=-0.590
    for cx_w in (-0.30, 0.30):
        for cz_w in (-0.28, 0.26):
            m.add_cylinder_x(
                cx_w,
                -0.558,
                cz_w,
                0.032,
                0.032,
                0.048,
                segments=8,
                cap_uv_scale=0.10,
                wrap_uv_x=(0.03, 0.47),
                wrap_uv_y=(0.97, 0.53),
                cap_uv_center=(0.25, 0.75),
            )
    # Grey rolling lower supply cabinet base (Y: -0.528..+0.002, Z: -0.365..+0.335)
    m.add_beveled_box(0.0, -0.263, -0.015, 0.740, 0.530, 0.700, bevel=0.016, uv_top=grey_uv, uv_front=grey_uv, uv_side=grey_uv)
    # 2 recessed/protruding front paper-drawer face plates + handle strips
    for dy_d in (-0.135, -0.390):
        m.add_beveled_box(0.0, dy_d, 0.345, 0.650, 0.215, 0.024, bevel=0.006, uv_top=grey_uv, uv_front=grey_uv, uv_side=grey_uv)
        m.add_box(0.0, dy_d + 0.045, 0.362, 0.240, 0.030, 0.014, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    # Beveled beige copier mid-body (Y: +0.002..+0.452, Z: -0.375..+0.345)
    m.add_beveled_box(0.0, 0.227, -0.015, 0.760, 0.450, 0.720, bevel=0.018, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    # Rear cooling louver bulkhead reaching exact Z=-0.390
    m.add_box(0.0, 0.140, -0.380, 0.640, 0.480, 0.020, uv_top=grey_uv, uv_front=grey_uv, uv_back=grey_uv, uv_side=grey_uv)
    # Angled front control panel bezel reaching exact Z=+0.390
    m.add_sloped_prism(
        0.0,
        0.345,
        0.345,
        0.560,
        0.560,
        0.125,
        0.068,
        0.090,
        top_sx_back=0.540,
        top_sx_front=0.540,
        uv_top=panel_uv,
        uv_front=panel_uv,
        uv_side=grey_uv,
    )
    # 2 stepped protruding paper input trays on +X reaching exact X=+0.540 + stacked white paper sheets
    for ty in (0.180, 0.040):
        m.add_beveled_box(0.450, ty, 0.0, 0.180, 0.034, 0.460, bevel=0.008, uv_top=grey_uv, uv_front=grey_uv, uv_side=grey_uv)
        m.add_box(0.440, ty + 0.028, 0.0, 0.150, 0.024, 0.410, uv_top=paper_uv, uv_front=paper_uv, uv_side=paper_uv)
    # Angled output catch tray on -X reaching exact X=-0.540 + printed white paper lip
    m.add_beveled_box(-0.450, 0.255, 0.0, 0.180, 0.030, 0.440, bevel=0.007, uv_top=grey_uv, uv_front=grey_uv, uv_side=grey_uv)
    m.add_box(-0.445, 0.278, 0.0, 0.155, 0.016, 0.360, uv_top=paper_uv, uv_front=paper_uv, uv_side=paper_uv)
    # Raised hinged ADF automatic document feeder / scanner lid on top reaching exact Y=+0.590
    m.add_beveled_box(0.0, 0.520, -0.020, 0.720, 0.140, 0.680, bevel=0.022, uv_top=beige_uv, uv_front=beige_uv, uv_side=beige_uv)
    m.add_box(-0.140, 0.565, -0.020, 0.340, 0.026, 0.440, uv_top=paper_uv, uv_front=paper_uv, uv_side=paper_uv)
    return m


def build_mall_bench() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.800 x 0.780 x 0.660m (X: -0.900..+0.900, Y: -0.390..+0.390, Z: -0.330..+0.330)
    # texture: prop_mall_bench.png
    wood_uv = uv_rect(0.03, 0.03, 0.97, 0.47)
    iron_uv = uv_rect(0.03, 0.53, 0.97, 0.97)

    # 3 sculpted dark cast-iron S-profile support frames (left, center, right)
    for fx in (-0.845, 0.0, 0.845):
        # Front leg curving back into horizontal seat cradle
        m.add_curved_strip(
            [(fx, -0.375, 0.255), (fx, -0.045, 0.270), (fx, -0.045, -0.185)],
            width=0.036,
            thickness=0.046,
            up_hint=(1.0, 0.0, 0.0),
            uv=iron_uv,
        )
        # Rear leg sweeping upward into angled backrest spine
        m.add_curved_strip(
            [(fx, -0.375, -0.260), (fx, -0.045, -0.195), (fx, 0.165, -0.245), (fx, 0.360, -0.300)],
            width=0.036,
            thickness=0.046,
            up_hint=(1.0, 0.0, 0.0),
            uv=iron_uv,
        )
        # Foot pads resting flat on exact Y=-0.390 + lower iron stretcher
        m.add_box(fx, -0.378, 0.255, 0.062, 0.024, 0.075, uv_top=iron_uv, uv_front=iron_uv, uv_side=iron_uv)
        m.add_box(fx, -0.378, -0.260, 0.062, 0.024, 0.075, uv_top=iron_uv, uv_front=iron_uv, uv_side=iron_uv)
        m.add_box(fx, -0.245, -0.005, 0.030, 0.028, 0.480, uv_top=iron_uv, uv_front=iron_uv, uv_side=iron_uv)

    # Curved cast-iron end armrests on left & right reaching exact X=+-0.900
    for ax in (-0.875, 0.875):
        m.add_curved_strip(
            [(ax, 0.175, -0.245), (ax, 0.160, 0.220), (ax, 0.095, 0.265), (ax, -0.045, 0.265)],
            width=0.036,
            thickness=0.050,
            up_hint=(1.0, 0.0, 0.0),
            uv=iron_uv,
        )

    # 4 separate beveled wooden seat slats with crisp visible air gaps (front slat reaches exact Z=+0.330)
    for sz_pos in (0.2775, 0.1325, -0.0125, -0.1575):
        m.add_beveled_box(0.0, -0.008, sz_pos, 1.760, 0.036, 0.105, bevel=0.008, uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv)

    # 3 separate tilted beveled wooden backrest slats with air gaps reaching exact Y=+0.390 & Z=-0.330
    back_slats = [
        (0.060, -0.195, -0.225, 0.105),
        (0.185, -0.240, -0.270, 0.100),
        (0.300, -0.285, -0.330, 0.090),
    ]
    for y_bot, z_bot, z_top, h_slat in back_slats:
        m.add_sloped_prism(
            0.0,
            y_bot,
            z_bot,
            1.760,
            1.760,
            h_slat,
            h_slat,
            0.036,
            top_z_back=z_top,
            top_z_front=z_top + 0.036,
            uv_top=wood_uv,
            uv_front=wood_uv,
            uv_back=wood_uv,
            uv_side=wood_uv,
        )
    return m


def build_mall_fountain() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.500 x 1.350 x 2.500m (X: -1.250..+1.250, Y: -0.675..+0.675, Z: -1.250..+1.250)
    # texture: prop_mall_fountain.png
    foam_uv = uv_rect(0.54, 0.54, 0.96, 0.96)

    # Wide octagonal stone outer basin (exact 2.500m diameter, beveled terrazzo ledge, teal frieze, turquoise pool)
    m.add_octagonal_basin(
        0.0,
        -0.675,
        0.0,
        r_outer=1.250,
        r_inner=0.980,
        h_wall=0.470,
        bevel=0.055,
        segments=8,
        water_y=-0.285,
        stone_uv_x=(0.03, 0.47),
        stone_uv_y=(0.47, 0.03),
        frieze_uv_x=(0.52, 0.98),
        frieze_uv_y=(0.48, 0.02),
        water_uv_center=(0.25, 0.75),
        water_uv_scale=0.20,
    )
    # Stepped octagonal central stone pedestal rising from basin floor
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.560, 0.460, 0.47),
            (-0.310, 0.440, 0.36),
            (-0.240, 0.320, 0.28),
            (-0.160, 0.230, 0.22),
            (0.140, 0.200, 0.12),
            (0.205, 0.260, 0.05),
        ],
        segments=8,
        wrap_uv_x=(0.03, 0.47),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.25, 0.25),
        cap_top_uv_scale=0.14,
    )
    # Flared scalloped octagonal upper bowl w/ rolled rim & recessed turquoise upper pool
    m.add_lathe(
        0.0,
        0.0,
        [
            (0.190, 0.240, 0.46),
            (0.275, 0.460, 0.30),
            (0.375, 0.580, 0.12),
            (0.420, 0.580, 0.04),
            (0.420, 0.530, 0.04),
            (0.355, 0.495, 0.20),
        ],
        segments=8,
        wrap_uv_x=(0.03, 0.47),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.25, 0.75),
        cap_top_uv_scale=0.20,
    )
    # Sculpted bubbling foam water-jet crown plume reaching exact Y=+0.675
    m.add_lathe(
        0.0,
        0.0,
        [
            (0.355, 0.135, 0.95),
            (0.470, 0.095, 0.80),
            (0.575, 0.175, 0.68),
            (0.640, 0.145, 0.60),
            (0.675, 0.045, 0.55),
        ],
        segments=8,
        wrap_uv_x=(0.54, 0.96),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.75, 0.75),
        cap_top_uv_scale=0.18,
    )
    # 4 arched cascading foam water streams spilling from upper bowl down to lower turquoise pool
    for k in range(4):
        ang = (k + 0.5) * (math.tau / 4.0)
        ca, sa = math.cos(ang), math.sin(ang)
        m.add_curved_strip(
            [
                (ca * 0.54, 0.400, sa * 0.54),
                (ca * 0.69, 0.300, sa * 0.69),
                (ca * 0.77, 0.060, sa * 0.77),
                (ca * 0.81, -0.285, sa * 0.81),
            ],
            width=0.115,
            thickness=0.045,
            up_hint=(0.0, 1.0, 0.0),
            uv=foam_uv,
        )
    return m


# =============================================================================
# SPRINT 4: 6 NATURAL CLIMB / BRIDGE OBJECTS + 2 CENTRAL VERTICAL LANDMARKS
# (8 NEW SCULPTED MODELS -> 61 TOTAL)
# =============================================================================


def build_skateboard_ramp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.72 x 0.42 x 1.40m (X: -0.36..+0.36, Y: -0.21..+0.21, Z: -0.70..+0.70)
    # texture: prop_skateboard_90s.png
    # Low tail rests at Y=-0.21 at +Z (+0.70) and rises smoothly to Y=+0.21 at -Z (-0.70).
    ply_uv = uv_rect(0.65, 0.505, 0.97, 0.545)
    metal_uv = uv_rect(0.65, 0.56, 0.97, 0.72)

    # 6 deck stations from high kicknose (-Z=-0.70) to low kicktail (+Z=+0.70):
    # (z, half_w, y_top, y_bot)
    stations = [
        (-0.700, 0.160, 0.210, 0.178),   # high kicknose tip (exact Y=+0.21, Z=-0.70)
        (-0.520, 0.310, 0.145, 0.111),   # nose curve
        (-0.340, 0.360, 0.095, 0.061),   # front truck shoulder (exact X=+-0.36)
        (0.340, 0.360, -0.088, -0.122),  # rear truck shoulder (exact X=+-0.36)
        (0.520, 0.310, -0.135, -0.169),  # tail curve
        (0.700, 0.160, -0.178, -0.210),  # low kicktail tip (exact Y=-0.21, Z=+0.70)
    ]

    for i in range(len(stations) - 1):
        z0, hw0, yt0, yb0 = stations[i]      # closer to -Z (high)
        z1, hw1, yt1, yb1 = stations[i + 1]  # closer to +Z (low)
        t0 = (z0 + 0.700) / 1.400
        t1 = (z1 + 0.700) / 1.400
        # Map grip tape smoothly from v=0.03 (-Z) to v=0.47 (+Z)
        seg_grip_uv = uv_rect(0.03, 0.03 + t0 * 0.44, 0.97, 0.03 + t1 * 0.44)
        # Map underside graphic smoothly (add_hex bottom quad maps -Z -> v1, +Z -> v0)
        seg_graph_uv = uv_rect(0.03, 0.97 - t1 * 0.44, 0.59, 0.97 - t0 * 0.44)

        m.add_hex(
            (-hw0, yb0, z0),
            (hw0, yb0, z0),
            (hw1, yb1, z1),
            (-hw1, yb1, z1),
            (-hw0, yt0, z0),
            (hw0, yt0, z0),
            (hw1, yt1, z1),
            (-hw1, yt1, z1),
            uv_top=seg_grip_uv,
            uv_bottom=seg_graph_uv,
            uv_side=ply_uv,
            uv_front=ply_uv,
            uv_back=ply_uv,
        )

    # Helper for linear underside height along mid-deck (z in [-0.34, +0.34])
    def mid_deck_ybot(z: float) -> float:
        t = (z - (-0.340)) / 0.680
        return 0.061 + t * (-0.122 - 0.061)

    # Two sculpted cast-aluminum trucks + 4 chunky red urethane wheels underneath
    # Rear wheels touch exact Y=-0.210 (-0.158 - 0.052 = -0.210)
    trucks = [
        (-0.310, -0.022, -0.285),  # (z_base, y_axle, z_axle) front truck
        (0.240, -0.158, 0.265),    # rear truck (grounded wheels)
    ]
    wheel_r = 0.052
    wheel_w = 0.072
    for z_base, y_axle, z_axle in trucks:
        zb0, zb1 = z_base - 0.085, z_base + 0.085
        yb_back = mid_deck_ybot(zb0)
        yb_front = mid_deck_ybot(zb1)
        # Angled truck mounting baseplate flush against deck underside
        m.add_hex(
            (-0.072, yb_back - 0.020, zb0),
            (0.072, yb_back - 0.020, zb0),
            (0.072, yb_front - 0.020, zb1),
            (-0.072, yb_front - 0.020, zb1),
            (-0.072, yb_back + 0.002, zb0),
            (0.072, yb_back + 0.002, zb0),
            (0.072, yb_front + 0.002, zb1),
            (-0.072, yb_front + 0.002, zb1),
            uv_top=metal_uv,
            uv_front=metal_uv,
            uv_side=metal_uv,
            uv_back=metal_uv,
            uv_bottom=metal_uv,
        )
        # Tapered cast-aluminum kingpin/hanger descending from baseplate to axle
        y_top_h = mid_deck_ybot(z_base) - 0.016
        m.add_hex(
            (-0.185, y_axle - 0.014, z_axle - 0.016),
            (0.185, y_axle - 0.014, z_axle - 0.016),
            (0.185, y_axle - 0.014, z_axle + 0.016),
            (-0.185, y_axle - 0.014, z_axle + 0.016),
            (-0.048, y_top_h, z_base - 0.042),
            (0.048, y_top_h, z_base - 0.042),
            (0.048, y_top_h, z_base + 0.042),
            (-0.048, y_top_h, z_base + 0.042),
            uv_top=metal_uv,
            uv_front=metal_uv,
            uv_side=metal_uv,
            uv_back=metal_uv,
            uv_bottom=metal_uv,
        )
        # Steel X-axis axle rod
        m.add_cylinder_x(
            0.0,
            y_axle,
            z_axle,
            0.012,
            0.012,
            0.540,
            segments=6,
            cap_uv_scale=0.04,
            wrap_uv_x=(0.66, 0.96),
            wrap_uv_y=(0.71, 0.57),
            cap_uv_center=(0.81, 0.64),
        )
        # Left & right chunky red urethane skate wheels (8-sided)
        for wx in (-0.235, 0.235):
            m.add_cylinder_x(
                wx,
                y_axle,
                z_axle,
                wheel_r,
                wheel_r,
                wheel_w,
                segments=8,
                cap_uv_scale=0.09,
                wrap_uv_x=(0.66, 0.96),
                wrap_uv_y=(0.97, 0.78),
                cap_uv_center=(0.81, 0.875),
            )
    return m


def build_book_steps() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.96 x 0.42 x 1.26m (X: -0.48..+0.48, Y: -0.21..+0.21, Z: -0.63..+0.63)
    # texture: prop_book_steps.png
    # 3-step natural staircase rising from +Z (+0.63, low Y=-0.21..-0.07) to -Z (-0.63, high Y=+0.21).
    crimson_uv = uv_rect(0.03, 0.03, 0.47, 0.34)
    navy_uv = uv_rect(0.53, 0.03, 0.97, 0.34)
    emerald_uv = uv_rect(0.03, 0.40, 0.47, 0.72)
    ochre_uv = uv_rect(0.53, 0.40, 0.97, 0.72)
    pages_uv = uv_rect(0.03, 0.78, 0.97, 0.97)

    def add_hardcover_book(
        cx: float,
        y_bot: float,
        cz: float,
        sx: float,
        sy: float,
        sz: float,
        yaw: float,
        cover_uv: UVQuad,
        spine_side: str = "front",
    ) -> None:
        """Sculpted hardcover textbook: overhanging top/bottom boards, recessed page block & raised spine."""
        cov_h = min(0.012, sy * 0.20)
        page_h = sy - 2.0 * cov_h
        inset = 0.018
        c, s = math.cos(yaw), math.sin(yaw)

        def rot(lx: float, ly: float, lz: float) -> Vec3:
            return (cx + lx * c + lz * s, ly, cz - lx * s + lz * c)

        # Bottom hardcover board
        m.add_rotated_box_y(
            cx,
            y_bot + cov_h * 0.5,
            cz,
            sx,
            cov_h,
            sz,
            yaw,
            uv_top=cover_uv,
            uv_front=cover_uv,
            uv_side=cover_uv,
            uv_back=cover_uv,
            uv_bottom=cover_uv,
        )
        # Top hardcover board
        m.add_rotated_box_y(
            cx,
            y_bot + sy - cov_h * 0.5,
            cz,
            sx,
            cov_h,
            sz,
            yaw,
            uv_top=cover_uv,
            uv_front=cover_uv,
            uv_side=cover_uv,
            uv_back=cover_uv,
            uv_bottom=cover_uv,
        )
        # Recessed cream page block (3 open edges recessed by `inset`, spine edge flush; omit hidden top/bot)
        hx, hz = sx * 0.5, sz * 0.5
        px0 = -hx if spine_side == "left" else -hx + inset
        px1 = hx if spine_side == "right" else hx - inset
        pz0 = -hz if spine_side == "back" else -hz + inset
        pz1 = hz if spine_side == "front" else hz - inset
        py0, py1 = y_bot + cov_h, y_bot + cov_h + page_h

        p000 = rot(px0, py0, pz0)
        p100 = rot(px1, py0, pz0)
        p110 = rot(px1, py1, pz0)
        p010 = rot(px0, py1, pz0)
        p001 = rot(px0, py0, pz1)
        p101 = rot(px1, py0, pz1)
        p111 = rot(px1, py1, pz1)
        p011 = rot(px0, py1, pz1)

        m.add_quad(p001, p101, p111, p011, *(cover_uv if spine_side == "front" else pages_uv))
        m.add_quad(p100, p000, p010, p110, *(cover_uv if spine_side == "back" else pages_uv))
        m.add_quad(p000, p001, p011, p010, *(cover_uv if spine_side == "left" else pages_uv))
        m.add_quad(p101, p100, p110, p111, *(cover_uv if spine_side == "right" else pages_uv))

        # Distinct raised rounded spine strip along the bound edge (keeps outer AABB exact)
        sp_t = 0.016
        if spine_side == "front":
            scx, scz = rot(0.0, 0.0, hz - sp_t * 0.5)[0], rot(0.0, 0.0, hz - sp_t * 0.5)[2]
            m.add_rotated_box_y(scx, y_bot + sy * 0.5, scz, sx - 0.004, sy - 0.004, sp_t, yaw, uv_top=cover_uv, uv_front=cover_uv, uv_side=cover_uv, uv_back=cover_uv)
        elif spine_side == "back":
            scx, scz = rot(0.0, 0.0, -hz + sp_t * 0.5)[0], rot(0.0, 0.0, -hz + sp_t * 0.5)[2]
            m.add_rotated_box_y(scx, y_bot + sy * 0.5, scz, sx - 0.004, sy - 0.004, sp_t, yaw, uv_top=cover_uv, uv_front=cover_uv, uv_side=cover_uv, uv_back=cover_uv)
        elif spine_side == "left":
            scx, scz = rot(-hx + sp_t * 0.5, 0.0, 0.0)[0], rot(-hx + sp_t * 0.5, 0.0, 0.0)[2]
            m.add_rotated_box_y(scx, y_bot + sy * 0.5, scz, sp_t, sy - 0.004, sz - 0.004, yaw, uv_top=cover_uv, uv_front=cover_uv, uv_side=cover_uv, uv_back=cover_uv)
        else:  # right
            scx, scz = rot(hx - sp_t * 0.5, 0.0, 0.0)[0], rot(hx - sp_t * 0.5, 0.0, 0.0)[2]
            m.add_rotated_box_y(scx, y_bot + sy * 0.5, scz, sp_t, sy - 0.004, sz - 0.004, yaw, uv_top=cover_uv, uv_front=cover_uv, uv_side=cover_uv, uv_back=cover_uv)

    # Step 1 (low at +Z, Y: -0.21..-0.07, reaching exact X=-0.48, Z=+0.63)
    add_hardcover_book(-0.010, -0.210, 0.365, 0.940, 0.070, 0.530, 0.000, crimson_uv, "front")
    add_hardcover_book(0.015, -0.140, 0.355, 0.840, 0.070, 0.450, 0.060, ochre_uv, "left")

    # Step 2 (middle, Y: -0.21..+0.07, reaching exact X=+0.48)
    add_hardcover_book(0.015, -0.210, -0.020, 0.930, 0.140, 0.440, 0.000, navy_uv, "right")
    add_hardcover_book(-0.010, -0.070, -0.015, 0.860, 0.140, 0.420, -0.065, emerald_uv, "front")

    # Step 3 (high at -Z, Y: -0.21..+0.21, reaching exact Z=-0.63 and flat top Y=+0.21)
    add_hardcover_book(0.000, -0.210, -0.405, 0.940, 0.140, 0.450, 0.000, emerald_uv, "left")
    add_hardcover_book(0.008, -0.070, -0.395, 0.850, 0.140, 0.400, 0.055, crimson_uv, "right")
    add_hardcover_book(0.000, 0.070, -0.410, 0.920, 0.140, 0.440, 0.000, navy_uv, "front")
    return m


def build_binder_ramp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.92 x 0.34 x 1.16m (X: -0.46..+0.46, Y: -0.17..+0.17, Z: -0.58..+0.58)
    # texture: prop_binder_office.png
    # Low front lip at Y=-0.17, Z=+0.58; high spine ridge at Y=+0.17, Z=-0.58.
    cover_uv = uv_rect(0.03, 0.03, 0.97, 0.47)
    burgundy_uv = uv_rect(0.03, 0.53, 0.47, 0.72)
    manila_uv = uv_rect(0.03, 0.78, 0.47, 0.97)
    chrome_uv = uv_rect(0.53, 0.53, 0.97, 0.72)
    pages_uv = uv_rect(0.53, 0.78, 0.97, 0.97)

    # Stepped messy stack of 3 manila folders propping up the rear (-Z) end on Y=-0.170
    m.add_box(0.0, -0.158, -0.295, 0.860, 0.024, 0.550, uv_top=manila_uv, uv_front=manila_uv, uv_side=manila_uv)
    # Left protruding manila index tab reaching exact X=-0.460
    m.add_box(-0.445, -0.158, -0.360, 0.030, 0.020, 0.210, uv_top=manila_uv, uv_front=manila_uv, uv_side=manila_uv)
    # Mid slightly askew manila folder + right protruding tab
    m.add_rotated_box_y(0.008, -0.134, -0.310, 0.830, 0.024, 0.500, 0.042, uv_top=manila_uv, uv_front=manila_uv, uv_side=manila_uv)
    m.add_box(0.442, -0.134, -0.250, 0.036, 0.020, 0.200, uv_top=manila_uv, uv_front=manila_uv, uv_side=manila_uv)
    # Upper prop manila folder
    m.add_box(-0.008, -0.110, -0.355, 0.820, 0.024, 0.410, uv_top=manila_uv, uv_front=manila_uv, uv_side=manila_uv)

    # Bottom binder cover propped gently over the folder stack down to floor at +Z (Y=-0.170)
    m.add_hex(
        (-0.445, -0.098, -0.560),
        (0.445, -0.098, -0.560),
        (0.445, -0.170, 0.560),
        (-0.445, -0.170, 0.560),
        (-0.445, -0.078, -0.560),
        (0.445, -0.078, -0.560),
        (0.445, -0.150, 0.560),
        (-0.445, -0.150, 0.560),
        uv_top=burgundy_uv,
        uv_bottom=cover_uv,
        uv_side=burgundy_uv,
        uv_front=burgundy_uv,
        uv_back=burgundy_uv,
    )

    # Cream paper wedge tucked cleanly between bottom cover and sloped upper cover
    m.add_hex(
        (-0.425, -0.078, -0.530),
        (0.425, -0.078, -0.530),
        (0.425, -0.150, 0.515),
        (-0.425, -0.150, 0.515),
        (-0.425, 0.136, -0.530),
        (0.425, 0.136, -0.530),
        (0.425, -0.138, 0.515),
        (-0.425, -0.138, 0.515),
        uv_top=pages_uv,
        uv_bottom=pages_uv,
        uv_side=pages_uv,
        uv_front=pages_uv,
        uv_back=pages_uv,
    )
    # 2 thin protruding fanned paper layers jutting out slightly on sides & front for papery silhouette
    m.add_hex(
        (-0.446, 0.040, -0.490),
        (0.438, 0.040, -0.490),
        (0.438, -0.144, 0.545),
        (-0.446, -0.144, 0.545),
        (-0.446, 0.056, -0.490),
        (0.438, 0.056, -0.490),
        (0.438, -0.132, 0.545),
        (-0.446, -0.132, 0.545),
        uv_top=pages_uv,
        uv_bottom=pages_uv,
        uv_side=pages_uv,
        uv_front=pages_uv,
        uv_back=pages_uv,
    )
    m.add_hex(
        (-0.435, 0.095, -0.505),
        (0.448, 0.095, -0.505),
        (0.448, -0.138, 0.530),
        (-0.435, -0.138, 0.530),
        (-0.435, 0.111, -0.505),
        (0.448, 0.111, -0.505),
        (0.448, -0.126, 0.530),
        (-0.435, -0.126, 0.530),
        uv_top=pages_uv,
        uv_bottom=pages_uv,
        uv_side=pages_uv,
        uv_front=pages_uv,
        uv_back=pages_uv,
    )

    # Crisp sloped upper corporate navy binder cover (exact X=+-0.46, Y=-0.17..+0.17, Z=-0.56..+0.58)
    # Lower overhanging rim + upper beveled face for crisp PS1 specular edge
    m.add_hex(
        (-0.460, 0.142, -0.560),
        (0.460, 0.142, -0.560),
        (0.460, -0.170, 0.580),
        (-0.460, -0.170, 0.580),
        (-0.460, 0.158, -0.560),
        (0.460, 0.158, -0.560),
        (0.460, -0.154, 0.580),
        (-0.460, -0.154, 0.580),
        uv_top=burgundy_uv,
        uv_bottom=burgundy_uv,
        uv_side=burgundy_uv,
        uv_front=burgundy_uv,
        uv_back=burgundy_uv,
    )
    m.add_hex(
        (-0.460, 0.158, -0.560),
        (0.460, 0.158, -0.560),
        (0.460, -0.154, 0.580),
        (-0.460, -0.154, 0.580),
        (-0.446, 0.170, -0.548),
        (0.446, 0.170, -0.548),
        (0.446, -0.142, 0.568),
        (-0.446, -0.142, 0.568),
        uv_top=cover_uv,
        uv_bottom=burgundy_uv,
        uv_side=cover_uv,
        uv_front=cover_uv,
        uv_back=burgundy_uv,
    )

    # Curved burgundy binder spine wrapping the high -Z back
    m.add_hex(
        (-0.456, -0.098, -0.574),
        (0.456, -0.098, -0.574),
        (0.456, -0.098, -0.552),
        (-0.456, -0.098, -0.552),
        (-0.456, 0.158, -0.574),
        (0.456, 0.158, -0.574),
        (0.456, 0.158, -0.552),
        (-0.456, 0.158, -0.552),
        uv_top=burgundy_uv,
        uv_front=burgundy_uv,
        uv_back=burgundy_uv,
        uv_side=burgundy_uv,
        uv_bottom=burgundy_uv,
    )
    # Gleaming silver chrome 3-ring spine plate along the high -Z ridge
    m.add_box(0.0, 0.055, -0.568, 0.680, 0.145, 0.016, uv_top=chrome_uv, uv_front=chrome_uv, uv_back=chrome_uv, uv_side=chrome_uv)
    # 3 sculpted chrome D-rings curving neatly out to exact Z=-0.580 (and Y <= +0.168)
    for rx in (-0.240, 0.0, 0.240):
        m.add_curved_strip(
            [
                (rx, 0.005, -0.555),
                (rx, 0.035, -0.572),
                (rx, 0.125, -0.572),
                (rx, 0.155, -0.545),
            ],
            width=0.016,
            thickness=0.016,
            up_hint=(1.0, 0.0, 0.0),
            uv=chrome_uv,
        )
    return m


def build_ruler_bridge() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.30 x 0.06 x 0.68m (X: -0.65..+0.65, Y: -0.03..+0.03, Z: -0.34..+0.34)
    # texture: prop_ruler_wood.png
    # Horizontal sculpted maple drafting yardstick spanning X [-0.65..+0.65], brass bevel along +Z.
    wood_uv = uv_rect(0.03, 0.71, 0.97, 0.82)
    brass_uv = uv_rect(0.03, 0.86, 0.97, 0.97)

    # Contoured Z cross-section stations for the wooden body (X: -0.622..+0.622):
    # (z, y_top, y_bot) from rear -Z=-0.340 to front brass seam Z=+0.285
    z_profile = [
        (-0.340, 0.016, -0.030),  # rear top bevel lip (exact Z=-0.340)
        (-0.312, 0.030, -0.030),  # rear flat deck shoulder (exact Y=+0.030)
        (-0.095, 0.030, -0.030),  # outer edge of center finger-grip groove
        (-0.055, 0.015, -0.030),  # recessed groove floor -Z
        (0.055, 0.015, -0.030),   # recessed groove floor +Z
        (0.095, 0.030, -0.030),   # front flat deck shoulder (exact Y=+0.030)
        (0.205, 0.030, -0.030),   # start of sloped drafting bevel
        (0.285, 0.008, -0.030),   # wood-to-brass inlay seam
    ]
    z_min_w, z_max_w = -0.340, 0.285
    z_span_w = z_max_w - z_min_w
    x_wood = 0.624

    for i in range(len(z_profile) - 1):
        z0, yt0, yb0 = z_profile[i]
        z1, yt1, yb1 = z_profile[i + 1]
        t0 = (z0 - z_min_w) / z_span_w
        t1 = (z1 - z_min_w) / z_span_w
        # Smoothly slice ruler_top_uv (0.02..0.98, 0.02..0.66) across Z so both tick edges align!
        seg_top_uv = uv_rect(0.02, 0.02 + t0 * 0.64, 0.98, 0.02 + t1 * 0.64)
        m.add_hex(
            (-x_wood, yb0, z0),
            (x_wood, yb0, z0),
            (x_wood, yb1, z1),
            (-x_wood, yb1, z1),
            (-x_wood, yt0, z0),
            (x_wood, yt0, z0),
            (x_wood, yt1, z1),
            (-x_wood, yt1, z1),
            uv_top=seg_top_uv,
            uv_bottom=wood_uv,
            uv_side=wood_uv,
            uv_front=wood_uv,
            uv_back=wood_uv,
        )

    # Separate inlaid beveled gleaming brass straight-edge strip running full length along +Z (exact Z=+0.340)
    m.add_hex(
        (-0.650, -0.030, 0.275),
        (0.650, -0.030, 0.275),
        (0.650, -0.028, 0.340),
        (-0.650, -0.028, 0.340),
        (-0.650, 0.011, 0.275),
        (0.650, 0.011, 0.275),
        (0.650, -0.010, 0.340),
        (-0.650, -0.010, 0.340),
        uv_top=brass_uv,
        uv_bottom=brass_uv,
        uv_side=brass_uv,
        uv_front=brass_uv,
        uv_back=brass_uv,
    )

    # Left & right brass end-cap binding clips reaching exact X=+-0.650 + tiny brass rivet studs
    for sgn in (-1.0, 1.0):
        ex = sgn * 0.634
        m.add_beveled_box(
            ex,
            0.0,
            -0.030,
            0.032,
            0.060,
            0.618,
            bevel=0.006,
            uv_top=brass_uv,
            uv_front=brass_uv,
            uv_side=brass_uv,
            uv_back=brass_uv,
            uv_bottom=brass_uv,
        )
        for rz in (-0.210, 0.145):
            m.add_cylinder(
                sgn * 0.634,
                0.027,
                rz,
                0.012,
                0.010,
                0.006,
                segments=6,
                cap_uv_scale=0.04,
                wrap_uv_x=(0.03, 0.97),
                wrap_uv_y=(0.97, 0.86),
                cap_uv_center=(0.50, 0.915),
            )
    return m


def build_ironing_board() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 0.84 x 0.86 x 1.95m (X: -0.42..+0.42, Y: -0.43..+0.43, Z: -0.975..+0.975)
    # texture: prop_ironing_board.png
    # Low square heel at Y=-0.43, Z=+0.975 rising smoothly to high tapered nose at Y=+0.43, Z=-0.975.
    skirt_uv = uv_rect(0.03, 0.65, 0.97, 0.76)
    steel_uv = uv_rect(0.03, 0.81, 0.72, 0.97)

    def board_y_top(z: float) -> float:
        t = (z + 0.975) / 1.950
        return 0.430 - t * (0.430 - (-0.362))

    def board_y_bot(z: float) -> float:
        t = (z + 0.975) / 1.950
        return 0.366 - t * (0.366 - (-0.430))

    # 5 stations (4 segments) from high tapered nose (-Z=-0.975) to low square heel (+Z=+0.975)
    stations = [
        (-0.975, 0.100),  # classic rounded ironing-board nose (width 0.20m)
        (-0.680, 0.240),  # tapering shoulder (width 0.48m)
        (-0.220, 0.420),  # full board width (exact X=+-0.42m)
        (0.520, 0.420),   # full board body (exact X=+-0.42m)
        (0.975, 0.390),   # softly chamfered heel (width 0.78m)
    ]

    for i in range(len(stations) - 1):
        z0, hw0 = stations[i]
        z1, hw1 = stations[i + 1]
        t0 = (z0 + 0.975) / 1.950
        t1 = (z1 + 0.975) / 1.950
        seg_fabric_uv = uv_rect(0.02, 0.02 + t0 * 0.58, 0.98, 0.02 + t1 * 0.58)

        yt0, yb0 = board_y_top(z0), board_y_bot(z0)
        yt1, yb1 = board_y_top(z1), board_y_bot(z1)
        ym0, ym1 = yt0 - 0.022, yt1 - 0.022
        tw0, tw1 = hw0 * 0.88, hw1 * 0.88

        # Lower wrapped quilted fabric skirt + steel underside
        m.add_hex(
            (-hw0, yb0, z0),
            (hw0, yb0, z0),
            (hw1, yb1, z1),
            (-hw1, yb1, z1),
            (-hw0, ym0, z0),
            (hw0, ym0, z0),
            (hw1, ym1, z1),
            (-hw1, ym1, z1),
            uv_top=skirt_uv,
            uv_bottom=steel_uv,
            uv_side=skirt_uv,
            uv_front=skirt_uv,
            uv_back=skirt_uv,
        )
        # Upper beveled padded cotton deck crown
        m.add_hex(
            (-hw0, ym0, z0),
            (hw0, ym0, z0),
            (hw1, ym1, z1),
            (-hw1, ym1, z1),
            (-tw0, yt0, z0),
            (tw0, yt0, z0),
            (tw1, yt1, z1),
            (-tw1, yt1, z1),
            uv_top=seg_fabric_uv,
            uv_bottom=skirt_uv,
            uv_side=seg_fabric_uv,
            uv_front=seg_fabric_uv,
            uv_back=seg_fabric_uv,
        )

    # Crisscrossing tubular chrome X-frame legs underneath (strictly inside AABB, resting on Y=-0.430)
    for sgn in (-1.0, 1.0):
        # Strut A: high front mount -> rear floor foot
        m.add_curved_strip(
            [(sgn * 0.210, 0.165, -0.520), (sgn * 0.285, -0.405, 0.280)],
            width=0.026,
            thickness=0.026,
            up_hint=(1.0, 0.0, 0.0),
            uv=steel_uv,
        )
        # Strut B: rear underside mount -> front floor foot
        m.add_curved_strip(
            [(sgn * 0.245, -0.155, 0.280), (sgn * 0.285, -0.405, -0.520)],
            width=0.026,
            thickness=0.026,
            up_hint=(1.0, 0.0, 0.0),
            uv=steel_uv,
        )

    # 2 floor T-foot chrome crossbars + central X-pivot hinge crossbar
    m.add_box(0.0, -0.405, 0.280, 0.610, 0.026, 0.026, uv_top=steel_uv, uv_front=steel_uv, uv_side=steel_uv)
    m.add_box(0.0, -0.405, -0.520, 0.610, 0.026, 0.026, uv_top=steel_uv, uv_front=steel_uv, uv_side=steel_uv)
    m.add_box(0.0, -0.223, 0.030, 0.540, 0.022, 0.022, uv_top=steel_uv, uv_front=steel_uv, uv_side=steel_uv)

    # 4 dark rubber leg caps touching exact Y=-0.430 (-0.405 - 0.025 = -0.430)
    for fx in (-0.315, 0.315):
        for fz in (-0.520, 0.280):
            m.add_cylinder_x(
                fx,
                -0.405,
                fz,
                0.025,
                0.025,
                0.048,
                segments=6,
                cap_uv_scale=0.06,
                wrap_uv_x=(0.78, 0.97),
                wrap_uv_y=(0.97, 0.81),
                cap_uv_center=(0.875, 0.89),
            )

    # Wire iron-rest rack tucked neatly under the sloped heel
    m.add_curved_strip(
        [
            (-0.210, board_y_bot(0.560) - 0.010, 0.560),
            (-0.210, board_y_bot(0.870) - 0.022, 0.870),
            (0.210, board_y_bot(0.870) - 0.022, 0.870),
            (0.210, board_y_bot(0.560) - 0.010, 0.560),
        ],
        width=0.018,
        thickness=0.018,
        up_hint=(0.0, 1.0, 0.0),
        uv=steel_uv,
    )
    return m


def build_pallet_ramp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.15 x 0.46 x 1.45m (X: -0.575..+0.575, Y: -0.23..+0.23, Z: -0.725..+0.725)
    # texture: prop_pallet_wood.png
    # Sloped wooden shipping pallet rising smoothly from Y=-0.23 at Z=+0.725 up to Y=+0.23 at Z=-0.725.
    stringer_uv = uv_rect(0.03, 0.68, 0.97, 0.97)

    plank_thick = 0.034

    def deck_y_top(z: float) -> float:
        t = (z + 0.725) / 1.450
        return 0.230 - t * (0.230 - (-0.230 + plank_thick))

    def deck_y_bot(z: float) -> float:
        return deck_y_top(z) - plank_thick

    # 7 separate transverse pine top deck slats spanning full width X=-0.575..+0.575 w/ crisp 0.026m gaps
    n_planks = 7
    gap = 0.026
    plank_d = (1.450 - (n_planks - 1) * gap) / n_planks
    for i in range(n_planks):
        z0 = -0.725 + i * (plank_d + gap)
        z1 = z0 + plank_d
        t0 = (z0 + 0.725) / 1.450
        t1 = (z1 + 0.725) / 1.450
        seg_plank_uv = uv_rect(0.02, 0.02 + t0 * 0.61, 0.98, 0.02 + t1 * 0.61)
        yt0, yb0 = deck_y_top(z0), deck_y_bot(z0)
        yt1, yb1 = deck_y_top(z1), deck_y_bot(z1)
        m.add_hex(
            (-0.575, yb0, z0),
            (0.575, yb0, z0),
            (0.575, yb1, z1),
            (-0.575, yb1, z1),
            (-0.575, yt0, z0),
            (0.575, yt0, z0),
            (0.575, yt1, z1),
            (-0.575, yt1, z1),
            uv_top=seg_plank_uv,
            uv_bottom=stringer_uv,
            uv_side=stringer_uv,
            uv_front=stringer_uv,
            uv_back=stringer_uv,
        )

    # 3 sturdy longitudinal support stringer beams running underneath along the slope (X=-0.50, 0, +0.50)
    z_sb, z_sf = -0.710, 0.640
    for sx_c in (-0.500, 0.0, 0.500):
        hw = 0.042
        m.add_hex(
            (sx_c - hw, 0.075, z_sb),
            (sx_c + hw, 0.075, z_sb),
            (sx_c + hw, -0.230, z_sf),
            (sx_c - hw, -0.230, z_sf),
            (sx_c - hw, deck_y_bot(z_sb), z_sb),
            (sx_c + hw, deck_y_bot(z_sb), z_sb),
            (sx_c + hw, deck_y_bot(z_sf), z_sf),
            (sx_c - hw, deck_y_bot(z_sf), z_sf),
            uv_top=stringer_uv,
            uv_bottom=stringer_uv,
            uv_side=stringer_uv,
            uv_front=stringer_uv,
            uv_back=stringer_uv,
        )

    def stringer_y_bot(z: float) -> float:
        t = (z - z_sb) / (z_sf - z_sb)
        return 0.075 + t * (-0.230 - 0.075)

    # 3 bottom deck cross-slats bolted underneath the stringers along the slope
    for cz_bot in (-0.610, -0.140, 0.300):
        zb0, zb1 = cz_bot - 0.075, cz_bot + 0.075
        yt0 = stringer_y_bot(zb0)
        yt1 = stringer_y_bot(zb1)
        yb0 = max(-0.230, yt0 - 0.024)
        yb1 = max(-0.230, yt1 - 0.024)
        m.add_hex(
            (-0.560, yb0, zb0),
            (0.560, yb0, zb0),
            (0.560, yb1, zb1),
            (-0.560, yb1, zb1),
            (-0.560, yt0, zb0),
            (0.560, yt0, zb0),
            (0.560, yt1, zb1),
            (-0.560, yt1, zb1),
            uv_top=stringer_uv,
            uv_bottom=stringer_uv,
            uv_side=stringer_uv,
            uv_front=stringer_uv,
            uv_back=stringer_uv,
        )

    # 6 sturdy wooden prop block feet grounding the mid & rear of the pallet cleanly to exact Y=-0.230
    for bx in (-0.500, 0.0, 0.500):
        # Rear corner/center prop blocks (Z: -0.69..-0.53, Y: -0.230..+0.075)
        m.add_box(bx, -0.0775, -0.610, 0.095, 0.305, 0.150, uv_top=stringer_uv, uv_front=stringer_uv, uv_side=stringer_uv, uv_back=stringer_uv)
        # Mid prop blocks (Z: -0.21..-0.07, Y: -0.230..-0.045)
        m.add_box(bx, -0.1375, -0.140, 0.095, 0.185, 0.140, uv_top=stringer_uv, uv_front=stringer_uv, uv_side=stringer_uv, uv_back=stringer_uv)
    return m


def build_kitchen_island() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 1.70 x 0.86 x 1.35m (X: -0.85..+0.85, Y: -0.43..+0.43, Z: -0.675..+0.675)
    # texture: prop_counter_top.png (EXISTING)
    formica_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    cabinet_uv = uv_rect(0.02, 0.54, 0.48, 0.98)
    body_uv = uv_rect(0.04, 0.56, 0.16, 0.72)
    metal_uv = uv_rect(0.54, 0.54, 0.98, 0.98)

    # Thick beveled overhanging butcher-block / prep countertop (top flat at exact Y=+0.430)
    m.add_beveled_box(
        0.0,
        0.385,
        0.0,
        1.700,
        0.090,
        1.350,
        bevel=0.015,
        bevel_bottom=False,
        uv_top=formica_uv,
        uv_front=formica_uv,
        uv_side=formica_uv,
        uv_back=formica_uv,
        uv_bottom=body_uv,
    )

    # Recessed cabinet apron (Y: +0.160..+0.340, 1.46 x 0.18 x 1.12m; omit hidden top face)
    ax0, ax1 = -0.730, 0.730
    ay0, ay1 = 0.160, 0.340
    az0, az1 = -0.560, 0.560
    m.add_quad((ax0, ay0, az1), (ax1, ay0, az1), (ax1, ay1, az1), (ax0, ay1, az1), *body_uv)
    m.add_quad((ax1, ay0, az0), (ax0, ay0, az0), (ax0, ay1, az0), (ax1, ay1, az0), *body_uv)
    m.add_quad((ax0, ay0, az0), (ax0, ay0, az1), (ax0, ay1, az1), (ax0, ay1, az0), *body_uv)
    m.add_quad((ax1, ay0, az1), (ax1, ay0, az0), (ax1, ay1, az0), (ax1, ay1, az1), *body_uv)
    m.add_quad((ax0, ay0, az0), (ax1, ay0, az0), (ax1, ay0, az1), (ax0, ay0, az1), *body_uv)

    def add_beveled_drawer(cx: float, cy: float, z_base: float, sx: float, sy: float, depth: float, facing: float) -> None:
        """5-quad chamfered drawer panel + sleek 6-tri brushed steel pull bar on +Z (facing=+1) or -Z (facing=-1)."""
        b = 0.008
        x0, x1 = cx - sx * 0.5, cx + sx * 0.5
        y0, y1 = cy - sy * 0.5, cy + sy * 0.5
        ix0, ix1, iy0, iy1 = x0 + b, x1 - b, y0 + b, y1 - b
        zf = z_base + facing * depth
        if facing > 0.0:
            m.add_quad((ix0, iy0, zf), (ix1, iy0, zf), (ix1, iy1, zf), (ix0, iy1, zf), *cabinet_uv)
            m.add_quad((ix0, iy1, zf), (ix1, iy1, zf), (x1, y1, z_base), (x0, y1, z_base), *body_uv)
            m.add_quad((x0, y0, z_base), (x1, y0, z_base), (ix1, iy0, zf), (ix0, iy0, zf), *body_uv)
            m.add_quad((x0, y0, z_base), (ix0, iy0, zf), (ix0, iy1, zf), (x0, y1, z_base), *body_uv)
            m.add_quad((ix1, iy0, zf), (x1, y0, z_base), (x1, y1, z_base), (ix1, iy1, zf), *body_uv)
        else:
            m.add_quad((ix1, iy0, zf), (ix0, iy0, zf), (ix0, iy1, zf), (ix1, iy1, zf), *cabinet_uv)
            m.add_quad((ix1, iy1, zf), (ix0, iy1, zf), (x0, y1, z_base), (x1, y1, z_base), *body_uv)
            m.add_quad((x1, y0, z_base), (x0, y0, z_base), (ix0, iy0, zf), (ix1, iy0, zf), *body_uv)
            m.add_quad((ix0, iy0, zf), (x0, y0, z_base), (x0, y1, z_base), (ix0, iy1, zf), *body_uv)
            m.add_quad((x1, y0, z_base), (ix1, iy0, zf), (ix1, iy1, zf), (x1, y1, z_base), *body_uv)

        # Sleek beveled steel pull bar (triangular-prism handle bar = 6 tris)
        px0, px1 = cx - 0.085, cx + 0.085
        py_lo, py_hi = cy + 0.012, cy + 0.032
        py_mid = (py_lo + py_hi) * 0.5
        zp = zf + facing * 0.022
        if facing > 0.0:
            m.add_quad((px0, py_lo, zf), (px1, py_lo, zf), (px1, py_mid, zp), (px0, py_mid, zp), *metal_uv)
            m.add_quad((px0, py_mid, zp), (px1, py_mid, zp), (px1, py_hi, zf), (px0, py_hi, zf), *metal_uv)
            m.add_tri((px0, py_lo, zf), (px0, py_mid, zp), (px0, py_hi, zf), metal_uv[0], metal_uv[1], metal_uv[2])
            m.add_tri((px1, py_hi, zf), (px1, py_mid, zp), (px1, py_lo, zf), metal_uv[0], metal_uv[1], metal_uv[2])
        else:
            m.add_quad((px1, py_lo, zf), (px0, py_lo, zf), (px0, py_mid, zp), (px1, py_mid, zp), *metal_uv)
            m.add_quad((px1, py_mid, zp), (px0, py_mid, zp), (px0, py_hi, zf), (px1, py_hi, zf), *metal_uv)
            m.add_tri((px0, py_hi, zf), (px0, py_mid, zp), (px0, py_lo, zf), metal_uv[0], metal_uv[1], metal_uv[2])
            m.add_tri((px1, py_lo, zf), (px1, py_mid, zp), (px1, py_hi, zf), metal_uv[0], metal_uv[1], metal_uv[2])

    # 3 beveled drawer fronts + brushed steel pulls on BOTH +Z and -Z sides (360° detail)
    for facing, zb in ((1.0, 0.560), (-1.0, -0.560)):
        for dx in (-0.430, 0.0, 0.430):
            add_beveled_drawer(dx, 0.250, zb, 0.390, 0.135, 0.026, facing)

    # 4 sturdy corner leg posts (Y: -0.320..+0.340; open top/bottom plugged into countertop & casters)
    for lx in (-0.680, 0.680):
        for lz in (-0.510, 0.510):
            x0, x1 = lx - 0.048, lx + 0.048
            z0, z1 = lz - 0.048, lz + 0.048
            y0, y1 = -0.320, 0.340
            m.add_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), *body_uv)
            m.add_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), *body_uv)
            m.add_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), *body_uv)
            m.add_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), *body_uv)

    # Open lower storage shelf (Y: -0.220..-0.160)
    m.add_box(0.0, -0.190, 0.0, 1.380, 0.060, 1.040, uv_top=formica_uv, uv_front=body_uv, uv_side=body_uv, uv_back=body_uv, uv_bottom=body_uv)

    # Twin U-shaped brushed stainless steel side towel bars on +X and -X (tucked inside X=+-0.85)
    for sgn in (-1.0, 1.0):
        m.add_curved_strip(
            [
                (sgn * 0.725, 0.245, -0.360),
                (sgn * 0.815, 0.245, -0.360),
                (sgn * 0.815, 0.245, 0.360),
                (sgn * 0.725, 0.245, 0.360),
            ],
            width=0.022,
            thickness=0.022,
            up_hint=(0.0, 1.0, 0.0),
            uv=metal_uv,
            closed_caps=False,
        )

    # 4 steel caster fork yokes + 4 chunky rolling caster wheels touching exact Y=-0.430
    for lx in (-0.680, 0.680):
        for lz in (-0.510, 0.510):
            # Tapered steel caster fork yoke (4 vertical faces = 8 tris)
            fx0, fx1 = lx - 0.030, lx + 0.030
            fz0, fz1 = lz - 0.030, lz + 0.030
            fy0, fy1 = -0.382, -0.320
            m.add_quad((fx0, fy0, fz1), (fx1, fy0, fz1), (fx1, fy1, fz1), (fx0, fy1, fz1), *metal_uv)
            m.add_quad((fx1, fy0, fz0), (fx0, fy0, fz0), (fx0, fy1, fz0), (fx1, fy1, fz0), *metal_uv)
            m.add_quad((fx0, fy0, fz0), (fx0, fy0, fz1), (fx0, fy1, fz1), (fx0, fy1, fz0), *metal_uv)
            m.add_quad((fx1, fy0, fz1), (fx1, fy0, fz0), (fx1, fy1, fz0), (fx1, fy1, fz1), *metal_uv)
            # Rolling wheel (y=-0.380, r=0.050 -> exact bottom Y=-0.430)
            m.add_cylinder_x(
                lx,
                -0.380,
                lz,
                0.050,
                0.050,
                0.044,
                segments=6,
                cap_uv_scale=0.12,
                wrap_uv_x=(0.54, 0.98),
                wrap_uv_y=(0.98, 0.54),
                cap_uv_center=(0.76, 0.76),
            )
    return m


def build_display_pyramid() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # 2.10 x 1.14 x 2.10m (X: -1.05..+1.05, Y: -0.57..+0.57, Z: -1.05..+1.05)
    # texture: prop_display_pyramid.png
    # 3-tier octagonal Blockbuster VHS display pyramid matching exact steppedTiers heights & diameters!
    header_uv = uv_rect(0.53, 0.03, 0.97, 0.47)

    # Helper to build one octagonal tier: plinth + colorful VHS frieze + flared gold/blue neon header + flat top terrace
    def add_pyramid_tier(
        y_bot: float,
        y_plinth: float,
        y_frieze: float,
        y_bevel: float,
        y_top: float,
        r_plinth: float,
        r_frieze: float,
        r_outer: float,
        cap_bottom: bool,
    ) -> None:
        # Deep navy plinth base trim
        m.add_lathe(
            0.0,
            0.0,
            [(y_bot, r_plinth), (y_plinth, r_plinth)],
            segments=8,
            wrap_uv_x=(0.03, 0.47),
            wrap_uv_y=(0.47, 0.03),
            cap_bottom=cap_bottom,
            cap_top=False,
            cap_uv_center=(0.25, 0.25),
            cap_uv_scale=0.18,
        )
        # Recessed colorful VHS spine & box-art frieze
        m.add_lathe(
            0.0,
            0.0,
            [(y_plinth, r_frieze), (y_frieze, r_frieze)],
            segments=8,
            wrap_uv_x=(0.02, 0.98),
            wrap_uv_y=(0.98, 0.52),
            cap_bottom=False,
            cap_top=False,
        )
        # Projecting beveled Blockbuster gold/blue header rim + flat royal-blue speckled laminate terrace cap
        m.add_lathe(
            0.0,
            0.0,
            [(y_frieze, r_frieze), (y_bevel, r_outer), (y_top, r_outer)],
            segments=8,
            wrap_uv_x=(0.53, 0.97),
            wrap_uv_y=(0.47, 0.03),
            cap_bottom=False,
            cap_top=True,
            cap_top_uv_center=(0.25, 0.25),
            cap_top_uv_scale=0.20,
        )

    # Tier 1 octagonal plinth (r_outer=1.05m, diameter 2.10m, Y: -0.57..-0.19)
    add_pyramid_tier(-0.570, -0.510, -0.260, -0.235, -0.190, 1.010, 0.990, 1.050, cap_bottom=True)
    # Tier 2 octagonal shelf (r_outer=0.72m, diameter 1.44m, Y: -0.19..+0.19)
    add_pyramid_tier(-0.190, -0.140, 0.120, 0.145, 0.190, 0.690, 0.670, 0.720, cap_bottom=False)
    # Tier 3 octagonal crown podium (r_outer=0.41m, diameter 0.82m, Y: +0.19..+0.57)
    add_pyramid_tier(0.190, 0.240, 0.490, 0.515, 0.570, 0.380, 0.370, 0.410, cap_bottom=False)

    # 8 sculpted octagonal corner accent pilasters/bezel ribs around Tiers 1 & 2 (strictly inside r_outer!)
    def add_corner_pilasters(y0: float, y1: float, r_base: float, r_tip: float, da: float) -> None:
        uv0, uv1, uv2, uv3 = header_uv
        for i in range(8):
            a = (i / 8.0) * math.tau
            a_lo, a_hi = a - da, a + da
            p_hi_b = (math.cos(a_hi) * r_base, y0, math.sin(a_hi) * r_base)
            p_hi_t = (math.cos(a_hi) * r_base, y1, math.sin(a_hi) * r_base)
            p_tp_b = (math.cos(a) * r_tip, y0, math.sin(a) * r_tip)
            p_tp_t = (math.cos(a) * r_tip, y1, math.sin(a) * r_tip)
            p_lo_b = (math.cos(a_lo) * r_base, y0, math.sin(a_lo) * r_base)
            p_lo_t = (math.cos(a_lo) * r_base, y1, math.sin(a_lo) * r_base)
            # Two outward angled bezel faces + top & bottom cap tris
            m.add_quad(p_hi_b, p_tp_b, p_tp_t, p_hi_t, uv0, uv1, uv2, uv3)
            m.add_quad(p_tp_b, p_lo_b, p_lo_t, p_tp_t, uv0, uv1, uv2, uv3)
            m.add_tri(p_hi_t, p_tp_t, p_lo_t, uv0, uv1, uv2)
            m.add_tri(p_hi_b, p_lo_b, p_tp_b, uv0, uv1, uv2)

    add_corner_pilasters(-0.560, -0.250, 0.985, 1.036, 0.055)
    add_corner_pilasters(-0.180, 0.130, 0.665, 0.708, 0.068)
    return m


# =============================================================================
# 10 NEW SCULPTED 90s NOSTALGIA PROPS (SPRINT 5)
# =============================================================================


def build_paperclip_pile() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.085 x 0.022 x 0.095m (X: -0.0425..+0.0425, Y: -0.011..+0.011, Z: -0.0475..+0.0475)
    # texture: prop_paperclip.png
    uv_top = uv_rect(0.02, 0.02, 0.98, 0.48)  # Silver chrome (clip 1)
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)   # Brass/gold (clip 2)
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)   # Electric 90s teal (clip 3)

    # Local 2D bent-wire trombone paperclip centerline (length ~0.072m, width ~0.024m)
    base_loop = [
        (0.004, -0.020),
        (0.004, 0.014),
        (0.001, 0.020),
        (-0.005, 0.020),
        (-0.008, 0.014),
        (-0.008, -0.024),
        (-0.004, -0.033),
        (0.005, -0.033),
        (0.011, -0.024),
        (0.011, 0.024),
        (0.006, 0.035),
        (-0.005, 0.035),
        (-0.012, 0.025),
        (-0.012, -0.014),
    ]

    def add_clip(cx: float, cy: float, cz: float, yaw: float, pitch: float, roll: float, scale: float, uv: UVQuad) -> None:
        cyaw, syaw = math.cos(yaw), math.sin(yaw)
        cp, sp = math.cos(pitch), math.sin(pitch)
        cr, sr = math.cos(roll), math.sin(roll)
        pts: List[Vec3] = []
        for idx, (lx, lz) in enumerate(base_loop):
            x = lx * scale
            # Slight vertical wire overlap so inner tongue clears outer wire realistically
            y = (0.0012 if idx < 5 else -0.0005) * scale
            z = lz * scale
            # Roll around Z
            xr, yr = x * cr - y * sr, x * sr + y * cr
            # Pitch around X
            yp, zp = yr * cp - z * sp, yr * sp + z * cp
            # Yaw around Y
            xw = cx + xr * cyaw + zp * syaw
            yw = cy + yp
            zw = cz - xr * syaw + zp * cyaw
            pts.append((xw, yw, zw))
        m.add_curved_strip(pts, width=0.0048, thickness=0.0048, up_hint=(0.0, 1.0, 0.0), uv=uv, closed_caps=True)

    # Clip 1: Silver chrome base clip lying along Z
    add_clip(-0.010, -0.0065, 0.002, yaw=0.18, pitch=0.04, roll=0.05, scale=1.18, uv=uv_top)
    # Clip 2: Brass/gold interlocking clip angled diagonally across right side
    add_clip(0.012, -0.0010, 0.005, yaw=1.08, pitch=-0.08, roll=0.09, scale=1.16, uv=uv_bl)
    # Clip 3: Electric 90s teal hero clip perched across top of pile
    add_clip(-0.003, 0.0045, -0.006, yaw=-0.88, pitch=0.11, roll=-0.08, scale=1.15, uv=uv_br)

    # Normalize organic bent-wire cluster to exact centered AABB 0.085 x 0.022 x 0.095m & recompute crisp normals
    xs = [p[0] for p in m.positions]
    ys = [p[1] for p in m.positions]
    zs = [p[2] for p in m.positions]
    mx, my, mz = (min(xs) + max(xs)) * 0.5, (min(ys) + max(ys)) * 0.5, (min(zs) + max(zs)) * 0.5
    sx = 0.085 / max(max(xs) - min(xs), 1e-6)
    sy = 0.022 / max(max(ys) - min(ys), 1e-6)
    sz = 0.095 / max(max(zs) - min(zs), 1e-6)
    m.positions = [((p[0] - mx) * sx, (p[1] - my) * sy, (p[2] - mz) * sz) for p in m.positions]
    for i in range(0, len(m.indices), 3):
        i0, i1, i2 = m.indices[i], m.indices[i + 1], m.indices[i + 2]
        n = m._norm(m._cross(m._sub(m.positions[i1], m.positions[i0]), m._sub(m.positions[i2], m.positions[i0])))
        m.normals[i0] = m.normals[i1] = m.normals[i2] = n
    return m


def build_tamagotchi() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.082 x 0.032 x 0.096m (X: -0.041..+0.041, Y: -0.016..+0.016, Z: -0.048..+0.048)
    # texture: prop_tamagotchi.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Hot-magenta egg shell
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Pixel LCD screen
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Yellow crack-bezel & 3 buttons
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Chrome keyring & ball-chain

    # Sculpted 12-segment multi-station ovoid/egg shell along Z (Z: -0.034..+0.048, X: +-0.041, Y: -0.016..+0.012)
    stations = [
        (-0.034, 0.000, 0.000, 0.000),
        (-0.031, 0.014, 0.008, 0.007),
        (-0.020, 0.027, 0.013, 0.011),
        (-0.004, 0.037, 0.0155, 0.012),
        (0.014, 0.041, 0.0160, 0.012),
        (0.030, 0.037, 0.0150, 0.011),
        (0.042, 0.025, 0.0110, 0.009),
        (0.048, 0.000, 0.000, 0.000),
    ]
    segs = 12
    u0, v0, u1, v1 = 0.04, 0.04, 0.46, 0.46

    def egg_pt(st: Tuple[float, float, float, float], seg_idx: int) -> Vec3:
        z, rx, ry_b, ry_t = st
        a = (seg_idx / segs) * math.tau
        ca, sa = math.cos(a), math.sin(a)
        ry = ry_t if sa >= 0.0 else ry_b
        return (ca * rx, sa * ry, z)

    for k in range(len(stations) - 1):
        st0, st1 = stations[k], stations[k + 1]
        vt0 = v0 + (k / (len(stations) - 1)) * (v1 - v0)
        vt1 = v0 + ((k + 1) / (len(stations) - 1)) * (v1 - v0)
        for i in range(segs):
            inext = (i + 1) % segs
            ut0 = u0 + (i / segs) * (u1 - u0)
            ut1 = u0 + ((i + 1) / segs) * (u1 - u0)
            p00 = egg_pt(st0, i)
            p01 = egg_pt(st0, inext)
            p10 = egg_pt(st1, i)
            p11 = egg_pt(st1, inext)
            if st0[1] < 1e-6:
                m.add_tri((0.0, 0.0, st0[0]), p11, p10, ((ut0 + ut1) * 0.5, vt0), (ut1, vt1), (ut0, vt1))
            elif st1[1] < 1e-6:
                m.add_tri(p00, p01, (0.0, 0.0, st1[0]), (ut0, vt0), (ut1, vt0), ((ut0 + ut1) * 0.5, vt1))
            else:
                m.add_quad(p00, p01, p11, p10, (ut0, vt0), (ut1, vt0), (ut1, vt1), (ut0, vt1))

    # Raised yellow crack-bezel frame on +Y face (Y: +0.010..+0.016) surrounding recessed LCD
    # 4 perimeter bars + 4 angled zig-zag crack corner tabs
    m.add_beveled_box(0.0, 0.0135, -0.0145, 0.048, 0.005, 0.007, bevel=0.0012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    m.add_beveled_box(0.0, 0.0135, 0.0175, 0.048, 0.005, 0.007, bevel=0.0012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    m.add_beveled_box(-0.0215, 0.0135, 0.0015, 0.007, 0.005, 0.032, bevel=0.0012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    m.add_beveled_box(0.0215, 0.0135, 0.0015, 0.007, 0.005, 0.032, bevel=0.0012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    # 4 stylized crack-tooth accents protruding diagonally from bezel corners
    for cx_c, cz_c, yaw in ((-0.022, -0.014, 0.65), (0.022, -0.014, -0.65), (-0.023, 0.017, -0.55), (0.023, 0.017, 0.55)):
        m.add_rotated_box_y(cx_c, 0.0132, cz_c, 0.009, 0.0042, 0.007, yaw, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)

    # Recessed pixel LCD screen quad nestled inside yellow bezel (facing +Y at Y=+0.0132)
    m.add_quad(
        (-0.0180, 0.0132, 0.0140),
        (0.0180, 0.0132, 0.0140),
        (0.0180, 0.0132, -0.0110),
        (-0.0180, 0.0132, -0.0110),
        *uv_tr,
    )

    # 3 cute protruding round yellow buttons below screen in classic V-curve (Y up to exact +0.016)
    for bx, bz in ((-0.0145, 0.0275), (0.0, 0.0315), (0.0145, 0.0275)):
        m.add_cylinder(
            bx,
            0.0125,
            bz,
            0.0046,
            0.0040,
            0.0070,
            segments=8,
            cap_uv_scale=0.14,
            wrap_uv_x=(0.04, 0.46),
            wrap_uv_y=(0.96, 0.54),
            cap_uv_center=(0.25, 0.75),
        )

    # Top molded eyelet lug (-Z crown) + mini chrome ball-chain link + chrome keyring loop reaching exact Z=-0.048
    m.add_box(0.0, 0.0, -0.0345, 0.010, 0.007, 0.006, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_octahedron(0.0, 0.0, -0.0382, 0.0028, 0.0028, 0.0028, uv=uv_br)
    ring_pts: List[Vec3] = []
    ring_segs = 12
    r_cx, r_cz = 0.0, -0.0428
    r_rx, r_rz = 0.0075, 0.0040
    for i in range(ring_segs + 1):
        a = (i / ring_segs) * math.tau
        ring_pts.append((r_cx + math.cos(a) * r_rx, 0.0, r_cz + math.sin(a) * r_rz))
    m.add_curved_strip(ring_pts, width=0.0024, thickness=0.0024, up_hint=(0.0, 1.0, 0.0), uv=uv_br, closed_caps=False)
    return m


def build_cassette_tape() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.125 x 0.022 x 0.080m (X: -0.0625..+0.0625, Y: -0.011..+0.011, Z: -0.040..+0.040)
    # texture: prop_cassette.png
    uv_top = uv_rect(0.02, 0.02, 0.98, 0.48)  # Full mixtape label on top face
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)   # Smoky-charcoal shell & head bridge
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)   # Spool hubs & center window

    # Main beveled smoky-charcoal rectangular cassette shell (Y: -0.011..+0.0055, full 0.125 x 0.080)
    m.add_beveled_box(
        0.0,
        -0.00275,
        0.0,
        0.125,
        0.0165,
        0.080,
        bevel=0.0024,
        bevel_bottom=True,
        uv_top=uv_top,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Raised signature bottom trapezoid magnetic-head bridge along front +Z edge (Y: +0.005..+0.011)
    m.add_sloped_prism(
        0.0,
        0.0050,
        0.0315,
        0.072,
        0.088,
        0.0055,
        0.0060,
        0.017,
        top_sx_back=0.066,
        top_sx_front=0.082,
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Center recessed window surround & dark tape window quad (+Y face)
    m.add_box(0.0, 0.0064, -0.002, 0.068, 0.0018, 0.020, uv_top=uv_br, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    # Window border rails framing the dark spool window
    m.add_box(0.0, 0.0074, -0.0115, 0.070, 0.0020, 0.0025, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl)
    m.add_box(0.0, 0.0074, 0.0075, 0.070, 0.0020, 0.0025, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl)
    # Twin sculpted circular spool hubs (white toothed reels mapped to BR)
    for sx_pos in (-0.022, 0.022):
        m.add_lathe(
            sx_pos,
            -0.002,
            [
                (0.0055, 0.0095, 0.94),
                (0.0092, 0.0095, 0.62),
                (0.0092, 0.0058, 0.56),
                (0.0072, 0.0055, 0.72),
            ],
            segments=10,
            wrap_uv_x=(0.54, 0.96),
            cap_bottom=False,
            cap_top=True,
            cap_top_uv_center=(0.75, 0.75),
            cap_top_uv_scale=0.14,
        )
    return m


def build_game_cartridge() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.135 x 0.028 x 0.150m (X: -0.0675..+0.0675, Y: -0.014..+0.014, Z: -0.075..+0.075)
    # texture: prop_game_cart.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Grey cartridge shell & grip ribs
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Top/gold notched header ridge
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Recessed front sticker label
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Bottom PCB edge connector slot

    # Main beveled grey cartridge shell (X: +-0.0675, Y: -0.014..+0.0115, Z: -0.075..+0.066)
    m.add_beveled_box(
        0.0,
        -0.00125,
        -0.0045,
        0.135,
        0.0255,
        0.141,
        bevel=0.0035,
        bevel_bottom=True,
        uv_top=uv_tl,
        uv_front=uv_tl,
        uv_side=uv_tl,
        uv_back=uv_tl,
        uv_bottom=uv_tl,
    )
    # Notched top/gold header ridge along -Z (Y: +0.010..+0.014, exact max_y=+0.014)
    m.add_beveled_box(
        0.0,
        0.0115,
        -0.064,
        0.096,
        0.0050,
        0.019,
        bevel=0.0015,
        bevel_bottom=False,
        uv_top=uv_tr,
        uv_front=uv_tr,
        uv_side=uv_tr,
        uv_back=uv_tr,
    )
    # Sculpted horizontal side grip ribs on both -X and +X upper flanks (5 ribs per side)
    for side in (-1.0, 1.0):
        for rz in (-0.062, -0.052, -0.042, -0.032, -0.022):
            m.add_box(
                side * 0.058,
                0.0118,
                rz,
                0.016,
                0.0032,
                0.0055,
                uv_top=uv_tl,
                uv_front=uv_tl,
                uv_side=uv_tl,
                uv_back=uv_tl,
            )
    # Raised perimeter frame rails creating a crisp recessed sticker bay on +Y face
    m.add_box(0.0, 0.0124, -0.049, 0.090, 0.0024, 0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(0.0, 0.0124, 0.041, 0.090, 0.0024, 0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(-0.044, 0.0124, -0.004, 0.004, 0.0024, 0.094, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(0.044, 0.0124, -0.004, 0.004, 0.0024, 0.094, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    # Recessed front sticker label quad nestled inside the frame (Y=+0.0119, facing +Y, UV_BL)
    m.add_quad(
        (-0.042, 0.0119, 0.039),
        (0.042, 0.0119, 0.039),
        (0.042, 0.0119, -0.047),
        (-0.042, 0.0119, -0.047),
        *uv_bl,
    )
    # Bottom PCB connector edge collar & recessed gold-fingers slot reaching exact Z=+0.075
    m.add_box(0.0, 0.0082, 0.0705, 0.118, 0.0042, 0.009, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(0.0, -0.0095, 0.0705, 0.118, 0.0042, 0.009, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(-0.056, -0.0006, 0.0705, 0.006, 0.016, 0.009, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(0.056, -0.0006, 0.0705, 0.006, 0.016, 0.009, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    # Recessed dark PCB connector edge bar (BR)
    m.add_box(0.0, -0.0006, 0.0695, 0.106, 0.011, 0.006, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br, uv_bottom=uv_br)
    return m


def build_donut_box() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.300 x 0.095 x 0.280m (X: -0.150..+0.150, Y: -0.0475..+0.0475, Z: -0.140..+0.140)
    # texture: prop_donut_box.png
    uv_top = uv_rect(0.02, 0.02, 0.98, 0.48)           # Pink bakery emblem on lid top
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)            # Bakery-pink box walls & lid underside
    uv_donut1 = (0.54, 0.54, 0.72, 0.96)               # BR-left: strawberry pink + sprinkles
    uv_donut2 = (0.78, 0.54, 0.96, 0.96)               # BR-right: chocolate glaze + sprinkles

    # Hollowed bakery-pink box base (Y: -0.0475..+0.008, Z: -0.140..+0.132)
    m.add_box(0.0, -0.0435, -0.004, 0.300, 0.008, 0.272, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl, uv_bottom=uv_bl)
    # Left & right walls
    m.add_box(-0.144, -0.016, -0.004, 0.012, 0.048, 0.272, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    m.add_box(0.144, -0.016, -0.004, 0.012, 0.048, 0.272, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    # Back wall
    m.add_box(0.0, -0.016, -0.134, 0.276, 0.048, 0.012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)
    # Low front lip so both plump frosted donuts peek vividly out the front!
    m.add_box(0.0, -0.031, 0.126, 0.276, 0.018, 0.012, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl)

    # Helper to sculpt a plump low-poly torus/ring frosted donut with verified outward normals
    def add_torus(
        cx: float,
        cy: float,
        cz: float,
        r_maj: float,
        r_min: float,
        seg_maj: int,
        seg_min: int,
        uv_bounds: Tuple[float, float, float, float],
    ) -> None:
        u0, v0, u1, v1 = uv_bounds
        for i in range(seg_maj):
            th0 = (i / seg_maj) * math.tau
            th1 = ((i + 1) / seg_maj) * math.tau
            tu0 = u0 + (i / seg_maj) * (u1 - u0)
            tu1 = u0 + ((i + 1) / seg_maj) * (u1 - u0)
            ct0, st0 = math.cos(th0), math.sin(th0)
            ct1, st1 = math.cos(th1), math.sin(th1)
            for j in range(seg_min):
                ph0 = (j / seg_min) * math.tau
                ph1 = ((j + 1) / seg_min) * math.tau
                tv0 = v0 + (j / seg_min) * (v1 - v0)
                tv1 = v0 + ((j + 1) / seg_min) * (v1 - v0)
                cp0, sp0 = math.cos(ph0), math.sin(ph0)
                cp1, sp1 = math.cos(ph1), math.sin(ph1)
                rr0 = r_maj + r_min * cp0
                rr1 = r_maj + r_min * cp1
                p00 = (cx + rr0 * ct1, cy + r_min * sp0, cz + rr0 * st1)
                p10 = (cx + rr0 * ct0, cy + r_min * sp0, cz + rr0 * st0)
                p11 = (cx + rr1 * ct0, cy + r_min * sp1, cz + rr1 * st0)
                p01 = (cx + rr1 * ct1, cy + r_min * sp1, cz + rr1 * st1)
                m.add_quad(p00, p10, p11, p01, (tu1, tv0), (tu0, tv0), (tu0, tv1), (tu1, tv1))

    # 2 plump hero frosted donuts peeking out the front of the open bakery box
    add_torus(-0.068, -0.0175, 0.036, 0.044, 0.022, seg_maj=12, seg_min=8, uv_bounds=uv_donut1)
    add_torus(0.068, -0.0175, 0.036, 0.044, 0.022, seg_maj=12, seg_min=8, uv_bounds=uv_donut2)

    # Hinged lid tilted ajar upward toward +Z (back hinge Y=+0.008 at Z=-0.140 -> front lip Y=+0.0475 at Z=+0.140)
    z_b, z_f = -0.140, 0.140
    yt_b, yt_f = 0.014, 0.0475
    yb_b, yb_f = 0.006, 0.0395
    m.add_hex(
        (-0.150, yb_b, z_b),
        (0.150, yb_b, z_b),
        (0.150, yb_f, z_f),
        (-0.150, yb_f, z_f),
        (-0.150, yt_b, z_b),
        (0.150, yt_b, z_b),
        (0.150, yt_f, z_f),
        (-0.150, yt_f, z_f),
        uv_top=uv_top,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Short hanging front lid tuck-flap at +Z front lip
    m.add_hex(
        (-0.150, yb_f - 0.016, z_f - 0.008),
        (0.150, yb_f - 0.016, z_f - 0.008),
        (0.150, yb_f - 0.016, z_f),
        (-0.150, yb_f - 0.016, z_f),
        (-0.150, yb_f, z_f - 0.008),
        (0.150, yb_f, z_f - 0.008),
        (0.150, yb_f, z_f),
        (-0.150, yb_f, z_f),
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    return m


def build_desk_lamp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.220 x 0.360 x 0.220m (X: -0.110..+0.110, Y: -0.180..+0.180, Z: -0.110..+0.110)
    # texture: prop_desk_lamp.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Brass base, curved neck & pivot arms
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Emerald-green glass cowl exterior
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Glowing cream shade underside & bulb

    # Lathe-turned weighted stepped brass base (centered at Z=-0.028, r_max=0.082 -> Z_min=-0.110, Y: -0.180..-0.136)
    m.add_lathe(
        0.0,
        -0.028,
        [
            (-0.180, 0.080, 0.46),
            (-0.172, 0.082, 0.40),
            (-0.164, 0.072, 0.32),
            (-0.154, 0.056, 0.24),
            (-0.144, 0.034, 0.14),
            (-0.136, 0.020, 0.05),
        ],
        segments=12,
        wrap_uv_x=(0.03, 0.47),
        cap_bottom=True,
        cap_top=True,
        cap_uv_center=(0.75, 0.75),      # BR dark felt underside
        cap_uv_scale=0.18,
        cap_top_uv_center=(0.25, 0.25),  # TL polished brass top collar
        cap_top_uv_scale=0.14,
    )
    # Graceful curved brass gooseneck / curved neck arm via add_curved_strip (reaches exact Y=+0.180!)
    m.add_curved_strip(
        [
            (0.0, -0.140, -0.028),
            (0.0, -0.065, -0.052),
            (0.0, 0.035, -0.068),
            (0.0, 0.125, -0.048),
            (0.0, 0.172, -0.004),
            (0.0, 0.172, 0.036),
        ],
        width=0.016,
        thickness=0.016,
        up_hint=(1.0, 0.0, 0.0),
        uv=uv_tl,
        closed_caps=True,
    )
    # Horizontal brass yoke bar + twin curved side pivot arms + brass thumbscrews reaching exact X=+-0.110
    m.add_box(0.0, 0.168, 0.036, 0.204, 0.012, 0.012, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    for side in (-1.0, 1.0):
        m.add_box(side * 0.100, 0.136, 0.038, 0.010, 0.068, 0.012, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
        # Decorative brass pivot thumbscrews reaching exact X=+-0.110
        m.add_cylinder_x(
            side * 0.105,
            0.108,
            0.042,
            0.011,
            0.011,
            0.010,
            segments=8,
            cap_uv_scale=0.14,
            wrap_uv_x=(0.03, 0.47),
            wrap_uv_y=(0.47, 0.03),
            cap_uv_center=(0.25, 0.25),
        )

    # Sculpted curved half-cylinder emerald-green glass cowl shade (X: -0.096..+0.096, front lip exact Z=+0.110)
    x0, x1 = -0.096, 0.096
    sh_cy, sh_cz = 0.094, 0.044
    r_out, r_in = 0.066, 0.058
    # Arc tilted slightly forward toward +Z so front edge reaches exact Z = 0.044 + 0.066 = +0.110
    phi_start, phi_end = 0.0, math.pi * 0.92
    arc_segs = 8
    eu0, ev0, eu1, ev1 = 0.53, 0.03, 0.97, 0.47
    iu0, iv0, iu1, iv1 = 0.03, 0.53, 0.47, 0.97

    def cowl_pt(x: float, r: float, phi: float) -> Vec3:
        return (x, sh_cy + math.sin(phi) * r, sh_cz + math.cos(phi) * r)

    for i in range(arc_segs):
        ph0 = phi_start + (i / arc_segs) * (phi_end - phi_start)
        ph1 = phi_start + ((i + 1) / arc_segs) * (phi_end - phi_start)
        tv0 = ev1 + (i / arc_segs) * (ev0 - ev1)
        tv1 = ev1 + ((i + 1) / arc_segs) * (ev0 - ev1)
        iv_a = iv1 + (i / arc_segs) * (iv0 - iv1)
        iv_b = iv1 + ((i + 1) / arc_segs) * (iv0 - iv1)

        # Outer emerald glass curved surface (TR)
        m.add_quad(
            cowl_pt(x0, r_out, ph0),
            cowl_pt(x1, r_out, ph0),
            cowl_pt(x1, r_out, ph1),
            cowl_pt(x0, r_out, ph1),
            (eu0, tv0),
            (eu1, tv0),
            (eu1, tv1),
            (eu0, tv1),
        )
        # Inner glowing cream glass underside (BL)
        m.add_quad(
            cowl_pt(x0, r_in, ph0),
            cowl_pt(x0, r_in, ph1),
            cowl_pt(x1, r_in, ph1),
            cowl_pt(x1, r_in, ph0),
            (iu0, iv_a),
            (iu0, iv_b),
            (iu1, iv_b),
            (iu1, iv_a),
        )
        # Closed emerald end-cap triangles on +X and -X
        m.add_tri(
            (x1, sh_cy, sh_cz),
            cowl_pt(x1, r_out, ph1),
            cowl_pt(x1, r_out, ph0),
            (0.75, 0.25),
            (eu1, tv1),
            (eu1, tv0),
        )
        m.add_tri(
            (x0, sh_cy, sh_cz),
            cowl_pt(x0, r_out, ph0),
            cowl_pt(x0, r_out, ph1),
            (0.75, 0.25),
            (eu0, tv0),
            (eu0, tv1),
        )
    # Front & back bottom glass rim thickness strips
    m.add_quad(
        cowl_pt(x0, r_in, phi_start),
        cowl_pt(x1, r_in, phi_start),
        cowl_pt(x1, r_out, phi_start),
        cowl_pt(x0, r_out, phi_start),
        *uv_tr,
    )
    m.add_quad(
        cowl_pt(x0, r_out, phi_end),
        cowl_pt(x1, r_out, phi_end),
        cowl_pt(x1, r_in, phi_end),
        cowl_pt(x0, r_in, phi_end),
        *uv_tr,
    )
    # Mini glowing warm light bulb nestled under the emerald glass shade (BL)
    m.add_octahedron(0.0, 0.105, 0.044, 0.024, 0.020, 0.022, uv=uv_bl)
    return m


def build_lava_lamp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.160 x 0.440 x 0.160m (X: -0.080..+0.080, Y: -0.220..+0.220, Z: -0.080..+0.080)
    # texture: prop_lava_lamp.png
    # Flared conical silver-chrome metallic base (TL, r_max=0.080 at flared foot rim)
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.220, 0.074, 0.46),
            (-0.210, 0.080, 0.40),
            (-0.165, 0.060, 0.28),
            (-0.118, 0.042, 0.16),
            (-0.082, 0.068, 0.04),
        ],
        segments=12,
        wrap_uv_x=(0.03, 0.47),
        cap_bottom=True,
        cap_top=False,
        cap_uv_center=(0.25, 0.25),
        cap_uv_scale=0.16,
    )
    # Indigo collar ring (TR)
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.082, 0.068, 0.46),
            (-0.071, 0.072, 0.25),
            (-0.060, 0.070, 0.04),
        ],
        segments=12,
        wrap_uv_x=(0.53, 0.97),
        cap_bottom=False,
        cap_top=False,
    )
    # Tapered rocket glass bottle mapping full BOT glowing cyan+magenta wax!
    m.add_lathe(
        0.0,
        0.0,
        [
            (-0.060, 0.070),
            (-0.015, 0.078),
            (0.060, 0.066),
            (0.130, 0.049),
            (0.155, 0.042),
        ],
        segments=12,
        wrap_uv_x=(0.02, 0.98),
        wrap_uv_y=(0.98, 0.52),
        cap_bottom=False,
        cap_top=False,
    )
    # Pointed conical chrome metal cap reaching exact Y=+0.220 (TL)
    m.add_lathe(
        0.0,
        0.0,
        [
            (0.155, 0.043, 0.46),
            (0.162, 0.044, 0.40),
            (0.214, 0.017, 0.10),
            (0.220, 0.012, 0.04),
        ],
        segments=12,
        wrap_uv_x=(0.03, 0.47),
        cap_bottom=False,
        cap_top=True,
        cap_top_uv_center=(0.25, 0.25),
        cap_top_uv_scale=0.10,
    )
    return m


def build_pc_tower() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.240 x 0.460 x 0.480m (X: -0.120..+0.120, Y: -0.230..+0.230, Z: -0.240..+0.240)
    # texture: prop_pc_tower.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Putty-beige steel case sides/top
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Front bezel face
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Rear I/O backplane
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Dark vent louvers, drive slots & buttons

    # 4 low rubber feet grounding the tower at exact Y=-0.230
    for fx in (-0.090, 0.090):
        for fz in (-0.195, 0.185):
            m.add_box(fx, -0.224, fz, 0.032, 0.012, 0.032, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br, uv_bottom=uv_br)

    # Main beveled putty-beige steel tower case (Y: -0.218..+0.230, Z: -0.240..+0.214)
    m.add_beveled_box(
        0.0,
        0.006,
        -0.013,
        0.240,
        0.448,
        0.454,
        bevel=0.008,
        bevel_bottom=False,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tl,
        uv_back=uv_bl,
        uv_bottom=uv_tl,
    )
    # Sculpted molded front bezel faceplate (Z: +0.214..+0.232)
    m.add_beveled_box(
        0.0,
        0.006,
        0.223,
        0.234,
        0.442,
        0.018,
        bevel=0.006,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tl,
        uv_back=uv_tl,
        uv_bottom=uv_tl,
    )
    # Physically stepped 5.25" CD-ROM drive tray bezel & recessed slot
    m.add_beveled_box(0.0, 0.164, 0.234, 0.184, 0.048, 0.008, bevel=0.002, uv_top=uv_tl, uv_front=uv_tr, uv_side=uv_tl)
    m.add_box(0.0, 0.168, 0.237, 0.160, 0.014, 0.004, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br)
    # Second 5.25" drive bay blank
    m.add_beveled_box(0.0, 0.106, 0.233, 0.184, 0.044, 0.006, bevel=0.002, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    # 3.5" floppy bay recess & disk slot
    m.add_beveled_box(0.0, 0.048, 0.233, 0.132, 0.032, 0.007, bevel=0.002, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl)
    m.add_box(0.0, 0.050, 0.236, 0.106, 0.009, 0.004, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br)
    # Turbo LED window recess + raised Power & Turbo button nubs reaching exact Z=+0.240
    m.add_box(-0.058, -0.012, 0.234, 0.056, 0.030, 0.007, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br)
    m.add_beveled_box(0.058, -0.010, 0.235, 0.030, 0.028, 0.010, bevel=0.003, uv_top=uv_tr, uv_front=uv_tr, uv_side=uv_br)
    m.add_beveled_box(0.014, -0.014, 0.2345, 0.020, 0.018, 0.009, bevel=0.002, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br)
    # Angled lower vent louver trim strips (4 crisp dark vent slats)
    for vy in (-0.072, -0.104, -0.136, -0.168):
        m.add_sloped_prism(
            0.0,
            vy - 0.008,
            0.234,
            0.188,
            0.186,
            0.014,
            0.011,
            0.008,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_bottom=uv_br,
        )
    return m


def build_printer_inkjet() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.460 x 0.240 x 0.360m (X: -0.230..+0.230, Y: -0.120..+0.120, Z: -0.180..+0.180)
    # texture: prop_printer.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Beige printer chassis
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Front control panel & output slot
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Crisp white printed paper sheets
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Slate-grey rear & front paper trays

    # Lower beige chassis base (Y: -0.120..-0.048, Z: -0.135..+0.115, full 0.460m wide)
    m.add_beveled_box(
        0.0,
        -0.084,
        -0.010,
        0.460,
        0.072,
        0.250,
        bevel=0.008,
        bevel_bottom=False,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tl,
        uv_back=uv_tl,
        uv_bottom=uv_tl,
    )
    # Sculpted sloped upper printer hood (rises toward back, slopes gracefully down to front)
    m.add_sloped_prism(
        0.0,
        -0.050,
        -0.015,
        0.456,
        0.448,
        0.098,
        0.052,
        0.240,
        top_sx_back=0.434,
        top_sx_front=0.428,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tl,
        uv_back=uv_tl,
        uv_bottom=uv_tl,
    )
    # Angled front control panel pod on right front shoulder (TR)
    m.add_sloped_prism(
        0.138,
        -0.012,
        0.074,
        0.136,
        0.132,
        0.034,
        0.016,
        0.068,
        top_sx_back=0.124,
        top_sx_front=0.120,
        uv_top=uv_tr,
        uv_front=uv_tr,
        uv_side=uv_tl,
        uv_back=uv_tl,
    )
    # Recessed dark paper output throat slot on front (+Z)
    m.add_box(-0.025, -0.068, 0.112, 0.285, 0.026, 0.016, uv_top=uv_br, uv_front=uv_tr, uv_side=uv_br)

    # Angled vertical rear paper-feed tray reaching exact Z=-0.180 (BR)
    m.add_hex(
        (-0.145, -0.015, -0.130),
        (0.145, -0.015, -0.130),
        (0.145, -0.015, -0.118),
        (-0.145, -0.015, -0.118),
        (-0.140, 0.095, -0.180),
        (0.140, 0.095, -0.180),
        (0.140, 0.095, -0.168),
        (-0.140, 0.095, -0.168),
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    # Crisp angled white printed paper sheet rising out the rear feed tray to exact Y=+0.120 (BL)
    m.add_hex(
        (-0.108, 0.008, -0.116),
        (0.108, 0.008, -0.116),
        (0.108, 0.008, -0.110),
        (-0.108, 0.008, -0.110),
        (-0.108, 0.120, -0.166),
        (0.108, 0.120, -0.166),
        (0.108, 0.120, -0.160),
        (-0.108, 0.120, -0.160),
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Protruding front slate-grey output tray reaching exact Z=+0.180 (BR)
    m.add_beveled_box(
        -0.015,
        -0.104,
        0.142,
        0.310,
        0.014,
        0.076,
        bevel=0.004,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    # Emerging printed page resting on front output tray (BL)
    m.add_hex(
        (-0.108, -0.096, 0.098),
        (0.108, -0.096, 0.098),
        (0.108, -0.094, 0.172),
        (-0.108, -0.094, 0.172),
        (-0.108, -0.091, 0.098),
        (0.108, -0.091, 0.098),
        (0.108, -0.088, 0.172),
        (-0.108, -0.088, 0.172),
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    return m


def build_shopping_basket() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 0.440 x 0.250 x 0.320m (X: -0.220..+0.220, Y: -0.125..+0.125, Z: -0.160..+0.160)
    # texture: prop_shopping_basket.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Flared cherry-red rim collar
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Ventilated lattice walls (ext & int)
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Waffle-grid inner floor
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Twin folded chrome wire handles

    # Waffle-grid bottom floor slab (Y: -0.125..-0.107, 0.348 x 0.228m)
    m.add_box(
        0.0,
        -0.116,
        0.0,
        0.348,
        0.018,
        0.228,
        uv_top=uv_bl,
        uv_front=uv_tl,
        uv_side=uv_tl,
        uv_back=uv_tl,
        uv_bottom=uv_bl,
    )

    # 4 hollow open-top tapered ventilated lattice basket walls (Y: -0.112..+0.090)
    yb, yt = -0.112, 0.090
    bx_o, bx_i = 0.176, 0.163
    bz_o, bz_i = 0.116, 0.103
    tx_o, tx_i = 0.212, 0.198
    tz_o, tz_i = 0.152, 0.138

    # Front (+Z) tapered wall
    m.add_hex(
        (-bx_o, yb, bz_i), (bx_o, yb, bz_i), (bx_o, yb, bz_o), (-bx_o, yb, bz_o),
        (-tx_o, yt, tz_i), (tx_o, yt, tz_i), (tx_o, yt, tz_o), (-tx_o, yt, tz_o),
        uv_top=uv_tl, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr, uv_bottom=uv_tl,
    )
    # Back (-Z) tapered wall
    m.add_hex(
        (-bx_o, yb, -bz_o), (bx_o, yb, -bz_o), (bx_o, yb, -bz_i), (-bx_o, yb, -bz_i),
        (-tx_o, yt, -tz_o), (tx_o, yt, -tz_o), (tx_o, yt, -tz_i), (-tx_o, yt, -tz_i),
        uv_top=uv_tl, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr, uv_bottom=uv_tl,
    )
    # Left (-X) tapered wall
    m.add_hex(
        (-bx_o, yb, -bz_i), (-bx_i, yb, -bz_i), (-bx_i, yb, bz_i), (-bx_o, yb, bz_i),
        (-tx_o, yt, -tz_i), (-tx_i, yt, -tz_i), (-tx_i, yt, tz_i), (-tx_o, yt, tz_i),
        uv_top=uv_tl, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr, uv_bottom=uv_tl,
    )
    # Right (+X) tapered wall
    m.add_hex(
        (bx_i, yb, -bz_i), (bx_o, yb, -bz_i), (bx_o, yb, bz_i), (bx_i, yb, bz_i),
        (tx_i, yt, -tz_i), (tx_o, yt, -tz_i), (tx_o, yt, tz_i), (tx_i, yt, tz_i),
        uv_top=uv_tl, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr, uv_bottom=uv_tl,
    )

    # Thick flared cherry-red rim collar (Y: +0.088..+0.114, outer exact X=+-0.220, Z=+-0.160)
    m.add_beveled_box(0.0, 0.101, 0.146, 0.440, 0.026, 0.028, bevel=0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_beveled_box(0.0, 0.101, -0.146, 0.440, 0.026, 0.028, bevel=0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_beveled_box(-0.206, 0.101, 0.0, 0.028, 0.026, 0.268, bevel=0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_beveled_box(0.206, 0.101, 0.0, 0.028, 0.026, 0.268, bevel=0.004, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)

    # Twin folded curved chrome wire carrying handles resting along the rim (top exact Y=+0.125)
    for sgn in (-1.0, 1.0):
        m.add_curved_strip(
            [
                (-0.155, 0.112, sgn * 0.126),
                (-0.145, 0.120, sgn * 0.148),
                (-0.085, 0.120, sgn * 0.152),
                (0.085, 0.120, sgn * 0.152),
                (0.145, 0.120, sgn * 0.148),
                (0.155, 0.112, sgn * 0.126),
            ],
            width=0.009,
            thickness=0.010,
            up_hint=(0.0, 1.0, 0.0),
            uv=uv_br,
            closed_caps=True,
        )
    return m


# =============================================================================
# 4 BRAND-NEW BIG OVER-AND-UNDER ARCHITECTURAL FURNITURE LANDMARKS (SPRINT 5)
# =============================================================================


def build_loft_bed() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 2.200 x 1.380 x 1.300m (X: -1.100..+1.100, Y: -0.690..+0.690, Z: -0.650..+0.650)
    # texture: prop_loft_bed.png
    # 0.96m completely open crawl-under cave (Y: -0.69..+0.27) + huge flat climbable top at Y=+0.69!
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)         # Pine wood posts, frame, rails & ladder
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)         # Flannel plaid mattress top
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)         # Quilted mattress ticking sides
    uv_br_top = uv_rect(0.54, 0.54, 0.96, 0.73)     # Pillow accent
    uv_br_bot = uv_rect(0.54, 0.77, 0.96, 0.96)     # Underside pine slats

    # 4 tall sturdy pine corner posts (0.10 x 0.10 at X=+-1.04, Z=+-0.59, Y: -0.69..+0.69)
    for px in (-1.04, 1.04):
        for pz in (-0.59, 0.59):
            m.add_beveled_box(
                px,
                0.0,
                pz,
                0.100,
                1.380,
                0.100,
                bevel=0.008,
                bevel_bottom=False,
                uv_top=uv_tl,
                uv_front=uv_tl,
                uv_side=uv_tl,
                uv_back=uv_tl,
                uv_bottom=uv_tl,
            )

    # Slatted pine mattress support frame (Y: +0.27..+0.36; outer rails reach exact X=+-1.10, Z=+-0.65)
    # Zero crossbars or panels below Y=+0.27 -> 0.96m open crawl-under cave!
    m.add_box(0.0, 0.315, 0.615, 2.200, 0.090, 0.070, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl, uv_bottom=uv_tl)
    m.add_box(0.0, 0.315, -0.615, 2.200, 0.090, 0.070, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl, uv_bottom=uv_tl)
    m.add_box(-1.065, 0.315, 0.0, 0.070, 0.090, 1.160, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl, uv_bottom=uv_tl)
    m.add_box(1.065, 0.315, 0.0, 0.070, 0.090, 1.160, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl, uv_bottom=uv_tl)
    # Recessed slatted mattress support deck (Y: +0.27..+0.36, underside mapped to BR-bottom slats!)
    m.add_box(0.0, 0.315, 0.0, 2.060, 0.090, 1.160, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl, uv_bottom=uv_br_bot)

    # Sculpted side safety rails strictly above Y=+0.36 (along -Z, partial +Z, and -X headboard)
    # Full -Z back safety rail
    m.add_box(0.0, 0.655, -0.600, 1.980, 0.060, 0.045, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_box(0.0, 0.515, -0.600, 1.980, 0.048, 0.040, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    for bx in (-0.64, -0.22, 0.22, 0.64):
        m.add_box(bx, 0.510, -0.600, 0.040, 0.300, 0.036, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    # Partial +Z front safety rail (leaves climb-in entry gap near +X right end)
    m.add_box(-0.275, 0.655, 0.600, 1.430, 0.060, 0.045, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_box(-0.275, 0.515, 0.600, 1.430, 0.048, 0.040, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    for bx in (-0.64, -0.22, 0.22, 0.42):
        m.add_box(bx, 0.510, 0.600, 0.040, 0.300, 0.036, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    # Headboard rail on -X end
    m.add_box(-1.040, 0.655, 0.0, 0.045, 0.060, 1.080, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    m.add_box(-1.040, 0.515, 0.0, 0.040, 0.048, 1.080, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)

    # Cozy beveled flannel plaid mattress (Y: +0.36..+0.69, flat climbable top at exact Y=+0.69!)
    # Main body from X=-0.54..+0.99 at exact Y=+0.690, head zone X=-0.99..-0.54 at Y=+0.655 beneath pillow (zero Z-fighting)
    m.add_beveled_box(
        0.225,
        0.525,
        0.0,
        1.530,
        0.330,
        1.120,
        bevel=0.026,
        bevel_bottom=False,
        uv_top=uv_tr,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    m.add_beveled_box(
        -0.765,
        0.5075,
        0.0,
        0.450,
        0.295,
        1.120,
        bevel=0.020,
        bevel_bottom=False,
        uv_top=uv_tr,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Low flat beveled pillow accent at X=-0.75 strictly <= +0.690 (top flush at exact Y=+0.690, BR-top)
    m.add_beveled_box(
        -0.750,
        0.655,
        0.0,
        0.380,
        0.070,
        0.820,
        bevel=0.018,
        bevel_bottom=False,
        uv_top=uv_br_top,
        uv_front=uv_br_top,
        uv_side=uv_br_top,
        uv_back=uv_br_top,
        uv_bottom=uv_br_top,
    )

    # Decorative wooden climbing ladder mounted flush on +X right end (X: +1.04..+1.10, Z: -0.34..+0.34)
    # Keeps the wide ~1.98m Z-tunnel underneath 100% open!
    for lz in (-0.32, 0.32):
        m.add_box(1.070, -0.005, lz, 0.060, 1.370, 0.040, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    for ry in (-0.46, -0.22, 0.02, 0.26, 0.50):
        m.add_box(1.070, ry, 0.0, 0.042, 0.038, 0.600, uv_top=uv_tl, uv_front=uv_tl, uv_side=uv_tl, uv_back=uv_tl)
    return m


def build_conference_table() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 2.800 x 0.760 x 1.360m (X: -1.400..+1.400, Y: -0.380..+0.380, Z: -0.680..+0.680)
    # texture: prop_conference_table.png
    # Huge flat climbable oval-chamfered tabletop at Y=+0.380 + 1.52m wide x 0.64m tall open center drive-under tunnel!
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Dark walnut edge, underside & apron
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Brushed gunmetal/chrome pedestals

    # 12-vertex racetrack/stadium beveled walnut tabletop (Y: +0.30..+0.38, exact 2.800 x 1.360m)
    # Ordered CCW in (X, -Z) so top normals point +Y and perimeter edges face outward
    outer_poly = [
        (-1.020, 0.680),
        (1.020, 0.680),
        (1.260, 0.520),
        (1.400, 0.220),
        (1.400, -0.220),
        (1.260, -0.520),
        (1.020, -0.680),
        (-1.020, -0.680),
        (-1.260, -0.520),
        (-1.400, -0.220),
        (-1.400, 0.220),
        (-1.260, 0.520),
    ]
    inset_poly = [(x * 0.984, z * 0.968) for (x, z) in outer_poly]
    y_bot, y_lo, y_hi, y_top = 0.300, 0.312, 0.366, 0.380

    def top_uv(x: float, z: float) -> Vec2:
        u = 0.02 + ((x + 1.400) / 2.800) * 0.96
        v = 0.02 + ((z + 0.680) / 1.360) * 0.46
        return (u, v)

    center_top = (0.0, y_top, 0.0)
    center_bot = (0.0, y_bot, 0.0)
    c_top_uv = top_uv(0.0, 0.0)
    c_bot_uv = (0.25, 0.75)
    n_pts = len(outer_poly)
    for i in range(n_pts):
        inext = (i + 1) % n_pts
        ox0, oz0 = outer_poly[i]
        ox1, oz1 = outer_poly[inext]
        ix0, iz0 = inset_poly[i]
        ix1, iz1 = inset_poly[inext]
        # Flat walnut + gold-inlay top surface at exact Y=+0.380 (TOP)
        m.add_tri(center_top, (ix0, y_top, iz0), (ix1, y_top, iz1), c_top_uv, top_uv(ix0, iz0), top_uv(ix1, iz1))
        # Top chamfer edge (BL)
        m.add_quad((ox0, y_hi, oz0), (ox1, y_hi, oz1), (ix1, y_top, iz1), (ix0, y_top, iz0), *uv_bl)
        # Vertical perimeter rim (BL)
        m.add_quad((ox0, y_lo, oz0), (ox1, y_lo, oz1), (ox1, y_hi, oz1), (ox0, y_hi, oz0), *uv_bl)
        # Bottom chamfer edge (BL)
        m.add_quad((ix0, y_bot, iz0), (ix1, y_bot, iz1), (ox1, y_lo, oz1), (ox0, y_lo, oz0), *uv_bl)
        # Underside cap (BL)
        m.add_tri(center_bot, (ix1, y_bot, iz1), (ix0, y_bot, iz0), c_bot_uv, (0.45, 0.95), (0.05, 0.95))

    # Recessed dark walnut under-apron strictly at Y=+0.26..+0.30 (leaves 0.64m clear height below!)
    m.add_box(0.0, 0.280, 0.0, 2.160, 0.040, 0.880, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl, uv_bottom=uv_bl)

    # Two slim recessed brushed gunmetal/chrome pedestals at X=+-0.85 (width 0.18, depth 0.48, Y: -0.35..+0.26)
    for px in (-0.85, 0.85):
        # Main beveled steel pedestal column (inner clearance between columns: 1.52m wide!)
        m.add_beveled_box(
            px,
            -0.045,
            0.0,
            0.180,
            0.610,
            0.480,
            bevel=0.018,
            bevel_bottom=False,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
        # Slim low-profile steel foot base (Y: -0.38..-0.35, h=0.03)
        m.add_beveled_box(
            px,
            -0.365,
            0.0,
            0.260,
            0.030,
            0.700,
            bevel=0.008,
            bevel_bottom=False,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
    return m


def build_mall_arch_kiosk() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 2.500 x 1.480 x 1.800m (X: -1.250..+1.250, Y: -0.740..+0.740, Z: -0.900..+0.900)
    # texture: prop_mall_kiosk.png
    # 0.92m tall 4-way open walk-under archway tunnel (Y: -0.74..+0.18) + huge flat terrazzo rooftop deck at Y=+0.74!
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Terrazzo rooftop deck tile
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Bold neon magenta/gold cornice fascia
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Pastel-teal/terrazzo fluted corner pillars & arches
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Warm cream stucco coffered soffit ceiling underside

    # 4 sculpted pastel-teal/terrazzo fluted corner pillars at X=+-1.04, Z=+-0.69 (Y: -0.74..+0.36)
    for px in (-1.04, 1.04):
        for pz in (-0.69, 0.69):
            # Stepped plinth base (Y: -0.74..-0.66)
            m.add_beveled_box(
                px,
                -0.700,
                pz,
                0.300,
                0.080,
                0.300,
                bevel=0.012,
                bevel_bottom=False,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )
            # Fluted beveled shaft (0.26 x 0.94 x 0.26, Y: -0.66..+0.28 -> X opening 1.82m, Z opening 1.12m)
            m.add_beveled_box(
                px,
                -0.190,
                pz,
                0.260,
                0.940,
                0.260,
                bevel=0.032,
                bevel_bottom=False,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )
            # Stepped capital collar (Y: +0.28..+0.36)
            m.add_beveled_box(
                px,
                0.320,
                pz,
                0.300,
                0.080,
                0.300,
                bevel=0.012,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )

    # Sculpted curved/faceted archway spandrel ribs on all 4 sides strictly ABOVE Y=+0.18!
    # Leaves massive 0.92m tall open archway tunnel (Y=-0.74..+0.18) in ALL 4 directions!
    def add_arch_span_x(z_center: float, half_span: float, thick: float) -> None:
        # 6 arch segments from x=-half_span..+half_span, top at Y=+0.36, intrados arching from Y=+0.18 to Y=+0.31
        segs = 6
        z0, z1 = z_center - thick * 0.5, z_center + thick * 0.5
        for i in range(segs):
            t0 = -1.0 + 2.0 * (i / segs)
            t1 = -1.0 + 2.0 * ((i + 1) / segs)
            x0, x1 = t0 * half_span, t1 * half_span
            y0 = 0.18 + 0.13 * math.sqrt(max(0.0, 1.0 - t0 * t0))
            y1 = 0.18 + 0.13 * math.sqrt(max(0.0, 1.0 - t1 * t1))
            m.add_hex(
                (x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1),
                (x0, 0.36, z0), (x1, 0.36, z0), (x1, 0.36, z1), (x0, 0.36, z1),
                uv_top=uv_bl, uv_front=uv_bl, uv_back=uv_bl, uv_side=uv_bl, uv_bottom=uv_br,
            )
        # Decorative neon keystone accent at center crown (Y: +0.29..+0.36)
        m.add_box(0.0, 0.325, z_center, 0.14, 0.070, thick + 0.03, uv_top=uv_tr, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr)

    def add_arch_span_z(x_center: float, half_span: float, thick: float) -> None:
        segs = 6
        x0, x1 = x_center - thick * 0.5, x_center + thick * 0.5
        for i in range(segs):
            t0 = -1.0 + 2.0 * (i / segs)
            t1 = -1.0 + 2.0 * ((i + 1) / segs)
            z0, z1 = t0 * half_span, t1 * half_span
            y0 = 0.18 + 0.13 * math.sqrt(max(0.0, 1.0 - t0 * t0))
            y1 = 0.18 + 0.13 * math.sqrt(max(0.0, 1.0 - t1 * t1))
            m.add_hex(
                (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1),
                (x0, 0.36, z0), (x1, 0.36, z0), (x1, 0.36, z1), (x0, 0.36, z1),
                uv_top=uv_bl, uv_front=uv_bl, uv_back=uv_bl, uv_side=uv_bl, uv_bottom=uv_br,
            )
        m.add_box(x_center, 0.325, 0.0, thick + 0.03, 0.070, 0.14, uv_top=uv_tr, uv_front=uv_tr, uv_back=uv_tr, uv_side=uv_tr)

    add_arch_span_x(0.69, 0.91, 0.22)
    add_arch_span_x(-0.69, 0.91, 0.22)
    add_arch_span_z(1.04, 0.56, 0.22)
    add_arch_span_z(-1.04, 0.56, 0.22)

    # Bold neon magenta/gold cornice fascia & warm cream stucco coffered soffit underside (Y: +0.36..+0.68)
    m.add_beveled_box(
        0.0,
        0.520,
        0.0,
        2.400,
        0.320,
        1.700,
        bevel=0.018,
        bevel_bottom=False,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tr,
        uv_back=uv_tr,
        uv_bottom=uv_br,
    )
    # Wide flat terrazzo rooftop viewing deck crown at exact Y=+0.74 (2.500 x 1.800m, TL terrazzo top!)
    m.add_beveled_box(
        0.0,
        0.710,
        0.0,
        2.500,
        0.060,
        1.800,
        bevel=0.014,
        bevel_bottom=False,
        uv_top=uv_tl,
        uv_front=uv_tr,
        uv_side=uv_tr,
        uv_back=uv_tr,
        uv_bottom=uv_br,
    )
    return m


def build_drafting_table() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 1.850 x 0.880 x 1.050m (X: -0.925..+0.925, Y: -0.440..+0.440, Z: -0.525..+0.525)
    # REUSES EXISTING texture: prop_furniture_wood.png
    # Huge flat climbable warm oak top at Y=+0.440 + wide ~1.48m x 0.74m tall open center under-space!
    wood_uv = uv_rect(0.02, 0.02, 0.98, 0.46)
    dark_wood_uv = uv_rect(0.11, 0.58, 0.32, 0.69)

    # Thick beveled warm oak top slab (Y: +0.36..+0.44, 1.850 x 1.050m)
    m.add_beveled_box(
        0.0,
        0.400,
        0.0,
        1.850,
        0.080,
        1.050,
        bevel=0.016,
        bevel_bottom=False,
        uv_top=wood_uv,
        uv_front=wood_uv,
        uv_side=wood_uv,
        uv_back=wood_uv,
        uv_bottom=dark_wood_uv,
    )
    # Slim recessed dark-oak apron frame strictly at Y=+0.30..+0.36 (leaves 0.74m clear height below!)
    m.add_box(
        0.0,
        0.330,
        0.0,
        1.600,
        0.060,
        0.700,
        uv_top=dark_wood_uv,
        uv_front=dark_wood_uv,
        uv_side=dark_wood_uv,
        uv_back=dark_wood_uv,
        uv_bottom=dark_wood_uv,
    )

    # Slim outer A-frame trestle legs near X=+-0.78 (NO center low stretcher blocking the tunnel!)
    for tx in (-0.78, 0.78):
        x0, x1 = tx - 0.032, tx + 0.032
        # Angled front A-frame leg flaring from Z=+0.42 at floor (Y=-0.44) up to Z=+0.26 at Y=+0.36
        m.add_hex(
            (x0, -0.44, 0.385), (x1, -0.44, 0.385), (x1, -0.44, 0.455), (x0, -0.44, 0.455),
            (x0, 0.36, 0.225), (x1, 0.36, 0.225), (x1, 0.36, 0.295), (x0, 0.36, 0.295),
            uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv, uv_back=wood_uv, uv_bottom=dark_wood_uv,
        )
        # Angled back A-frame leg flaring from Z=-0.42 at floor (Y=-0.44) up to Z=-0.26 at Y=+0.36
        m.add_hex(
            (x0, -0.44, -0.455), (x1, -0.44, -0.455), (x1, -0.44, -0.385), (x0, -0.44, -0.385),
            (x0, 0.36, -0.295), (x1, 0.36, -0.295), (x1, 0.36, -0.225), (x0, 0.36, -0.225),
            uv_top=wood_uv, uv_front=wood_uv, uv_side=wood_uv, uv_back=wood_uv, uv_bottom=dark_wood_uv,
        )
        # High horizontal cross-tie on EACH outer A-frame ONLY (strictly inside outer A-frame at X=+-0.78)
        m.add_box(tx, 0.210, 0.0, 0.056, 0.055, 0.560, uv_top=dark_wood_uv, uv_front=dark_wood_uv, uv_side=dark_wood_uv, uv_back=dark_wood_uv)
        # Low outer foot shoe connecting front & back leg of that same outer A-frame (Z only, X=+-0.78)
        m.add_box(tx, -0.420, 0.0, 0.072, 0.040, 0.920, uv_top=dark_wood_uv, uv_front=dark_wood_uv, uv_side=dark_wood_uv, uv_back=dark_wood_uv)
    return m


# =============================================================================
# 4 ICONIC 1990s SHOPPING MALL ARCHITECTURAL LANDMARKS (SPRINT 6 — 79 TOTAL)
# =============================================================================


def build_escalator_ramp() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 1.250 x 0.860 x 2.500m (X: -0.625..+0.625, Y: -0.430..+0.430, Z: -1.250..+1.250)
    # texture: prop_escalator.png
    # Low end at +Z (Y=-0.430 at Z=+1.250), rising smoothly to high end at -Z (Y=+0.430 at Z=-1.250)
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Ribbed brushed-steel stair treads w/ safety-yellow edges
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Smoked teal-tinted glass balustrade panels
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Brushed steel skirting, truss chassis & step risers
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Chunky black rubber moving handrail

    # 1. Bottom comb-plate landing at +Z (Z: +1.05..+1.25, Y: -0.430..-0.390, X: -0.46..+0.46)
    m.add_box(
        0.0,
        -0.410,
        1.150,
        0.920,
        0.040,
        0.200,
        uv_top=uv_tl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )

    # 2. Solid sloped brushed-steel underside truss spine beneath steps (Z: -0.95..+1.05, X: -0.46..+0.46)
    m.add_hex(
        (-0.460, -0.430, -0.950),
        (0.460, -0.430, -0.950),
        (0.460, -0.430, 1.050),
        (-0.460, -0.430, 1.050),
        (-0.460, 0.350, -0.950),
        (0.460, 0.350, -0.950),
        (0.460, -0.390, 1.050),
        (-0.460, -0.390, 1.050),
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )

    # 3. 10 crisp stepped ribbed brushed-steel stair treads (X: -0.46..+0.46, Z: +1.05..-0.95, Y: -0.39..+0.39)
    n_steps = 10
    step_dz = 2.000 / n_steps  # 0.200m each
    step_dy = 0.780 / n_steps  # 0.078m each -> step 0 top = -0.312, step 9 top = +0.390
    for i in range(n_steps):
        z_front = 1.050 - i * step_dz
        z_back = z_front - step_dz
        y_top = -0.390 + (i + 1) * step_dy
        y_bot = max(-0.430, y_top - 0.110)
        m.add_box(
            0.0,
            (y_bot + y_top) * 0.5,
            (z_front + z_back) * 0.5,
            0.920,
            y_top - y_bot,
            step_dz,
            uv_top=uv_tl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )

    # 4. Top comb-plate landing & upper brushed-steel housing at -Z (Z: -1.25..-0.95, flat top flush at Y=+0.430)
    m.add_box(
        0.0,
        -0.020,
        -1.100,
        0.920,
        0.820,
        0.300,
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    m.add_box(
        0.0,
        0.410,
        -1.100,
        0.920,
        0.040,
        0.300,
        uv_top=uv_tl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )

    # Helper to sweep a closed 2D (outer, inner) YZ profile across x0..x1 with outward normals
    def add_rail_loop(
        x0: float,
        x1: float,
        outer_yz: List[Tuple[float, float]],
        inner_yz: List[Tuple[float, float]],
        uv: UVQuad,
    ) -> None:
        n_st = len(outer_yz)
        for k in range(n_st - 1):
            ya_o, za_o = outer_yz[k]
            yb_o, zb_o = outer_yz[k + 1]
            ya_i, za_i = inner_yz[k]
            yb_i, zb_i = inner_yz[k + 1]

            a0o, a1o = (x0, ya_o, za_o), (x1, ya_o, za_o)
            b0o, b1o = (x0, yb_o, zb_o), (x1, yb_o, zb_o)
            a0i, a1i = (x0, ya_i, za_i), (x1, ya_i, za_i)
            b0i, b1i = (x0, yb_i, zb_i), (x1, yb_i, zb_i)

            # Outer top/nose face
            m.add_quad(a0o, a1o, b1o, b0o, *uv)
            # Inner underside face
            m.add_quad(b0i, b1i, a1i, a0i, *uv)
            # Left (-X) face
            m.add_quad(b0i, a0i, a0o, b0o, *uv)
            # Right (+X) face
            m.add_quad(a1i, b1i, b1o, a1o, *uv)

        # End caps
        y0_o, z0_o = outer_yz[0]
        y0_i, z0_i = inner_yz[0]
        m.add_quad((x0, y0_i, z0_i), (x1, y0_i, z0_i), (x1, y0_o, z0_o), (x0, y0_o, z0_o), *uv)
        yn_o, zn_o = outer_yz[-1]
        yn_i, zn_i = inner_yz[-1]
        m.add_quad((x1, yn_i, zn_i), (x0, yn_i, zn_i), (x0, yn_o, zn_o), (x1, yn_o, zn_o), *uv)

    # Handrail YZ profile: rounded bottom newel at Z=+1.25 (up to Y=-0.08),
    # rises parallel above glass balustrade to exact Y=+0.430 at Z=-0.55,
    # levels along top landing at Y=+0.430, curves down into upper housing at Z=-1.25.
    rail_outer_yz = [
        (-0.295, 1.150),
        (-0.240, 1.232),
        (-0.160, 1.250),
        (-0.098, 1.220),
        (-0.080, 1.160),
        (-0.080, 1.000),
        (0.175, 0.225),
        (0.430, -0.550),
        (0.430, -1.140),
        (0.405, -1.215),
        (0.340, -1.250),
        (0.265, -1.220),
    ]
    rail_inner_yz = [
        (-0.245, 1.135),
        (-0.205, 1.175),
        (-0.160, 1.192),
        (-0.135, 1.172),
        (-0.135, 1.145),
        (-0.135, 0.985),
        (0.120, 0.210),
        (0.375, -0.565),
        (0.375, -1.125),
        (0.355, -1.170),
        (0.320, -1.192),
        (0.275, -1.165),
    ]

    # 5. Left & right brushed-steel skirting trusses, smoked-teal glass balustrades & black rubber handrails
    for sgn in (-1.0, 1.0):
        sx0 = 0.460 if sgn > 0 else -0.605
        sx1 = 0.605 if sgn > 0 else -0.460

        # Bottom landing side skirt housing (Z: +1.00..+1.22, Y: -0.430..-0.310)
        m.add_box(
            sgn * 0.5325,
            -0.370,
            1.110,
            0.145,
            0.120,
            0.220,
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )
        # Main sloped side skirt truss (Z: -0.55..+1.00, Y top rises from -0.310 to +0.245)
        m.add_hex(
            (sx0, -0.430, -0.550),
            (sx1, -0.430, -0.550),
            (sx1, -0.430, 1.000),
            (sx0, -0.430, 1.000),
            (sx0, 0.245, -0.550),
            (sx1, 0.245, -0.550),
            (sx1, -0.310, 1.000),
            (sx0, -0.310, 1.000),
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )
        # Upper sloped transition skirt (Z: -0.95..-0.55, Y top rises from +0.245 to +0.340)
        m.add_hex(
            (sx0, -0.430, -0.950),
            (sx1, -0.430, -0.950),
            (sx1, -0.430, -0.550),
            (sx0, -0.430, -0.550),
            (sx0, 0.340, -0.950),
            (sx1, 0.340, -0.950),
            (sx1, 0.245, -0.550),
            (sx0, 0.245, -0.550),
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )
        # Upper brushed-steel landing housing (Z: -1.25..-0.95, Y: -0.430..+0.375)
        m.add_box(
            sgn * 0.5325,
            -0.0275,
            -1.100,
            0.145,
            0.805,
            0.300,
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )

        # Outer brushed-chrome deck trim & rub-rail hitting exact X = +-0.625!
        ox0 = 0.605 if sgn > 0 else -0.625
        ox1 = 0.625 if sgn > 0 else -0.605
        m.add_hex(
            (ox0, 0.190, -0.550),
            (ox1, 0.190, -0.550),
            (ox1, -0.365, 1.000),
            (ox0, -0.365, 1.000),
            (ox0, 0.245, -0.550),
            (ox1, 0.245, -0.550),
            (ox1, -0.310, 1.000),
            (ox0, -0.310, 1.000),
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )
        m.add_box(
            sgn * 0.615,
            -0.338,
            1.100,
            0.020,
            0.056,
            0.200,
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )
        m.add_box(
            sgn * 0.615,
            0.345,
            -1.100,
            0.020,
            0.060,
            0.300,
            uv_top=uv_bl,
            uv_front=uv_bl,
            uv_side=uv_bl,
            uv_back=uv_bl,
            uv_bottom=uv_bl,
        )

        # Smoked-teal glass balustrades (X: +-0.54, thick 0.040m, TR UV)
        gx0 = sgn * 0.540 - 0.020
        gx1 = sgn * 0.540 + 0.020
        # Bottom landing glass panel (Z: +1.00..+1.16, Y: -0.310..-0.135)
        m.add_box(
            sgn * 0.540,
            -0.2225,
            1.080,
            0.040,
            0.175,
            0.160,
            uv_top=uv_tr,
            uv_front=uv_tr,
            uv_side=uv_tr,
            uv_back=uv_tr,
            uv_bottom=uv_tr,
        )
        # Main sloped smoked-teal glass panel (Z: -0.55..+1.00, rises boldly above steps!)
        m.add_hex(
            (gx0, 0.245, -0.550),
            (gx1, 0.245, -0.550),
            (gx1, -0.310, 1.000),
            (gx0, -0.310, 1.000),
            (gx0, 0.375, -0.550),
            (gx1, 0.375, -0.550),
            (gx1, -0.135, 1.000),
            (gx0, -0.135, 1.000),
            uv_top=uv_tr,
            uv_front=uv_tr,
            uv_side=uv_tr,
            uv_back=uv_tr,
            uv_bottom=uv_tr,
        )
        # Upper tapered glass transition into top landing housing (Z: -0.95..-0.55)
        m.add_hex(
            (gx0, 0.340, -0.950),
            (gx1, 0.340, -0.950),
            (gx1, 0.245, -0.550),
            (gx0, 0.245, -0.550),
            (gx0, 0.375, -0.950),
            (gx1, 0.375, -0.950),
            (gx1, 0.375, -0.550),
            (gx0, 0.375, -0.550),
            uv_top=uv_tr,
            uv_front=uv_tr,
            uv_side=uv_tr,
            uv_back=uv_tr,
            uv_bottom=uv_tr,
        )

        # Chunky black rubber moving handrail (width 0.090m centered at X=+-0.540, BR UV)
        rx0 = sgn * 0.540 - 0.045
        rx1 = sgn * 0.540 + 0.045
        add_rail_loop(rx0, rx1, rail_outer_yz, rail_inner_yz, uv_br)

    return m


def build_mall_balcony() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 3.200 x 1.360 x 2.000m (X: -1.600..+1.600, Y: -0.680..+0.680, Z: -1.000..+1.000)
    # texture: prop_mall_balcony.png
    # 0.940m completely open crawl-under archway (Y=-0.680..+0.260, ZERO tris in X in (-1.28,+1.28) or Z in (-0.68,+0.68))!
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Cream & mint terrazzo mezzanine deck top
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Pastel-teal & coral neon fascia & guardrail strip
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Fluted terrazzo corner columns, soffit & guardrail sill
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Gleaming brass capitals, bullnose trim, stanchions & handrail

    # 1. 4 sculpted terrazzo corner columns at X=+-1.44, Z=+-0.84 (strictly |X|>=1.280 and |Z|>=0.680 below Y=+0.260)
    for px in (-1.440, 1.440):
        for pz in (-0.840, 0.840):
            # Beveled plinth base (0.32 x 0.08 x 0.32, Y: -0.680..-0.600, outer reaches exact +-1.60 / +-1.00)
            m.add_beveled_box(
                px,
                -0.640,
                pz,
                0.320,
                0.080,
                0.320,
                bevel=0.014,
                bevel_bottom=False,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )
            # Brass plinth accent ring (Y: -0.600..-0.576)
            m.add_beveled_box(
                px,
                -0.588,
                pz,
                0.284,
                0.024,
                0.284,
                bevel=0.008,
                uv_top=uv_br,
                uv_front=uv_br,
                uv_side=uv_br,
                uv_back=uv_br,
                uv_bottom=uv_br,
            )
            # Fluted beveled terrazzo column shaft (0.26 x 0.756 x 0.26, Y: -0.576..+0.180)
            m.add_beveled_box(
                px,
                -0.198,
                pz,
                0.260,
                0.756,
                0.260,
                bevel=0.032,
                bevel_bottom=False,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )
            # Stepped gleaming brass capital collar & abacus (Y: +0.180..+0.260)
            m.add_beveled_box(
                px,
                0.198,
                pz,
                0.292,
                0.036,
                0.292,
                bevel=0.010,
                uv_top=uv_br,
                uv_front=uv_br,
                uv_side=uv_br,
                uv_back=uv_br,
                uv_bottom=uv_br,
            )
            m.add_beveled_box(
                px,
                0.238,
                pz,
                0.320,
                0.044,
                0.320,
                bevel=0.012,
                uv_top=uv_br,
                uv_front=uv_br,
                uv_side=uv_br,
                uv_back=uv_br,
                uv_bottom=uv_br,
            )

    # 2. Mezzanine perimeter neon-teal & coral fascia apron & coffered underside soffit (strictly Y: +0.260..+0.560)
    # Recessed coffered soffit ceiling core (Y: +0.305..+0.560, X: -1.56..+1.56, Z: -0.84..+0.96)
    m.add_box(
        0.0,
        0.4325,
        0.060,
        3.120,
        0.255,
        1.800,
        uv_top=uv_bl,
        uv_front=uv_tr,
        uv_side=uv_tr,
        uv_back=uv_tr,
        uv_bottom=uv_bl,
    )
    # Coffered perimeter drop beams framing underside soffit (Y: +0.260..+0.305, strictly >= +0.260)
    m.add_box(0.0, 0.2825, 0.870, 3.120, 0.045, 0.180, uv_top=uv_bl, uv_front=uv_tr, uv_side=uv_tr, uv_back=uv_bl, uv_bottom=uv_bl)
    m.add_box(0.0, 0.2825, -0.750, 3.120, 0.045, 0.180, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_tr, uv_back=uv_tr, uv_bottom=uv_bl)
    m.add_box(-1.470, 0.2825, 0.060, 0.180, 0.045, 1.440, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_tr, uv_back=uv_bl, uv_bottom=uv_bl)
    m.add_box(1.470, 0.2825, 0.060, 0.180, 0.045, 1.440, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_tr, uv_back=uv_bl, uv_bottom=uv_bl)
    # Center coffer cross-rib on underside (Y: +0.275..+0.305, strictly >= +0.260)
    m.add_box(0.0, 0.290, 0.060, 0.160, 0.030, 1.440, uv_top=uv_bl, uv_front=uv_bl, uv_side=uv_bl, uv_back=uv_bl, uv_bottom=uv_bl)
    # Gleaming brass fascia bottom trim molding on the 3 open perimeter sides (Y: +0.260..+0.286)
    m.add_box(0.0, 0.273, 0.968, 3.156, 0.026, 0.020, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br, uv_back=uv_br, uv_bottom=uv_br)
    m.add_box(-1.568, 0.273, 0.060, 0.020, 0.026, 1.816, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br, uv_back=uv_br, uv_bottom=uv_br)
    m.add_box(1.568, 0.273, 0.060, 0.020, 0.026, 1.816, uv_top=uv_br, uv_front=uv_br, uv_side=uv_br, uv_back=uv_br, uv_bottom=uv_br)

    # 3. Thick cream/mint terrazzo & brass mezzanine floor slab (Y: +0.560..+0.680, X: -1.600..+1.600, Z: -0.840..+1.000)
    # Flat walkable terrazzo top deck flush at exact Y=+0.680 (X: -1.550..+1.550, Z: -0.840..+0.950)
    m.add_box(
        0.0,
        0.620,
        0.055,
        3.100,
        0.120,
        1.790,
        uv_top=uv_tl,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Gleaming brass bullnose edge trim along +Z, -X, +X keeping all 3 sides completely open & flush at Y=+0.680!
    m.add_beveled_box(
        0.0,
        0.620,
        0.975,
        3.200,
        0.120,
        0.050,
        bevel=0.010,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    m.add_beveled_box(
        -1.575,
        0.620,
        0.055,
        0.050,
        0.120,
        1.790,
        bevel=0.010,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    m.add_beveled_box(
        1.575,
        0.620,
        0.055,
        0.050,
        0.120,
        1.790,
        bevel=0.010,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )

    # 4. Decorative low neon-teal/brass guardrail gallery along ONLY the -Z back rim (Z: -1.000..-0.860)
    # Crisp 0.020m visible reveal between slab back edge (Z=-0.840) and guardrail front edge (Z=-0.860)!
    # Lower dark sill resting on rear capitals (Y: +0.260..+0.340, Z: -0.990..-0.840, BL UV)
    m.add_beveled_box(
        0.0,
        0.300,
        -0.915,
        3.200,
        0.080,
        0.150,
        bevel=0.008,
        bevel_bottom=False,
        uv_top=uv_bl,
        uv_front=uv_bl,
        uv_side=uv_bl,
        uv_back=uv_bl,
        uv_bottom=uv_bl,
    )
    # Glowing teal/coral neon balustrade strip (Y: +0.380..+0.610, Z: -0.960..-0.900, TR UV)
    m.add_box(
        0.0,
        0.495,
        -0.930,
        3.080,
        0.230,
        0.060,
        uv_top=uv_tr,
        uv_front=uv_tr,
        uv_side=uv_tr,
        uv_back=uv_tr,
        uv_bottom=uv_tr,
    )
    # 7 gleaming vertical brass stanchion posts (Y: +0.340..+0.670, Z: -0.930, BR UV)
    for i in range(7):
        sx = -1.520 + (i / 6.0) * 3.040
        m.add_beveled_box(
            sx,
            0.505,
            -0.930,
            0.064,
            0.330,
            0.088,
            bevel=0.008,
            bevel_bottom=False,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
    # Gleaming beveled brass top handrail bar (Y: +0.640..+0.680, Z: -1.000..-0.860, X: -1.600..+1.600, BR UV)
    m.add_beveled_box(
        0.0,
        0.660,
        -0.930,
        3.200,
        0.040,
        0.140,
        bevel=0.010,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    return m


def build_mall_planter() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 2.100 x 0.560 x 1.200m (X: -1.050..+1.050, Y: -0.280..+0.280, Z: -0.600..+0.600)
    # texture: prop_mall_planter.png
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)  # Smooth sunlit cream-rose terrazzo seating rim top
    uv_tr = uv_rect(0.53, 0.03, 0.97, 0.47)  # Cream-rose terrazzo outer side walls w/ pastel-teal trim stripe
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)  # Rich dark organic mulch soil
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)  # Bright retro 1990s mall palm green leaves

    def oct_ring(hx: float, hz: float, ch: float) -> List[Tuple[float, float]]:
        """8-vertex chamfered octagon ordered CCW in (X, -Z) for outward side & +Y top normals."""
        return [
            (-hx + ch, hz),
            (hx - ch, hz),
            (hx, hz - ch),
            (hx, -hz + ch),
            (hx - ch, -hz),
            (-hx + ch, -hz),
            (-hx, -hz + ch),
            (-hx, hz - ch),
        ]

    def add_oct_band(
        ring_lo: List[Tuple[float, float]],
        y_lo: float,
        ring_hi: List[Tuple[float, float]],
        y_hi: float,
        uv: UVQuad,
        inward: bool = False,
    ) -> None:
        n = len(ring_lo)
        for i in range(n):
            inext = (i + 1) % n
            x0, z0 = ring_lo[i]
            x1, z1 = ring_lo[inext]
            tx0, tz0 = ring_hi[i]
            tx1, tz1 = ring_hi[inext]
            if not inward:
                m.add_quad((x0, y_lo, z0), (x1, y_lo, z1), (tx1, y_hi, tz1), (tx0, y_hi, tz0), *uv)
            else:
                m.add_quad((x1, y_lo, z1), (x0, y_lo, z0), (tx0, y_hi, tz0), (tx1, y_hi, tz1), *uv)

    def add_oct_cap(ring: List[Tuple[float, float]], y: float, up: bool, uv_box: Tuple[float, float, float, float], hx: float, hz: float) -> None:
        u0, v0, u1, v1 = uv_box
        cu, cv = (u0 + u1) * 0.5, (v0 + v1) * 0.5

        def pt_uv(x: float, z: float) -> Vec2:
            return (
                u0 + ((x + hx) / (2.0 * hx)) * (u1 - u0),
                v0 + ((z + hz) / (2.0 * hz)) * (v1 - v0),
            )

        center = (0.0, y, 0.0)
        n = len(ring)
        for i in range(n):
            inext = (i + 1) % n
            x0, z0 = ring[i]
            x1, z1 = ring[inext]
            if up:
                m.add_tri(center, (x0, y, z0), (x1, y, z1), (cu, cv), pt_uv(x0, z0), pt_uv(x1, z1))
            else:
                m.add_tri(center, (x1, y, z1), (x0, y, z0), (cu, cv), pt_uv(x1, z1), pt_uv(x0, z0))

    # 1. Recessed octagonal chamfered toe-kick plinth (Y: -0.280..-0.220, TR UV)
    r_plinth = oct_ring(0.930, 0.480, 0.200)
    add_oct_band(r_plinth, -0.280, r_plinth, -0.220, uv_tr)
    add_oct_cap(r_plinth, -0.280, up=False, uv_box=(0.53, 0.03, 0.97, 0.47), hx=0.930, hz=0.480)

    # 2. Wide chamfered cream-rose terrazzo planter box body (Y: -0.220..+0.200, TR UV)
    r_body = oct_ring(0.990, 0.540, 0.220)
    # Underside step connecting plinth to body
    add_oct_band(r_plinth, -0.220, r_body, -0.220, uv_tr, inward=True)
    # Outer vertical planter walls
    add_oct_band(r_body, -0.220, r_body, 0.200, uv_tr)

    # 3. Wide overhanging flat climbable beveled octagonal terrazzo seating rim (Y: +0.200..+0.280, TL UV)
    # Outer footprint exact 2.100 x 1.200m (hx=1.050, hz=0.600); inner well open X:-0.76..+0.76, Z:-0.34..+0.34
    r_rim_out = oct_ring(1.050, 0.600, 0.240)
    r_rim_top_out = oct_ring(1.034, 0.584, 0.232)
    r_rim_top_in = oct_ring(0.772, 0.352, 0.144)
    r_rim_in = oct_ring(0.760, 0.340, 0.140)

    # Underside overhang connecting body to outer rim
    add_oct_band(r_body, 0.200, r_rim_out, 0.200, uv_tr, inward=True)
    # Outer rim vertical face (Y: +0.200..+0.264) & top outer bevel (Y: +0.264..+0.280)
    add_oct_band(r_rim_out, 0.200, r_rim_out, 0.264, uv_tl)
    add_oct_band(r_rim_out, 0.264, r_rim_top_out, 0.280, uv_tl)
    # Wide flat climbable octagonal seating ledge ring at exact Y=+0.280 (TL UV)
    n = len(r_rim_top_out)
    for i in range(n):
        inext = (i + 1) % n
        ox0, oz0 = r_rim_top_out[i]
        ox1, oz1 = r_rim_top_out[inext]
        ix0, iz0 = r_rim_top_in[i]
        ix1, iz1 = r_rim_top_in[inext]
        m.add_quad((ox0, 0.280, oz0), (ox1, 0.280, oz1), (ix1, 0.280, iz1), (ix0, 0.280, iz0), *uv_tl)
    # Inner rim top bevel (Y: +0.280..+0.268) & inner lip wall (Y: +0.268..+0.200)
    add_oct_band(r_rim_in, 0.268, r_rim_top_in, 0.280, uv_tl, inward=True)
    add_oct_band(r_rim_in, 0.200, r_rim_in, 0.268, uv_tl, inward=True)

    # 4. Inner stone liner walls (Y: +0.120..+0.200) & recessed dark mulch soil bed (Y: +0.120, BL UV)
    add_oct_band(r_rim_in, 0.120, r_rim_in, 0.200, uv_tr, inward=True)
    add_oct_cap(r_rim_in, 0.120, up=True, uv_box=(0.03, 0.53, 0.47, 0.97), hx=0.760, hz=0.340)

    # 5. Pair of lush sculptural low-poly 1990s mall palm accent tufts at X=-0.56 and X=+0.56, Z=0.0
    # Leaves center deck & seating rim clean and unobstructed; strictly Y <= +0.280!
    for px in (-0.560, 0.560):
        # Gentle organic mulch mound at palm base (Y: +0.120..+0.138, BL UV)
        m.add_lathe(
            px,
            0.0,
            [(0.120, 0.145, 0.94), (0.132, 0.085, 0.78), (0.138, 0.035, 0.62)],
            segments=8,
            wrap_uv_x=(0.05, 0.45),
            cap_bottom=False,
            cap_top=False,
        )
        # Flared palm stem core (Y: +0.120..+0.195, BR dark-green stem base)
        m.add_lathe(
            px,
            0.0,
            [(0.120, 0.048, 0.95), (0.155, 0.036, 0.78), (0.195, 0.024, 0.60)],
            segments=6,
            wrap_uv_x=(0.55, 0.95),
            cap_bottom=False,
            cap_top=True,
            cap_top_uv_center=(0.75, 0.75),
            cap_top_uv_scale=0.08,
        )
        # Lower outer ring: 6 sculpted faceted arching palm fronds (BR UV)
        for k in range(6):
            ang = k * (math.tau / 6.0)
            m.add_arched_frond(
                ang,
                [
                    (0.015, 0.155, 0.0, 0.0),
                    (0.105, 0.238, 0.014, 0.046),
                    (0.195, 0.226, 0.010, 0.036),
                    (0.250, 0.175, 0.0, 0.0),
                ],
                thickness=0.010,
                uv_bounds=(0.54, 0.54, 0.96, 0.96),
                cx=px,
                cz=0.0,
            )
        # Upper inner crown ring: 6 staggered arching palm fronds peaking flush at exact Y=+0.280!
        for k in range(6):
            ang = (k + 0.5) * (math.tau / 6.0)
            m.add_arched_frond(
                ang,
                [
                    (0.012, 0.180, 0.0, 0.0),
                    (0.075, 0.262, 0.013, 0.040),
                    (0.145, 0.264, 0.011, 0.030),
                    (0.192, 0.230, 0.0, 0.0),
                ],
                thickness=0.010,
                uv_bounds=(0.54, 0.54, 0.96, 0.96),
                cx=px,
                cz=0.0,
            )

    return m


def build_storefront_arch() -> LowPolyMeshBuilder:
    m = LowPolyMeshBuilder()
    # Exact 3.400 x 3.200 x 0.450m (X: -1.700..+1.700, Y: -1.600..+1.600, Z: -0.225..+0.225)
    # texture: prop_storefront_neon.png
    # MASSIVE 2.60m wide x 2.45m tall open walk-through portal (ZERO tris in X in (-1.30,+1.30) & Y in [-1.60,+0.85))!
    uv_tl = uv_rect(0.03, 0.03, 0.47, 0.47)       # Backlit 90s electric cyan/pink/gold neon marquee signboard art
    uv_tr_cyan = uv_rect(0.54, 0.02, 0.96, 0.15)  # Top Electric Cyan neon tube band
    uv_tr_pink = uv_rect(0.54, 0.19, 0.96, 0.31)  # Center Hot-Pink neon tube band
    uv_tr_gold = uv_rect(0.54, 0.36, 0.96, 0.48)  # Bottom Warm Gold neon tube band
    uv_bl = uv_rect(0.03, 0.53, 0.47, 0.97)       # Retro 1990s mall 4x4 glossy ceramic square tiles
    uv_br = uv_rect(0.53, 0.53, 0.97, 0.97)       # Dark slate-plum & brushed-chrome housing / cornice / plinths

    # 1. Twin retro tiled side columns centered at X=+-1.50 (strictly |X| in [1.300, 1.700], Y: -1.600..+0.850)
    for sgn in (-1.0, 1.0):
        px = sgn * 1.500
        # Stepped dark-chrome plinth base (Y: -1.600..-1.460, 0.400 x 0.450m)
        m.add_box(
            px,
            -1.555,
            0.0,
            0.400,
            0.090,
            0.450,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
        m.add_beveled_box(
            px,
            -1.485,
            0.0,
            0.370,
            0.050,
            0.416,
            bevel=0.010,
            bevel_bottom=False,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
        # Retro mall ceramic tile shaft split into 4 crisp square-tile segments (Y: -1.460..+0.740, 0.340 x 0.380m)
        seg_h = 2.200 / 4.0  # 0.550m each
        for k in range(4):
            cy = -1.460 + (k + 0.5) * seg_h
            m.add_box(
                px,
                cy,
                0.0,
                0.340,
                seg_h,
                0.380,
                uv_top=uv_bl,
                uv_front=uv_bl,
                uv_side=uv_bl,
                uv_back=uv_bl,
                uv_bottom=uv_bl,
            )
        # Vertical glowing cyan (outer) & hot-pink (inner portal edge) neon accent strips on front & back (+Z / -Z)
        for zsgn in (-1.0, 1.0):
            nz = zsgn * 0.200
            m.add_beveled_box(
                px + sgn * 0.145,
                -0.360,
                nz,
                0.032,
                2.120,
                0.024,
                bevel=0.005,
                uv_top=uv_tr_cyan,
                uv_front=uv_tr_cyan,
                uv_side=uv_tr_cyan,
                uv_back=uv_tr_cyan,
                uv_bottom=uv_tr_cyan,
            )
            m.add_beveled_box(
                px - sgn * 0.145,
                -0.360,
                nz,
                0.032,
                2.120,
                0.024,
                bevel=0.005,
                uv_top=uv_tr_pink,
                uv_front=uv_tr_pink,
                uv_side=uv_tr_pink,
                uv_back=uv_tr_pink,
                uv_bottom=uv_tr_pink,
            )
        # Sculpted capital collar (Y: +0.740..+0.850, 0.400 x 0.450m)
        m.add_beveled_box(
            px,
            0.7625,
            0.0,
            0.370,
            0.045,
            0.416,
            bevel=0.008,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )
        m.add_beveled_box(
            px,
            0.8175,
            0.0,
            0.400,
            0.065,
            0.450,
            bevel=0.010,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )

    # 2. Wide glowing overhead neon marquee fascia header (Y: +0.850..+1.600, full X: -1.700..+1.700 = 3.400m)
    # Lower soffit beam resting cleanly on twin capitals (Y: +0.850..+0.940, 3.400 x 0.450m, BR UV)
    m.add_beveled_box(
        0.0,
        0.895,
        0.0,
        3.400,
        0.090,
        0.450,
        bevel=0.012,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    # Main backlit marquee signboard (Y: +0.940..+1.480, 3.320 x 0.390m; front & back TL neon art, sides BR)
    m.add_box(
        0.0,
        1.210,
        0.0,
        3.320,
        0.540,
        0.390,
        uv_top=uv_br,
        uv_front=uv_tl,
        uv_side=uv_br,
        uv_back=uv_tl,
        uv_bottom=uv_br,
    )
    # Art-deco dark-chrome end-cap framing mullions at X=+-1.660 (reaching exact X=+-1.700)
    for sx in (-1.660, 1.660):
        m.add_beveled_box(
            sx,
            1.210,
            0.0,
            0.080,
            0.540,
            0.430,
            bevel=0.010,
            uv_top=uv_br,
            uv_front=uv_br,
            uv_side=uv_br,
            uv_back=uv_br,
            uv_bottom=uv_br,
        )

    # 3. Sculpted 3D protruding neon tube rails on BOTH +Z front and -Z back faces (reaching exact Z=+-0.225)
    neon_rails = [
        (1.400, uv_tr_cyan),  # Top Electric Cyan tube
        (1.210, uv_tr_pink),  # Center Hot-Pink tube
        (1.020, uv_tr_gold),  # Bottom Warm Gold tube
    ]
    for zsgn in (-1.0, 1.0):
        tz = zsgn * 0.210
        for ny, nuv in neon_rails:
            m.add_beveled_box(
                0.0,
                ny,
                tz,
                3.240,
                0.038,
                0.030,
                bevel=0.008,
                uv_top=nuv,
                uv_front=nuv,
                uv_side=nuv,
                uv_back=nuv,
                uv_bottom=nuv,
            )
        # Chrome neon tube mounting standoffs
        for bx in (-1.180, 0.0, 1.180):
            m.add_box(
                bx,
                1.210,
                zsgn * 0.201,
                0.036,
                0.440,
                0.016,
                uv_top=uv_br,
                uv_front=uv_br,
                uv_side=uv_br,
                uv_back=uv_br,
                uv_bottom=uv_br,
            )

    # 4. Stepped beveled dark-plum/chrome art-deco crown cornice cap (Y: +1.480..+1.600, exact top Y=+1.600, BR UV)
    m.add_beveled_box(
        0.0,
        1.5125,
        0.0,
        3.400,
        0.065,
        0.450,
        bevel=0.012,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    m.add_beveled_box(
        0.0,
        1.5725,
        0.0,
        3.260,
        0.055,
        0.410,
        bevel=0.012,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
    )
    # Central art-deco stepped pediment crest flush at exact Y=+1.600
    m.add_beveled_box(
        0.0,
        1.5725,
        0.0,
        1.400,
        0.055,
        0.450,
        bevel=0.012,
        uv_top=uv_br,
        uv_front=uv_br,
        uv_side=uv_br,
        uv_back=uv_br,
        uv_bottom=uv_br,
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
        # 7 architectural furniture, ramp & patrol hazard meshes
        "study_desk": build_study_desk,
        "coffee_table": build_coffee_table,
        "kitchen_counter": build_kitchen_counter,
        "vhs_shelf": build_vhs_shelf,
        "dining_table": build_dining_table,
        "ramp_wedge": build_ramp_wedge,
        "patrol_hazard": build_patrol_hazard,
        # 8 lived-in 90s furniture, decor & clutter meshes
        "bookshelf": build_bookshelf,
        "file_cabinet": build_file_cabinet,
        "potted_plant": build_potted_plant,
        "floor_lamp": build_floor_lamp,
        "trash_bin": build_trash_bin,
        "couch_sofa": build_couch_sofa,
        "tv_stand": build_tv_stand,
        "magazine_pile": build_magazine_pile,
        # 6 researched sculpted props & landmarks
        "desk_phone": build_desk_phone,
        "cash_register": build_cash_register,
        "shopping_cart": build_shopping_cart,
        "copy_machine": build_copy_machine,
        "mall_bench": build_mall_bench,
        "mall_fountain": build_mall_fountain,
        # 6 natural climb / bridge objects + 2 central vertical zone landmarks
        "skateboard_ramp": build_skateboard_ramp,
        "book_steps": build_book_steps,
        "binder_ramp": build_binder_ramp,
        "ruler_bridge": build_ruler_bridge,
        "ironing_board": build_ironing_board,
        "pallet_ramp": build_pallet_ramp,
        "kitchen_island": build_kitchen_island,
        "display_pyramid": build_display_pyramid,
        # 10 sculpted 90s nostalgia props (Sprint 5)
        "paperclip_pile": build_paperclip_pile,
        "tamagotchi": build_tamagotchi,
        "cassette_tape": build_cassette_tape,
        "game_cartridge": build_game_cartridge,
        "donut_box": build_donut_box,
        "desk_lamp": build_desk_lamp,
        "lava_lamp": build_lava_lamp,
        "pc_tower": build_pc_tower,
        "printer_inkjet": build_printer_inkjet,
        "shopping_basket": build_shopping_basket,
        # 4 big over-and-under architectural furniture landmarks
        "loft_bed": build_loft_bed,
        "conference_table": build_conference_table,
        "mall_arch_kiosk": build_mall_arch_kiosk,
        "drafting_table": build_drafting_table,
        # 4 iconic 1990s shopping mall architectural landmarks (79 total)
        "escalator_ramp": build_escalator_ramp,
        "mall_balcony": build_mall_balcony,
        "mall_planter": build_mall_planter,
        "storefront_arch": build_storefront_arch,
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
