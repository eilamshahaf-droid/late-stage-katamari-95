# Late-Stage Katamari '95 (Godot 4 Android + Blender + AI Neo-PS1 Starter Kit)

**Play in your browser (phone or desktop):** https://eilamshahaf-droid.github.io/late-stage-katamari-95/

A portrait 9:16 mobile Katamari-style game set in a chaotic 1990s bedroom filled with late-stage capitalism satire, built with **Godot 4 (`gl_compatibility` / GLES3)**, **Blender Python low-poly `.glb` meshes**, and an **AI-image-to-Neo-PS1 texture pipeline**.

---

## Project Layout

```text
late_stage_katamari/
├── godot/                        # Open this folder in Godot 4.3+
│   ├── project.godot             # Portrait 720x1280, GL Compatibility, touch emulation
│   ├── export_presets.cfg        # Pre-configured Android APK preset
│   ├── scenes/main.tscn          # Main playable bedroom scene
│   ├── scripts/
│   │   ├── main.gd               # Round loop, timer, quota & signals
│   │   ├── katamari_ball.gd      # Smooth arcade sphere roll, cubic growth, high-speed pop-off
│   │   ├── pickup_prop.gd        # GLB prop sticking & ballistic knock-off
│   │   ├── prop_catalog.gd       # All 14 90s props, growth volumes, & satirical quips
│   │   ├── room_builder.gd       # 18x18m 90s bedroom, posters, lighting, & 112-prop spawner
│   │   ├── camera_rig.gd         # Portrait auto-follow zoom camera + trauma shake
│   │   ├── virtual_joystick.gd   # Floating one-thumb touch joystick
│   │   ├── game_hud.gd           # Retro 90s HUD, quip ticker, & Quarterly Review screen
│   │   └── retro_sfx.gd          # Zero-asset procedural retro AudioStreamWAV SFX
│   └── assets/
│       ├── models/               # 14 low-poly UV-mapped .glb props (12–112 tris each)
│       ├── textures/             # 16 crisp Neo-PS1 64x64 & 128x128 PNG textures
│       └── shaders/
│           ├── neo_ps1_prop.gdshader  # Nearest-neighbor, Gouraud vertex lighting, 15-bit steps
│           └── neo_ps1_post.gdshader  # Toggleable 4x4 Bayer dither & subtle CRT scanlines
├── raw_textures/                 # Original 1024x1024 AI-generated source textures
└── tools/
    ├── textures/
    │   ├── ps1_texture_pipeline.py       # AI -> 128x128 RGB555 Bayer-dithered CLUT converter
    │   └── generate_misc_ps1_textures.py # Supporting 64x64 pixel-art prop textures
    └── blender/
        ├── generate_90s_props_blender.py # Native Blender (bpy) prop builder & .glb exporter
        └── export_starter_glbs.py        # Pure-Python .glb generator (no Blender required)
```

---

## 1. Playtest Immediately in Godot 4

1. Open **Godot 4.3+** -> **Import** -> select `late_stage_katamari/godot/project.godot`.
2. Press **F5** (Play).
3. Steer by **clicking and dragging** anywhere on the lower screen (emulates one-thumb mobile touch) OR using **WASD / Arrow keys**.
4. Hit **180 cm** before the 90-second timer ends to crush your rent quota (push past **225 cm** for S-Rank *Synergy Overlord*).
5. Slam into oversized furniture at full speed to test the bounce-back & 1–2 item knock-off penalty!

---

## 2. Export an Android APK

1. In Godot: **Editor -> Manage Export Templates -> Download and Install**.
2. Install **Android Studio** (or Android SDK command-line tools + OpenJDK 17) and set the **Android SDK Path** + **Debug Keystore** under **Editor -> Editor Settings -> Export -> Android**.
3. Go to **Project -> Export**, select the pre-configured **Android** preset, and click **Export Project** -> outputs `builds/late_stage_katamari_95.apk`.
4. Sideload onto your phone via USB (`adb install builds/late_stage_katamari_95.apk`) or copy the APK directly.

---

## 3. Adding New AI-Generated Neo-PS1 Textures

To avoid the "muddy AI asset flip" look, always prompt your image generator for:
> *"Flat orthographic 2D game texture of [object], completely even unlit lighting, no shadows, no perspective, fills the square frame edge to edge, bold 1990s graphic design."*

Then run the image through the PS1 texture pipeline:

```bash
# Single prop texture (128x128, 32-color CLUT, PS1 15-bit Bayer dithering):
python3 tools/textures/ps1_texture_pipeline.py raw_textures/my_prop.png godot/assets/textures/my_prop.png --size 128 --colors 32 --dither bayer

# Seamless floor/wall/fabric texture:
python3 tools/textures/ps1_texture_pipeline.py raw_textures/my_rug.png godot/assets/textures/my_rug.png --size 128 --colors 32 --dither bayer --seamless
```

---

## 4. Authoring / Editing Props in Blender

### Option A: Generate the editable `.blend` showcase & re-export `.glb`
```bash
blender --background --python tools/blender/generate_90s_props_blender.py -- --out godot/assets/models
```
Open `tools/blender/90s_bedroom_props.blend` in Blender to sculpt/tweak any prop, keep its origin at `(0, 0, 0)` (center of mass), keep triangle counts under ~150 tris, shade flat, and export as `.glb` (`Format: glTF Binary`, `+Y Up`, `Apply Modifiers`).

### Option B: Register a brand-new prop in Godot
1. Drop your new `my_prop.glb` into `godot/assets/models/` and `my_prop.png` into `godot/assets/textures/`.
2. Add an entry to `PROPS` in `godot/scripts/prop_catalog.gd` (pick its `tier`, `item_size`, `growth_volume`, and satirical `quips`).
3. Add its spawn quota to `godot/scripts/room_builder.gd`.
