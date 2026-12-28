"""
Blender Python (bpy) Neo-PS1 Prop & Asset Generator for Late-Stage Katamari.

Run inside Blender's Scripting tab OR headless from your terminal:
  blender --background --python tools/blender/generate_90s_props_blender.py -- --out godot/assets/models

What this script does:
  1. Builds editable, flat-shaded low-poly meshes (12-160 tris each) centered at (0,0,0)
     so they stick cleanly onto the Katamari ball or sit flush in the arena.
  2. Applies clean Smart/Box/Cylinder UV unwrapping and wires Nearest-Neighbor texture nodes
     pointing to `godot/assets/textures/`.
  3. Saves an editable `90s_bedroom_props.blend` showcase scene AND exports individual
     Godot-ready `.glb` files into `--out`.
"""

import argparse
import math
import sys
from pathlib import Path

import bmesh
import bpy


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_ps1_material(name: str, texture_path: Path | None) -> bpy.types.Material:
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.92
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.1
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    if texture_path and texture_path.exists():
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(str(texture_path))
        tex.interpolation = "Closest"  # Nearest-neighbor crisp PS1 pixels!
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])

    return mat


def finish_mesh(obj: bpy.types.Object, mat: bpy.types.Material) -> bpy.types.Object:
    # Ensure flat-shaded Neo-PS1 look
    for poly in obj.data.polygons:
        poly.use_smooth = False
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)

    # Smart UV unwrap for quick clean edits
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    obj.select_set(False)
    return obj


def create_box_prop(
    name: str,
    parts: list[tuple[tuple[float, float, float], tuple[float, float, float]]],
    mat: bpy.types.Material,
) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    for (cx, cy, cz), (sx, sy, sz) in parts:
        ret = bmesh.ops.create_cube(bm, size=1.0)
        for v in ret["verts"]:
            v.co.x = v.co.x * sx + cx
            v.co.y = v.co.y * sy + cy
            v.co.z = v.co.z * sz + cz
    bm.to_mesh(mesh)
    bm.free()
    return finish_mesh(obj, mat)


def create_cyl_prop(
    name: str,
    r_bottom: float,
    r_top: float,
    height: float,
    segments: int,
    mat: bpy.types.Material,
) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segments,
        radius1=r_bottom,
        radius2=r_top,
        depth=height,
    )
    bm.to_mesh(mesh)
    bm.free()
    return finish_mesh(obj, mat)


def create_wedge_prop(
    name: str,
    width: float,
    depth: float,
    height: float,
    mat: bpy.types.Material,
) -> bpy.types.Object:
    """Triangular prism ramp in Blender Z-up: low at -Y (+Z in glTF), high at +Y (-Z in glTF)."""
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    hx, hy, hz = width * 0.5, depth * 0.5, height * 0.5
    v_fl = bm.verts.new((-hx, -hy, -hz))
    v_fr = bm.verts.new((hx, -hy, -hz))
    v_bl = bm.verts.new((-hx, hy, -hz))
    v_br = bm.verts.new((hx, hy, -hz))
    v_tl = bm.verts.new((-hx, hy, hz))
    v_tr = bm.verts.new((hx, hy, hz))
    bm.faces.new((v_fl, v_fr, v_tr, v_tl))  # Sloped top deck
    bm.faces.new((v_br, v_bl, v_tl, v_tr))  # Vertical back wall
    bm.faces.new((v_bl, v_br, v_fr, v_fl))  # Bottom
    bm.faces.new((v_bl, v_fl, v_tl))        # Left triangle
    bm.faces.new((v_fr, v_br, v_tr))        # Right triangle
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    return finish_mesh(obj, mat)


def export_single_glb(obj: bpy.types.Object, out_dir: Path) -> None:
    bpy.ops.object.select_all(action="DESELECT")
    orig_loc = obj.location.copy()
    obj.location = (0.0, 0.0, 0.0)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

    out_path = out_dir / f"{obj.name}.glb"
    bpy.ops.export_scene.gltf(
        filepath=str(out_path),
        export_format="GLB",
        use_selection=True,
        export_materials="NONE",  # Godot assigns our Neo-PS1 ShaderMaterial
        export_yup=True,
        export_apply=True,
    )
    obj.location = orig_loc
    obj.select_set(False)


