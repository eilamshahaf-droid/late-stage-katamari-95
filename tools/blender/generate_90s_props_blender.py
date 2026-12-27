"""
Blender Python (bpy) Neo-PS1 Prop & Asset Generator for Late-Stage Katamari.

Run inside Blender's Scripting tab OR headless from your terminal:
  blender --background --python tools/blender/generate_90s_props_blender.py -- --out godot/assets/models

What this script does:
  1. Builds editable, flat-shaded low-poly meshes (12-120 tris each) centered at (0,0,0)
     so they stick cleanly onto the Katamari ball.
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


def create_box_prop(name: str, parts: list[tuple[tuple[float, float, float], tuple[float, float, float]]], mat: bpy.types.Material) -> bpy.types.Object:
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


def create_cyl_prop(name: str, r_bottom: float, r_top: float, height: float, segments: int, mat: bpy.types.Material) -> bpy.types.Object:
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

    # Note: Blender uses Z-up; glTF exporter automatically converts to Godot Y-up!
    specs = [
        ("exposure_buck", "prop_exposure_buck.png", "box", [((-0.055, 0.0, 0.006), (0.11, 0.12, 0.014)), ((0.055, 0.0, -0.004), (0.11, 0.12, 0.014))]),
        ("trial_cd", "prop_trial_cd.png", "cyl", (0.11, 0.11, 0.014, 12)),
        ("rent_bill", "prop_final_notice_90s.png", "box", [((0.0, 0.0, 0.0), (0.28, 0.32, 0.035))]),
        ("soda_can", "prop_soda_can_90s.png", "cyl", (0.085, 0.085, 0.24, 10)),
        ("vhs_tape", "prop_vhs_sleeve_90s.png", "box", [((0.0, 0.0, 0.0), (0.26, 0.38, 0.065))]),
        ("ramen_cup", "prop_ramen_cup.png", "cyl", (0.075, 0.105, 0.22, 10)),
        ("sneaker", "prop_sneaker_90s.png", "box", [((0.0, 0.0, -0.085), (0.20, 0.42, 0.06)), ((0.0, -0.03, -0.02), (0.19, 0.34, 0.09)), ((0.0, 0.08, 0.055), (0.18, 0.19, 0.11))]),
        ("pizza_box", "prop_pizza_box_90s.png", "box", [((0.0, 0.0, -0.015), (0.56, 0.56, 0.07)), ((0.0, 0.0, 0.03), (0.58, 0.58, 0.024))]),
        ("textbook", "prop_textbook_cover.png", "box", [((0.0, 0.0, 0.0), (0.36, 0.46, 0.12)), ((0.0, 0.0, 0.068), (0.38, 0.48, 0.018)), ((0.0, 0.0, -0.068), (0.38, 0.48, 0.018))]),
        ("playdebt_console", "prop_console_plastic.png", "box", [((0.0, 0.0, -0.01), (0.50, 0.38, 0.10)), ((0.0, 0.0, 0.055), (0.26, 0.26, 0.026))]),
        ("boombox", "prop_console_plastic.png", "box", [((0.0, 0.0, -0.03), (0.72, 0.24, 0.32)), ((-0.25, 0.0, 0.17), (0.05, 0.05, 0.09)), ((0.25, 0.0, 0.17), (0.05, 0.05, 0.09)), ((0.0, 0.0, 0.21), (0.56, 0.05, 0.045))]),
        ("crt_tv", "prop_crt_screen_90s.png", "box", [((0.0, -0.16, 0.0), (0.88, 0.34, 0.76)), ((0.0, 0.20, 0.0), (0.64, 0.40, 0.54)), ((0.0, -0.12, 0.41), (0.18, 0.12, 0.06))]),
        ("nightstand", "prop_wood_veneer.png", "box", [((0.0, 0.0, 0.05), (0.88, 0.70, 0.68)), ((0.0, 0.0, 0.42), (0.96, 0.78, 0.07))]),
        ("futon_bed", "prop_futon_plaid_90s.png", "box", [((0.0, -0.14, -0.10), (1.80, 0.82, 0.26)), ((0.0, 0.34, 0.24), (1.80, 0.26, 0.54)), ((-0.95, 0.0, 0.02), (0.14, 1.06, 0.52)), ((0.95, 0.0, 0.02), (0.14, 1.06, 0.52))]),
    ]

    for idx, (name, tex_name, kind, data) in enumerate(specs):
        mat = make_ps1_material(f"mat_{name}", args.textures / tex_name)
        if kind == "box":
            obj = create_box_prop(name, data, mat)
        else:
            obj = create_cyl_prop(name, *data, mat)
        # Arrange nicely in a grid for the editable .blend showcase
        col, row = idx % 5, idx // 5
        obj.location = (col * 2.2, row * 2.2, 0.0)
        export_single_glb(obj, args.out)
        print(f"[BLENDER] Exported {name}.glb")

    if args.save_blend:
        args.save_blend.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(args.save_blend.resolve()))
        print(f"[BLENDER] Saved editable scene: {args.save_blend}")


if __name__ == "__main__":
    main()