def main() -> None:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("godot/assets/models"))
    parser.add_argument("--textures", type=Path, default=Path("godot/assets/textures"))
    parser.add_argument("--save-blend", type=Path, default=Path("tools/blender/90s_bedroom_props.blend"))
    args = parser.parse_args(argv)

    clear_scene()
    args.out.mkdir(parents=True, exist_ok=True)

    # Note: Blender uses Z-up ((x, -z_gltf, y_gltf), (sx, sz_gltf, sy_gltf));
    # glTF exporter automatically converts to Godot/Three.js Y-up!
    specs = [
        # Tier 0 — Micro props
        ("penny_coin", "prop_penny.png", "cyl", (0.037, 0.037, 0.012, 12)),
        ("arcade_token", "prop_arcade_token.png", "cyl", (0.040, 0.040, 0.013, 12)),
        ("battery_pack", "prop_battery.png", "cyl", (0.025, 0.025, 0.095, 12)),
        ("sticky_note", "prop_sticky_note.png", "box", [((0.0, 0.0, 0.0), (0.105, 0.105, 0.012))]),
        ("floppy_disk", "prop_floppy.png", "box", [((0.0, 0.0, 0.0), (0.11, 0.115, 0.012))]),
        # Tier 1 — Small props
        (
            "exposure_buck",
            "prop_exposure_buck.png",
            "box",
            [((-0.0375, 0.0, 0.0015), (0.075, 0.08, 0.007)), ((0.0375, 0.0, -0.0015), (0.075, 0.08, 0.007))],
        ),
        ("trial_cd", "prop_trial_cd.png", "cyl", (0.068, 0.068, 0.008, 12)),
        (
            "coffee_mug",
            "prop_coffee_mug.png",
            "box",
            [
                ((0.0, 0.0, 0.0), (0.11, 0.11, 0.125)),
                ((0.072, 0.0, 0.030), (0.038, 0.020, 0.016)),
                ((0.072, 0.0, -0.030), (0.038, 0.020, 0.016)),
                ((0.086, 0.0, 0.0), (0.016, 0.020, 0.076)),
            ],
        ),
        (
            "mouse_ball",
            "prop_mouse_ball.png",
            "box",
            [((0.0, 0.0, -0.0085), (0.09, 0.14, 0.028)), ((0.0, 0.012, 0.014), (0.080, 0.105, 0.017))],
        ),
        (
            "stapler",
            "prop_stapler.png",
            "box",
            [
                ((0.0, 0.0, -0.025), (0.06, 0.18, 0.020)),
                ((0.0, -0.006, 0.015), (0.056, 0.168, 0.040)),
                ((0.0, 0.065, -0.005), (0.054, 0.040, 0.032)),
            ],
        ),
        ("rent_bill", "prop_final_notice_90s.png", "box", [((0.0, 0.0, 0.0), (0.21, 0.26, 0.016))]),
        # Tier 2 — Medium-small props
        ("soda_can", "prop_soda_can_90s.png", "cyl", (0.055, 0.055, 0.165, 12)),
        ("ramen_cup", "prop_ramen_cup.png", "cyl", (0.055, 0.075, 0.16, 12)),
        ("vhs_tape", "prop_vhs_sleeve_90s.png", "box", [((0.0, 0.0, 0.0), (0.14, 0.24, 0.038))]),
        (
            "sneaker",
            "prop_sneaker_90s.png",
            "box",
            [
                ((0.0, 0.0, -0.055), (0.14, 0.30, 0.040)),
                ((0.0, -0.020, -0.005), (0.132, 0.240, 0.060)),
                ((0.0, 0.060, 0.040), (0.126, 0.140, 0.070)),
            ],
        ),
        (
            "keyboard_90s",
            "prop_keyboard.png",
            "box",
            [((0.0, 0.0, -0.0075), (0.44, 0.18, 0.030)), ((0.0, 0.035, 0.015), (0.42, 0.095, 0.015))],
        ),
        (
            "textbook",
            "prop_textbook_cover.png",
            "box",
            [
                ((0.0, 0.0, 0.0), (0.244, 0.324, 0.061)),
                ((0.0, 0.0, 0.0365), (0.26, 0.34, 0.012)),
                ((0.0, 0.0, -0.0365), (0.26, 0.34, 0.012)),
            ],
        ),
        ("cardboard_box", "prop_cardboard_box.png", "box", [((0.0, 0.0, 0.0), (0.50, 0.50, 0.44))]),
        # Tier 3 — Appliances & office gear
        (
            "playdebt_console",
            "prop_console_plastic.png",
            "box",
            [((0.0, 0.0, -0.0085), (0.36, 0.28, 0.068)), ((0.0, 0.0, 0.034), (0.21, 0.21, 0.017))],
        ),
        (
            "pizza_box",
            "prop_pizza_box_90s.png",
            "box",
            [((0.0, 0.0, -0.0095), (0.444, 0.444, 0.056)), ((0.0, 0.0, 0.028), (0.46, 0.46, 0.019))],
        ),
        (
            "crt_monitor",
            "prop_crt_monitor.png",
            "box",
            [
                ((0.0, -0.125, 0.050), (0.48, 0.21, 0.36)),
                ((0.0, 0.105, 0.050), (0.36, 0.25, 0.28)),
                ((0.0, -0.02, -0.160), (0.18, 0.18, 0.065)),
                ((0.0, -0.02, -0.210), (0.34, 0.30, 0.040)),
            ],
        ),
        ("microwave", "prop_microwave.png", "box", [((0.0, 0.0, 0.0), (0.58, 0.42, 0.36))]),
        (
            "boombox",
            "prop_console_plastic.png",
            "box",
            [
                ((0.0, 0.010, -0.035), (0.62, 0.20, 0.23)),
                ((-0.185, -0.100, -0.035), (0.16, 0.020, 0.16)),
                ((0.185, -0.100, -0.035), (0.16, 0.020, 0.16)),
                ((-0.21, 0.010, 0.105), (0.042, 0.042, 0.055)),
                ((0.21, 0.010, 0.105), (0.042, 0.042, 0.055)),
                ((0.0, 0.010, 0.134), (0.47, 0.042, 0.032)),
            ],
        ),
        (
            "office_chair",
            "prop_office_chair.png",
            "box",
            [
                ((0.0, -0.04, -0.05), (0.54, 0.52, 0.10)),
                ((0.0, 0.21, 0.23), (0.48, 0.10, 0.48)),
                ((-0.28, -0.02, 0.08), (0.06, 0.34, 0.22)),
                ((0.28, -0.02, 0.08), (0.06, 0.34, 0.22)),
                ((0.0, 0.0, -0.27), (0.09, 0.09, 0.34)),
                ((0.0, 0.0, -0.44), (0.64, 0.085, 0.06)),
                ((0.0, 0.0, -0.44), (0.085, 0.64, 0.06)),
            ],
        ),
        (
            "water_cooler",
            "prop_water_cooler.png",
            "box",
            [((0.0, 0.0, -0.21), (0.46, 0.46, 0.76)), ((0.0, 0.0, 0.38), (0.37, 0.37, 0.42))],
        ),
        # Tier 4 — Large furniture & machines
        (
            "crt_tv",
            "prop_crt_screen_90s.png",
            "box",
            [
                ((0.0, -0.22, -0.06), (0.82, 0.34, 0.60)),
                ((0.0, 0.17, -0.06), (0.60, 0.44, 0.46)),
                ((0.0, -0.16, 0.26), (0.16, 0.10, 0.04)),
                ((-0.14, -0.16, 0.315), (0.028, 0.028, 0.09)),
                ((0.14, -0.16, 0.315), (0.028, 0.028, 0.09)),
            ],
        ),
        (
            "nightstand",
            "prop_wood_veneer.png",
            "box",
            [
                ((0.0, 0.015, 0.02), (0.76, 0.57, 0.60)),
                ((0.0, 0.0, 0.355), (0.84, 0.66, 0.07)),
                ((0.0, -0.285, 0.16), (0.66, 0.03, 0.22)),
                ((0.0, -0.285, -0.10), (0.66, 0.03, 0.22)),
                ((-0.31, 0.23, -0.335), (0.08, 0.08, 0.11)),
                ((0.31, 0.23, -0.335), (0.08, 0.08, 0.11)),
                ((-0.31, -0.20, -0.335), (0.08, 0.08, 0.11)),
                ((0.31, -0.20, -0.335), (0.08, 0.08, 0.11)),
            ],
        ),
        (
            "arcade_cabinet",
            "prop_arcade_cabinet.png",
            "box",
            [
                ((0.0, 0.06, 0.0), (0.84, 0.72, 1.82)),
                ((0.0, -0.31, -0.06), (0.88, 0.22, 0.14)),
                ((0.0, -0.32, 0.79), (0.88, 0.18, 0.24)),
            ],
        ),
        ("vending_machine", "prop_vending_machine.png", "box", [((0.0, 0.0, 0.0), (1.12, 0.88, 2.02))]),
        (
            "futon_bed",
            "prop_futon_plaid_90s.png",
            "box",
            [
                ((0.0, -0.15, -0.11), (1.85, 0.82, 0.28)),
                ((0.0, 0.39, 0.21), (1.85, 0.28, 0.54)),
                ((-0.995, 0.0, -0.04), (0.16, 1.12, 0.56)),
                ((0.995, 0.0, -0.04), (0.16, 1.12, 0.56)),
                ((0.0, 0.0, -0.38), (1.94, 1.06, 0.20)),
            ],
        ),
        # Tier 5 — Macro showstoppers
        (
            "executive_desk",
            "prop_executive_desk.png",
            "box",
            [
                ((0.0, 0.0, 0.38), (2.25, 1.15, 0.12)),
                ((-0.78, 0.0, -0.06), (0.56, 1.00, 0.76)),
                ((0.78, 0.0, -0.06), (0.56, 1.00, 0.76)),
                ((0.0, 0.42, -0.04), (1.40, 0.10, 0.70)),
            ],
        ),
        (
            "retro_sedan",
            "prop_retro_sedan.png",
            "box",
            [
                ((0.0, 0.0, -0.08), (1.76, 3.65, 0.64)),
                ((0.0, 0.18, 0.445), (1.52, 1.78, 0.41)),
                ((-0.80, -1.12, -0.40), (0.22, 0.56, 0.50)),
                ((0.80, -1.12, -0.40), (0.22, 0.56, 0.50)),
                ((-0.80, 1.12, -0.40), (0.22, 0.56, 0.50)),
                ((0.80, 1.12, -0.40), (0.22, 0.56, 0.50)),
            ],
        ),
        # 7 new architectural furniture, ramp & patrol hazard meshes
        (
            "study_desk",
            "prop_furniture_wood.png",
            "box",
            [
                ((0.0, 0.0, 0.35), (1.60, 0.84, 0.06)),
                ((-0.74, 0.0, -0.03), (0.07, 0.78, 0.70)),
                ((0.74, 0.0, -0.03), (0.07, 0.78, 0.70)),
                ((0.0, 0.0, 0.30), (1.41, 0.72, 0.04)),
                ((-0.34, -0.369, 0.30), (0.60, 0.018, 0.036)),
                ((0.34, -0.369, 0.30), (0.60, 0.018, 0.036)),
            ],
        ),
        (
            "coffee_table",
            "prop_furniture_wood.png",
            "box",
            [
                ((0.0, 0.0, 0.18), (1.40, 0.82, 0.06)),
                ((0.0, 0.0, 0.14), (1.22, 0.64, 0.02)),
                ((-0.61, -0.32, -0.03), (0.08, 0.08, 0.36)),
                ((0.61, -0.32, -0.03), (0.08, 0.08, 0.36)),
                ((-0.61, 0.32, -0.03), (0.08, 0.08, 0.36)),
                ((0.61, 0.32, -0.03), (0.08, 0.08, 0.36)),
            ],
        ),
        (
            "kitchen_counter",
            "prop_counter_top.png",
            "box",
            [
                ((0.0, 0.02, -0.04), (2.32, 0.78, 0.78)),
                ((0.0, 0.0, 0.386), (2.40, 0.86, 0.072)),
                ((0.48, -0.02, 0.426), (0.64, 0.48, 0.008)),
            ],
        ),
        (
            "vhs_shelf",
            "prop_vhs_rack.png",
            "box",
            [
                ((0.0, 0.0, 0.66), (2.60, 0.52, 0.20)),
                ((0.0, 0.0, -0.70), (2.60, 0.52, 0.12)),
                ((-1.26, 0.0, -0.04), (0.08, 0.52, 1.20)),
                ((1.26, 0.0, -0.04), (0.08, 0.52, 1.20)),
                ((0.0, 0.0, -0.04), (2.44, 0.08, 1.20)),
                ((0.0, 0.0, -0.26), (2.44, 0.50, 0.04)),
                ((0.0, 0.0, 0.14), (2.44, 0.50, 0.04)),
                ((0.0, -0.13, -0.49), (2.36, 0.18, 0.30)),
                ((0.0, 0.13, -0.49), (2.36, 0.18, 0.30)),
                ((0.0, -0.13, -0.09), (2.36, 0.18, 0.30)),
                ((0.0, 0.13, -0.09), (2.36, 0.18, 0.30)),
                ((0.0, -0.13, 0.31), (2.36, 0.18, 0.30)),
                ((0.0, 0.13, 0.31), (2.36, 0.18, 0.30)),
            ],
        ),
        (
            "dining_table",
            "prop_counter_top.png",
            "box",
            [
                ((0.0, 0.0, 0.33), (1.26, 1.26, 0.06)),
                ((0.0, 0.0, 0.29), (0.48, 0.48, 0.02)),
                ((0.0, 0.0, -0.0275), (0.13, 0.13, 0.615)),
                ((0.0, 0.0, -0.3475), (0.72, 0.11, 0.025)),
                ((0.0, 0.0, -0.3475), (0.11, 0.72, 0.025)),
            ],
        ),
        ("ramp_wedge", "prop_ramp_cardboard.png", "wedge", (1.10, 1.40, 0.42)),
        (
            "patrol_hazard",
            "prop_patrol_bot.png",
            "box",
            [
                ((0.0, 0.03, -0.02), (0.52, 0.58, 0.22)),
                ((0.0, -0.31, -0.06), (0.58, 0.10, 0.12)),
                ((0.0, 0.34, -0.06), (0.54, 0.04, 0.10)),
                ((-0.28, -0.16, -0.10), (0.08, 0.20, 0.20)),
                ((0.28, -0.16, -0.10), (0.08, 0.20, 0.20)),
                ((-0.28, 0.18, -0.10), (0.08, 0.20, 0.20)),
                ((0.28, 0.18, -0.10), (0.08, 0.20, 0.20)),
                ((0.0, 0.02, 0.145), (0.19, 0.19, 0.11)),
            ],
        ),
        # 8 new lived-in 90s furniture, decor & clutter meshes
        (
            "bookshelf",
            "prop_bookshelf.png",
            "box",
            [
                ((0.0, 0.0, 0.825), (1.30, 0.42, 0.07)),
                ((0.0, 0.0, -0.81), (1.12, 0.36, 0.10)),
                ((-0.595, 0.0, -0.035), (0.07, 0.38, 1.65)),
                ((0.595, 0.0, -0.035), (0.07, 0.38, 1.65)),
                ((0.0, 0.17, 0.015), (1.12, 0.04, 1.55)),
                ((0.0, -0.01, -0.38), (1.12, 0.34, 0.04)),
                ((0.0, -0.01, 0.02), (1.12, 0.34, 0.04)),
                ((0.0, -0.01, 0.42), (1.12, 0.34, 0.04)),
                ((-0.28, -0.01, -0.615), (0.52, 0.28, 0.29)),
                ((0.275, 0.0, -0.635), (0.51, 0.25, 0.25)),
                ((-0.36, -0.01, -0.225), (0.36, 0.26, 0.27)),
                ((0.02, -0.02, -0.205), (0.36, 0.29, 0.31)),
                ((0.38, 0.0, -0.250), (0.30, 0.24, 0.22)),
                ((-0.37, 0.0, 0.155), (0.32, 0.25, 0.23)),
                ((-0.01, -0.02, 0.190), (0.34, 0.28, 0.30)),
                ((0.36, -0.01, 0.170), (0.36, 0.26, 0.26)),
                ((-0.29, -0.01, 0.580), (0.50, 0.27, 0.28)),
                ((0.28, 0.0, 0.560), (0.48, 0.24, 0.24)),
            ],
        ),
        (
            "file_cabinet",
            "prop_file_cabinet.png",
            "box",
            [
                ((0.0, 0.025, 0.0), (0.54, 0.57, 1.24)),
                ((0.0, -0.275, 0.39), (0.48, 0.03, 0.355)),
                ((0.0, -0.275, 0.0), (0.48, 0.03, 0.355)),
                ((0.0, -0.275, -0.39), (0.48, 0.03, 0.355)),
                ((0.0, -0.30, 0.47), (0.20, 0.02, 0.035)),
                ((0.0, -0.30, 0.08), (0.20, 0.02, 0.035)),
                ((0.0, -0.30, -0.31), (0.20, 0.02, 0.035)),
                ((0.0, -0.296, 0.37), (0.14, 0.012, 0.06)),
                ((0.0, -0.296, -0.02), (0.14, 0.012, 0.06)),
                ((0.0, -0.296, -0.41), (0.14, 0.012, 0.06)),
            ],
        ),
        (
            "potted_plant",
            "prop_plant_ficus.png",
            "box",
            [
                ((0.0, 0.0, -0.405), (0.37, 0.37, 0.34)),
                ((0.0, 0.0, -0.2575), (0.41, 0.41, 0.045)),
                ((0.0, 0.0, 0.0525), (0.06, 0.06, 0.575)),
                ((0.0, 0.0, 0.13), (0.52, 0.52, 0.14)),
                ((0.0, 0.0, 0.31), (0.46, 0.46, 0.16)),
                ((0.0, 0.0, 0.485), (0.32, 0.32, 0.18)),
            ],
        ),
        (
            "floor_lamp",
            "prop_floor_lamp.png",
            "box",
            [
                ((0.0, 0.0, -0.79), (0.39, 0.39, 0.04)),
                ((0.0, 0.0, -0.75), (0.18, 0.18, 0.04)),
                ((0.0, 0.0, -0.145), (0.044, 0.044, 1.17)),
                ((0.0, 0.0, 0.315), (0.08, 0.08, 0.05)),
                ((0.0, 0.0, 0.575), (0.42, 0.42, 0.47)),
            ],
        ),
        (
            "trash_bin",
            "prop_trash_bin.png",
            "box",
            [
                ((0.0, 0.0, -0.035), (0.33, 0.33, 0.37)),
                ((0.0, 0.0, 0.1475), (0.34, 0.34, 0.035)),
                ((-0.02, -0.015, 0.165), (0.124, 0.116, 0.110)),
                ((0.055, -0.045, 0.155), (0.100, 0.096, 0.096)),
                ((-0.055, 0.045, 0.158), (0.104, 0.092, 0.100)),
                ((0.045, 0.055, 0.148), (0.092, 0.088, 0.084)),
            ],
        ),
        (
            "couch_sofa",
            "prop_sofa_teal.png",
            "box",
            [
                ((-0.95, 0.39, -0.42), (0.09, 0.09, 0.08)),
                ((0.95, 0.39, -0.42), (0.09, 0.09, 0.08)),
                ((-0.95, -0.37, -0.42), (0.09, 0.09, 0.08)),
                ((0.95, -0.37, -0.42), (0.09, 0.09, 0.08)),
                ((0.0, 0.01, -0.27), (2.06, 0.92, 0.22)),
                ((0.0, 0.41, 0.10), (2.06, 0.16, 0.52)),
                ((-0.55, -0.09, -0.07), (0.54, 0.80, 0.18)),
                ((0.0, -0.09, -0.07), (0.54, 0.80, 0.18)),
                ((0.55, -0.09, -0.07), (0.54, 0.80, 0.18)),
                ((-0.55, 0.23, 0.24), (0.54, 0.24, 0.44)),
                ((0.0, 0.23, 0.24), (0.54, 0.24, 0.44)),
                ((0.55, 0.23, 0.24), (0.54, 0.24, 0.44)),
                ((-0.94, 0.01, -0.02), (0.22, 0.92, 0.28)),
                ((0.94, 0.01, -0.02), (0.22, 0.92, 0.28)),
                ((-0.94, 0.01, 0.12), (0.22, 0.94, 0.22)),
                ((0.94, 0.01, 0.12), (0.22, 0.94, 0.22)),
            ],
        ),
        (
            "tv_stand",
            "prop_furniture_wood.png",
            "box",
            [
                ((0.0, 0.0, 0.255), (1.30, 0.60, 0.05)),
                ((0.0, 0.01, -0.25), (1.24, 0.56, 0.06)),
                ((-0.45, 0.01, 0.005), (0.34, 0.54, 0.45)),
                ((0.45, 0.01, 0.005), (0.34, 0.54, 0.45)),
                ((-0.45, -0.275, 0.005), (0.31, 0.03, 0.41)),
                ((0.45, -0.275, 0.005), (0.31, 0.03, 0.41)),
                ((0.0, 0.01, 0.005), (0.56, 0.52, 0.035)),
                ((0.0, 0.26, 0.005), (0.56, 0.04, 0.45)),
            ],
        ),
        (
            "magazine_pile",
            "prop_magazine.png",
            "box",
            [
                ((0.0, 0.0, -0.0265), (0.26, 0.32, 0.027)),
                ((0.004, 0.004, 0.0), (0.22, 0.29, 0.026)),
                ((0.0, 0.0, 0.0265), (0.26, 0.32, 0.027)),
            ],
        ),
        # 6 researched sculpted props & landmarks
        (
            "desk_phone",
            "prop_desk_phone.png",
            "box",
            [
                ((0.0125, 0.0, -0.024), (0.215, 0.220, 0.092)),
                ((-0.058, 0.0, 0.044), (0.056, 0.208, 0.052)),
                ((-0.105, 0.0, -0.015), (0.030, 0.140, 0.035)),
            ],
        ),
        (
            "cash_register",
            "prop_cash_register.png",
            "box",
            [
                ((0.0, 0.005, -0.115), (0.46, 0.41, 0.11)),
                ((0.0, -0.2025, -0.115), (0.42, 0.015, 0.085)),
                ((0.0, 0.01, 0.015), (0.43, 0.37, 0.155)),
                ((0.10, 0.135, 0.140), (0.16, 0.06, 0.06)),
                ((-0.135, 0.10, 0.085), (0.14, 0.13, 0.06)),
            ],
        ),
        (
            "shopping_cart",
            "prop_shopping_cart.png",
            "box",
            [
                ((0.0, -0.01, -0.34), (0.52, 0.72, 0.04)),
                ((-0.21, -0.35, -0.425), (0.04, 0.11, 0.11)),
                ((0.21, -0.35, -0.425), (0.04, 0.11, 0.11)),
                ((-0.26, 0.34, -0.425), (0.04, 0.11, 0.11)),
                ((0.26, 0.34, -0.425), (0.04, 0.11, 0.11)),
                ((0.0, -0.075, -0.02), (0.50, 0.83, 0.025)),
                ((-0.26, -0.075, 0.18), (0.025, 0.83, 0.38)),
                ((0.26, -0.075, 0.18), (0.025, 0.83, 0.38)),
                ((0.0, -0.478, 0.155), (0.45, 0.024, 0.35)),
                ((0.0, 0.33, 0.19), (0.57, 0.024, 0.40)),
                ((0.0, 0.475, 0.465), (0.62, 0.03, 0.03)),
            ],
        ),
        (
            "copy_machine",
            "prop_copy_machine.png",
            "box",
            [
                ((-0.31, -0.29, -0.56), (0.05, 0.06, 0.06)),
                ((0.31, -0.29, -0.56), (0.05, 0.06, 0.06)),
                ((-0.31, 0.29, -0.56), (0.05, 0.06, 0.06)),
                ((0.31, 0.29, -0.56), (0.05, 0.06, 0.06)),
                ((0.0, 0.01, -0.26), (0.74, 0.70, 0.54)),
                ((0.0, 0.01, 0.23), (0.76, 0.72, 0.44)),
                ((0.0, -0.365, 0.405), (0.52, 0.05, 0.13)),
                ((0.45, 0.0, 0.18), (0.18, 0.46, 0.05)),
                ((0.45, 0.0, 0.04), (0.18, 0.46, 0.05)),
                ((-0.45, 0.0, 0.26), (0.18, 0.44, 0.04)),
                ((0.0, 0.02, 0.52), (0.72, 0.68, 0.14)),
            ],
        ),
        (
            "mall_bench",
            "prop_mall_bench.png",
            "box",
            [
                ((-0.84, 0.0, -0.19), (0.05, 0.58, 0.40)),
                ((0.0, 0.0, -0.19), (0.05, 0.58, 0.40)),
                ((0.84, 0.0, -0.19), (0.05, 0.58, 0.40)),
                ((-0.875, -0.02, 0.11), (0.05, 0.52, 0.05)),
                ((0.875, -0.02, 0.11), (0.05, 0.52, 0.05)),
                ((0.0, -0.28, 0.0), (1.78, 0.10, 0.035)),
                ((0.0, -0.13, 0.0), (1.78, 0.10, 0.035)),
                ((0.0, 0.02, 0.0), (1.78, 0.10, 0.035)),
                ((0.0, 0.16, 0.0), (1.78, 0.10, 0.035)),
                ((0.0, 0.21, 0.12), (1.78, 0.035, 0.095)),
                ((0.0, 0.26, 0.24), (1.78, 0.035, 0.095)),
                ((0.0, 0.31, 0.35), (1.78, 0.035, 0.08)),
            ],
        ),
        (
            "mall_fountain",
            "prop_mall_fountain.png",
            "box",
            [
                ((0.0, 0.0, -0.435), (2.50, 2.50, 0.48)),
                ((0.0, 0.0, -0.195), (0.68, 0.68, 0.96)),
                ((0.0, 0.0, 0.29), (1.16, 1.16, 0.26)),
                ((0.0, 0.0, 0.52), (0.36, 0.36, 0.31)),
            ],
        ),
        # 6 natural climb / bridge objects + 2 central vertical zone landmarks
        ("skateboard_ramp", "prop_skateboard_90s.png", "wedge", (0.72, 1.40, 0.42)),
        (
            "book_steps",
            "prop_book_steps.png",
            "box",
            [
                ((-0.01, -0.365, -0.175), (0.94, 0.53, 0.07)),
                ((0.015, -0.355, -0.105), (0.84, 0.45, 0.07)),
                ((0.015, 0.020, -0.140), (0.93, 0.44, 0.14)),
                ((-0.01, 0.015, 0.000), (0.86, 0.42, 0.14)),
                ((0.0, 0.405, -0.140), (0.94, 0.45, 0.14)),
                ((0.008, 0.395, 0.000), (0.85, 0.40, 0.14)),
                ((0.0, 0.410, 0.140), (0.92, 0.44, 0.14)),
            ],
        ),
        ("binder_ramp", "prop_binder_office.png", "wedge", (0.92, 1.16, 0.34)),
        (
            "ruler_bridge",
            "prop_ruler_wood.png",
            "box",
            [
                ((0.0, 0.030, 0.0), (1.25, 0.62, 0.06)),
                ((0.0, -0.308, -0.012), (1.30, 0.065, 0.036)),
                ((-0.634, 0.030, 0.0), (0.032, 0.618, 0.06)),
                ((0.634, 0.030, 0.0), (0.032, 0.618, 0.06)),
            ],
        ),
        ("ironing_board", "prop_ironing_board.png", "wedge", (0.84, 1.95, 0.86)),
        ("pallet_ramp", "prop_pallet_wood.png", "wedge", (1.15, 1.45, 0.46)),
        (
            "kitchen_island",
            "prop_counter_top.png",
            "box",
            [
                ((0.0, 0.0, 0.385), (1.70, 1.35, 0.09)),
                ((0.0, 0.0, 0.250), (1.46, 1.12, 0.18)),
                ((-0.68, -0.51, 0.01), (0.096, 0.096, 0.66)),
                ((0.68, -0.51, 0.01), (0.096, 0.096, 0.66)),
                ((-0.68, 0.51, 0.01), (0.096, 0.096, 0.66)),
                ((0.68, 0.51, 0.01), (0.096, 0.096, 0.66)),
                ((0.0, 0.0, -0.190), (1.38, 1.04, 0.06)),
                ((-0.68, -0.51, -0.380), (0.044, 0.10, 0.10)),
                ((0.68, -0.51, -0.380), (0.044, 0.10, 0.10)),
                ((-0.68, 0.51, -0.380), (0.044, 0.10, 0.10)),
                ((0.68, 0.51, -0.380), (0.044, 0.10, 0.10)),
            ],
        ),
        (
            "display_pyramid",
            "prop_display_pyramid.png",
            "box",
            [
                ((0.0, 0.0, -0.380), (2.10, 2.10, 0.38)),
                ((0.0, 0.0, 0.000), (1.44, 1.44, 0.38)),
                ((0.0, 0.0, 0.380), (0.82, 0.82, 0.38)),
            ],
        ),
        # 10 sculpted 90s nostalgia props (Sprint 5)
        (
            "paperclip_pile",
            "prop_paperclip.png",
            "box",
            [
                ((-0.011, 0.0, -0.006), (0.063, 0.095, 0.010)),
                ((0.011, 0.0, 0.001), (0.063, 0.072, 0.010)),
                ((0.0, 0.0, 0.006), (0.070, 0.068, 0.010)),
            ],
        ),
        (
            "tamagotchi",
            "prop_tamagotchi.png",
            "box",
            [
                ((0.0, -0.007, -0.002), (0.082, 0.082, 0.028)),
                ((0.0, -0.0015, 0.0135), (0.048, 0.039, 0.005)),
                ((0.0, 0.041, 0.0), (0.016, 0.014, 0.006)),
            ],
        ),
        (
            "cassette_tape",
            "prop_cassette.png",
            "box",
            [
                ((0.0, 0.0, -0.00275), (0.125, 0.080, 0.0165)),
                ((0.0, -0.0315, 0.008), (0.088, 0.017, 0.006)),
            ],
        ),
        (
            "game_cartridge",
            "prop_game_cart.png",
            "box",
            [
                ((0.0, 0.0045, -0.00125), (0.135, 0.141, 0.0255)),
                ((0.0, 0.064, 0.0115), (0.096, 0.019, 0.005)),
                ((0.0, -0.0705, -0.0006), (0.118, 0.009, 0.016)),
            ],
        ),
        (
            "donut_box",
            "prop_donut_box.png",
            "box",
            [
                ((0.0, 0.004, -0.01975), (0.300, 0.272, 0.0555)),
                ((-0.068, -0.036, -0.0175), (0.132, 0.132, 0.044)),
                ((0.068, -0.036, -0.0175), (0.132, 0.132, 0.044)),
                ((0.0, 0.0, 0.02675), (0.300, 0.280, 0.0415)),
            ],
        ),
        (
            "desk_lamp",
            "prop_desk_lamp.png",
            "box",
            [
                ((0.0, 0.028, -0.158), (0.164, 0.164, 0.044)),
                ((0.0, 0.042, 0.018), (0.018, 0.060, 0.324)),
                ((0.0, -0.044, 0.127), (0.220, 0.132, 0.086)),
            ],
        ),
        ("lava_lamp", "prop_lava_lamp.png", "cyl", (0.080, 0.012, 0.440, 12)),
        (
            "pc_tower",
            "prop_pc_tower.png",
            "box",
            [
                ((0.0, 0.013, 0.006), (0.240, 0.454, 0.448)),
                ((0.0, -0.223, 0.006), (0.234, 0.018, 0.442)),
                ((0.0, -0.235, -0.010), (0.184, 0.010, 0.340)),
                ((0.0, 0.005, -0.224), (0.212, 0.412, 0.012)),
            ],
        ),
        (
            "printer_inkjet",
            "prop_printer.png",
            "box",
            [
                ((0.0, 0.010, -0.084), (0.460, 0.250, 0.072)),
                ((0.0, 0.015, -0.001), (0.456, 0.240, 0.098)),
                ((0.0, 0.150, 0.0525), (0.290, 0.060, 0.135)),
                ((-0.015, -0.142, -0.104), (0.310, 0.076, 0.014)),
            ],
        ),
        (
            "shopping_basket",
            "prop_shopping_basket.png",
            "box",
            [
                ((0.0, 0.0, -0.116), (0.348, 0.228, 0.018)),
                ((0.0, 0.0, -0.011), (0.424, 0.304, 0.202)),
                ((0.0, 0.0, 0.101), (0.440, 0.320, 0.026)),
                ((0.0, 0.0, 0.120), (0.310, 0.304, 0.010)),
            ],
        ),
        # 4 big over-and-under architectural furniture landmarks (75 total)
        (
            "loft_bed",
            "prop_loft_bed.png",
            "box",
            [
                ((-1.04, -0.59, 0.0), (0.10, 0.10, 1.38)),
                ((1.04, -0.59, 0.0), (0.10, 0.10, 1.38)),
                ((-1.04, 0.59, 0.0), (0.10, 0.10, 1.38)),
                ((1.04, 0.59, 0.0), (0.10, 0.10, 1.38)),
                ((0.0, 0.0, 0.315), (2.20, 1.30, 0.09)),
                ((0.0, 0.0, 0.525), (1.98, 1.12, 0.33)),
                ((1.07, 0.0, -0.005), (0.06, 0.68, 1.37)),
            ],
        ),
        (
            "conference_table",
            "prop_conference_table.png",
            "box",
            [
                ((0.0, 0.0, 0.340), (2.80, 1.36, 0.08)),
                ((0.0, 0.0, 0.280), (2.16, 0.88, 0.04)),
                ((-0.85, 0.0, -0.045), (0.18, 0.48, 0.61)),
                ((0.85, 0.0, -0.045), (0.18, 0.48, 0.61)),
                ((-0.85, 0.0, -0.365), (0.26, 0.70, 0.03)),
                ((0.85, 0.0, -0.365), (0.26, 0.70, 0.03)),
            ],
        ),
        (
            "mall_arch_kiosk",
            "prop_mall_kiosk.png",
            "box",
            [
                ((-1.04, -0.69, -0.19), (0.30, 0.30, 1.10)),
                ((1.04, -0.69, -0.19), (0.30, 0.30, 1.10)),
                ((-1.04, 0.69, -0.19), (0.30, 0.30, 1.10)),
                ((1.04, 0.69, -0.19), (0.30, 0.30, 1.10)),
                ((0.0, -0.69, 0.27), (1.82, 0.22, 0.18)),
                ((0.0, 0.69, 0.27), (1.82, 0.22, 0.18)),
                ((-1.04, 0.0, 0.27), (0.22, 1.12, 0.18)),
                ((1.04, 0.0, 0.27), (0.22, 1.12, 0.18)),
                ((0.0, 0.0, 0.52), (2.40, 1.70, 0.32)),
                ((0.0, 0.0, 0.71), (2.50, 1.80, 0.06)),
            ],
        ),
        (
            "drafting_table",
            "prop_furniture_wood.png",
            "box",
            [
                ((0.0, 0.0, 0.400), (1.85, 1.05, 0.08)),
                ((0.0, 0.0, 0.330), (1.60, 0.70, 0.06)),
                ((-0.78, -0.34, -0.04), (0.065, 0.16, 0.80)),
                ((-0.78, 0.34, -0.04), (0.065, 0.16, 0.80)),
                ((0.78, -0.34, -0.04), (0.065, 0.16, 0.80)),
                ((0.78, 0.34, -0.04), (0.065, 0.16, 0.80)),
                ((-0.78, 0.0, 0.210), (0.056, 0.56, 0.055)),
                ((0.78, 0.0, 0.210), (0.056, 0.56, 0.055)),
                ((-0.78, 0.0, -0.420), (0.072, 0.92, 0.04)),
                ((0.78, 0.0, -0.420), (0.072, 0.92, 0.04)),
            ],
        ),
    ]

    for idx, (name, tex_name, kind, data) in enumerate(specs):
        mat = make_ps1_material(f"mat_{name}", args.textures / tex_name)
        if kind == "box":
            obj = create_box_prop(name, data, mat)
        elif kind == "wedge":
            obj = create_wedge_prop(name, *data, mat)
        else:
            obj = create_cyl_prop(name, *data, mat)
        # Arrange nicely in a grid for the editable .blend showcase
        col, row = idx % 6, idx // 6
        obj.location = (col * 3.2, row * 3.2, 0.0)
        export_single_glb(obj, args.out)
        print(f"[BLENDER] Exported {name}.glb")

    if args.save_blend:
        args.save_blend.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(args.save_blend.resolve()))
        print(f"[BLENDER] Saved editable scene: {args.save_blend}")


if __name__ == "__main__":
    main()
