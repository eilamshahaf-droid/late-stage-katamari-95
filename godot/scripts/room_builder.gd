class_name RoomBuilder
extends Node3D
## Builds the 24m x 24m natural-floorplan Studio Apartment '95 (Entryway Foyer &
## Ramped Study Desk, L-Shaped Galley Kitchenette with linoleum tile, NW Sleeping
## Alcove & NE TV Entertainment Lounge) synced 1:1 with Sprint 3 Map 1 (12->78 cm
## Quota, 108 cm S-Rank) in docs/maps.js:
## - 5 architectural partition walls (Galley Kitchen at x=1.5, Archway at z=0, Bedroom stub-wall)
## - 4 retro bordered area rugs (rug_90s_accent.png at y = 0.009)
## - 7 glowing backlit framed architectural windows on outer walls
## - 26 architectural furniture set-pieces with shakable metadata for bump-to-shake
##   (study_desk, bookshelf, kitchen_counter, dining_table, tv_stand, coffee_table,
##   file_cabinet, vhs_shelf)
## - 6 multi-level sloped ramps (Coffee Tables 0.42m, Breakfast Dining Table 0.72m,
##   West Study Desk & NW Writing Desk 0.76m) + horizontal sky-bridge helper support
## - Starter micro-ring around (-6.0, 8.8), shelf-hosted & tabletop fixedProps,
##   Gate 1 Trash Bins & Gate 2 Archway Boxes, and slower-pacing zoneSpawns.

const ROOM_HALF := 12.0
const WALL_HEIGHT := 4.8
const SPAWN_XZ := Vector2(-6.0, 8.8)
const RUG_ACCENT_TEX := "res://assets/textures/rug_90s_accent.png"
const SHAKABLE_FURNITURE := [
	"study_desk",
	"bookshelf",
	"kitchen_counter",
	"dining_table",
	"tv_stand",
	"coffee_table",
	"file_cabinet",
	"vhs_shelf",
]

var props_root: Node3D = null

var _wall_footprints: Array[Dictionary] = []
var _furniture_footprints: Array[Dictionary] = []
var _ramp_footprints: Array[Dictionary] = []


func build_room_shell() -> void:
	_wall_footprints.clear()
	_furniture_footprints.clear()
	_ramp_footprints.clear()

	# 1. Base calm slate-teal carpet floor
	var floor_body := StaticBody3D.new()
	floor_body.name = "ApartmentFloor"
	floor_body.collision_layer = 1
	floor_body.collision_mask = 0

	var floor_mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(ROOM_HALF * 2.0, ROOM_HALF * 2.0)
	floor_mesh.mesh = plane
	floor_mesh.material_override = PropCatalog.make_env_material(
		"res://assets/textures/room_carpet_90s.png",
		Vector2(7.0, 7.0)
	)
	floor_body.add_child(floor_mesh)

	# Zone 2 Galley Kitchenette linoleum tile floor patch aligned to x = 1.5 partition wall
	var kitchen_mesh := MeshInstance3D.new()
	var kplane := PlaneMesh.new()
	kplane.size = Vector2(10.4, 11.9)
	kitchen_mesh.mesh = kplane
	kitchen_mesh.position = Vector3(6.75, 0.008, 6.0)
	kitchen_mesh.material_override = PropCatalog.make_env_material(
		"res://assets/textures/floor_kitchen_90s.png",
		Vector2(4.0, 4.0)
	)
	floor_body.add_child(kitchen_mesh)

	# 4 Cozy retro bordered area rugs (Entryway Foyer mat, Study Lounge, Sleeping Alcove, NE TV Lounge)
	var rug_defs := [
		{"x": -6.0, "z": 10.2, "w": 3.8, "d": 2.6, "tex": RUG_ACCENT_TEX},
		{"x": -6.0, "z": 4.8, "w": 6.2, "d": 5.0, "tex": RUG_ACCENT_TEX},
		{"x": -8.0, "z": -8.2, "w": 5.4, "d": 5.0, "tex": RUG_ACCENT_TEX},
		{"x": 4.2, "z": -8.8, "w": 6.0, "d": 5.2, "tex": RUG_ACCENT_TEX},
	]
	for rug in rug_defs:
		_add_area_rug(
			floor_body,
			float(rug["x"]),
			float(rug["z"]),
			float(rug["w"]),
			float(rug["d"]),
			str(rug["tex"])
		)

	var floor_col := CollisionShape3D.new()
	var floor_box := BoxShape3D.new()
	floor_box.size = Vector3(ROOM_HALF * 2.0 + 1.0, 0.5, ROOM_HALF * 2.0 + 1.0)
	floor_col.shape = floor_box
	floor_col.position = Vector3(0.0, -0.25, 0.0)
	floor_body.add_child(floor_col)
	add_child(floor_body)

	# 2. Outer Perimeter Walls
	var wall_mat := PropCatalog.make_env_material(
		"res://assets/textures/room_wallpaper_90s.png",
		Vector2(5.0, 1.0)
	)
	var wall_defs := [
		["NorthWall", Vector3(0.0, WALL_HEIGHT * 0.5, -ROOM_HALF), Vector3(0.0, 0.0, 0.0)],
		["SouthWall", Vector3(0.0, WALL_HEIGHT * 0.5, ROOM_HALF), Vector3(0.0, PI, 0.0)],
		["WestWall", Vector3(-ROOM_HALF, WALL_HEIGHT * 0.5, 0.0), Vector3(0.0, PI * 0.5, 0.0)],
		["EastWall", Vector3(ROOM_HALF, WALL_HEIGHT * 0.5, 0.0), Vector3(0.0, -PI * 0.5, 0.0)],
	]
	for w in wall_defs:
		var wb := StaticBody3D.new()
		wb.name = w[0]
		wb.collision_layer = 1
		wb.collision_mask = 0
		wb.position = w[1]
		wb.rotation = w[2]

		var wm := MeshInstance3D.new()
		var q := QuadMesh.new()
		q.size = Vector2(ROOM_HALF * 2.0, WALL_HEIGHT)
		wm.mesh = q
		wm.material_override = wall_mat
		wb.add_child(wm)

		var wc := CollisionShape3D.new()
		var wbox := BoxShape3D.new()
		wbox.size = Vector3(ROOM_HALF * 2.0, WALL_HEIGHT, 0.5)
		wc.shape = wbox
		wc.position = Vector3(0.0, 0.0, -0.25)
		wb.add_child(wc)
		add_child(wb)

	# 3. Natural Architectural Interior Partitions (Galley Kitchen x=1.5, Archway z=0, Bedroom stub-wall)
	var partitions := [
		[Vector3(1.5, 1.7, 2.2625), Vector3(0.45, 3.4, 4.075)],
		[Vector3(1.5, 1.7, 9.85), Vector3(0.45, 3.4, 4.3)],
		[Vector3(-7.7, 1.8, 0.0), Vector3(8.6, 3.6, 0.45)],
		[Vector3(6.5, 1.8, 0.0), Vector3(11.0, 3.6, 0.45)],
		[Vector3(-2.2, 1.6, -10.5), Vector3(0.40, 3.2, 3.0)],
	]
	for part in partitions:
		var pos: Vector3 = part[0]
		var sz: Vector3 = part[1]
		var pb := StaticBody3D.new()
		pb.collision_layer = 1
		pb.collision_mask = 0
		pb.position = pos
		var pm := MeshInstance3D.new()
		var bmesh := BoxMesh.new()
		bmesh.size = sz
		pm.mesh = bmesh
		pm.material_override = wall_mat
		pb.add_child(pm)
		var pc := CollisionShape3D.new()
		var bshape := BoxShape3D.new()
		bshape.size = sz
		pc.shape = bshape
		pb.add_child(pc)
		add_child(pb)
		_wall_footprints.append({
			"min_x": pos.x - sz.x * 0.5,
			"max_x": pos.x + sz.x * 0.5,
			"min_z": pos.z - sz.z * 0.5,
			"max_z": pos.z + sz.z * 0.5,
		})

	# 4. Architectural Furniture Set-Pieces & Multi-Level Ramps (26 furniture + 6 ramps synced with Map 1 in docs/maps.js)
	var furniture_root := Node3D.new()
	furniture_root.name = "FurnitureContainer"
	add_child(furniture_root)

	var furniture_defs := [
		# Zone 1: Entryway Foyer & West Study Corner (9 architectural pieces)
		{"type": "coffee_table", "x": -6.0, "z": 4.8, "yaw": 0.0},
		{"type": "study_desk", "x": -11.40, "z": 5.8, "yaw": PI * 0.5},
		{"type": "couch_sofa", "x": -2.8, "z": 11.20, "yaw": PI},
		{"type": "tv_stand", "x": -6.0, "z": 0.75, "yaw": 0.0},
		{"type": "bookshelf", "x": -11.58, "z": 2.8, "yaw": PI * 0.5},
		{"type": "file_cabinet", "x": -11.45, "z": 7.25, "yaw": PI * 0.5},
		{"type": "floor_lamp", "x": -11.35, "z": 11.35, "yaw": 0.0},
		{"type": "potted_plant", "x": 0.75, "z": 3.85, "yaw": 0.0},
		{"type": "potted_plant", "x": 0.75, "z": 8.15, "yaw": 0.0},
		# Zone 2: L-Shaped Galley Kitchenette & Breakfast Nook (7 architectural pieces)
		{"type": "kitchen_counter", "x": 11.40, "z": 4.2, "yaw": -PI * 0.5},
		{"type": "kitchen_counter", "x": 11.40, "z": 7.4, "yaw": -PI * 0.5},
		{"type": "kitchen_counter", "x": 9.20, "z": 11.40, "yaw": PI},
		{"type": "dining_table", "x": 5.6, "z": 9.2, "yaw": 0.0},
		{"type": "coffee_table", "x": 5.8, "z": 3.2, "yaw": 0.0},
		{"type": "bookshelf", "x": 3.6, "z": 0.65, "yaw": 0.0},
		{"type": "floor_lamp", "x": 11.35, "z": 0.90, "yaw": 0.0},
		# Zone 3: NW Sleeping Alcove & NE TV Entertainment Lounge (10 architectural pieces — total 26!)
		{"type": "coffee_table", "x": 4.2, "z": -9.2, "yaw": 0.0},
		{"type": "couch_sofa", "x": 4.2, "z": -7.4, "yaw": PI},
		{"type": "tv_stand", "x": 4.2, "z": -11.35, "yaw": 0.0},
		{"type": "study_desk", "x": -9.4, "z": -1.2, "yaw": 0.0},
		{"type": "bookshelf", "x": -11.58, "z": -5.2, "yaw": PI * 0.5},
		{"type": "bookshelf", "x": 11.58, "z": -5.6, "yaw": -PI * 0.5},
		{"type": "floor_lamp", "x": -11.35, "z": -11.35, "yaw": 0.0},
		{"type": "floor_lamp", "x": 6.4, "z": -7.4, "yaw": 0.0},
		{"type": "potted_plant", "x": -3.8, "z": -0.75, "yaw": 0.0},
		{"type": "potted_plant", "x": 1.6, "z": -0.75, "yaw": 0.0},
	]
	for f in furniture_defs:
		_add_furniture_piece(
			furniture_root,
			str(f["type"]),
			float(f["x"]),
			float(f["z"]),
			float(f["yaw"])
		)

	var ramp_defs := [
		# Ramp 1: Entryway rug -> Study Coffee Table (0 -> 0.42)
		{"x": -6.0, "z": 5.91, "w": 1.10, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z", "is_bridge": false},
		# Ramp 2: Study floor -> West Study Desk (0 -> 0.76, climb straight onto your desktop!)
		{"x": -10.08, "z": 5.80, "w": 1.80, "d": 0.84, "low_y": 0.0, "high_y": 0.76, "dir": "-x", "is_bridge": false},
		# Ramp 3: Galley Kitchen floor -> Breakfast Low Island Coffee Table (0 -> 0.42)
		{"x": 5.8, "z": 4.31, "w": 1.10, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z", "is_bridge": false},
		# Ramp 4: Galley Kitchen floor -> Breakfast Dining Table (0 -> 0.72)
		{"x": 5.6, "z": 7.67, "w": 0.90, "d": 1.80, "low_y": 0.0, "high_y": 0.72, "dir": "+z", "is_bridge": false},
		# Ramp 5: TV Lounge floor -> Living Room Coffee Table (0 -> 0.42)
		{"x": 2.80, "z": -9.2, "w": 1.40, "d": 0.82, "low_y": 0.0, "high_y": 0.42, "dir": "+x", "is_bridge": false},
		# Ramp 6: Sleeping Alcove floor -> NW Writing Desk (0 -> 0.76)
		{"x": -9.40, "z": -2.52, "w": 0.90, "d": 1.80, "low_y": 0.0, "high_y": 0.76, "dir": "+z", "is_bridge": false},
	]
	for r in ramp_defs:
		_add_ramp_wedge(
			furniture_root,
			float(r["x"]),
			float(r["z"]),
			float(r["w"]),
			float(r["d"]),
			float(r["low_y"]),
			float(r["high_y"]),
			str(r["dir"]),
			bool(r.get("is_bridge", false))
		)

	# 5. Glowing Backlit Framed Windows on Outer Perimeter Walls (synced with Map 1)
	var window_tint := Color(1.0, 0.851, 0.627) # 0xffd9a0 warm late-afternoon sunlight
	var window_defs := [
		{"pos": Vector3(0.0, 2.55, -ROOM_HALF + 0.08), "ry": 0.0, "size": Vector2(3.4, 2.1), "tint": window_tint},
		{"pos": Vector3(-ROOM_HALF + 0.08, 2.45, 1.8), "ry": PI * 0.5, "size": Vector2(2.4, 1.9), "tint": window_tint},
		{"pos": Vector3(-ROOM_HALF + 0.08, 2.45, -6.0), "ry": PI * 0.5, "size": Vector2(2.8, 2.0), "tint": window_tint},
		{"pos": Vector3(ROOM_HALF - 0.08, 2.45, 2.4), "ry": -PI * 0.5, "size": Vector2(2.4, 1.9), "tint": window_tint},
		{"pos": Vector3(ROOM_HALF - 0.08, 2.45, -6.0), "ry": -PI * 0.5, "size": Vector2(2.8, 2.0), "tint": window_tint},
		{"pos": Vector3(-6.0, 2.45, ROOM_HALF - 0.08), "ry": PI, "size": Vector2(3.0, 1.9), "tint": window_tint},
		{"pos": Vector3(6.0, 2.45, ROOM_HALF - 0.08), "ry": PI, "size": Vector2(2.6, 1.9), "tint": window_tint},
	]
	for win in window_defs:
		_add_backlit_window(win["pos"], float(win["ry"]), win["size"], win["tint"])

	# 6. Wall Posters & Balanced Warm/Cool Environment Lighting
	_add_wall_poster(Vector3(-6.0, 2.4, -ROOM_HALF + 0.08), 0.0, "res://assets/textures/prop_vhs_sleeve_90s.png", Vector2(2.3, 2.6))
	_add_wall_poster(Vector3(6.0, 2.4, -ROOM_HALF + 0.08), 0.0, "res://assets/textures/prop_final_notice_90s.png", Vector2(2.3, 2.5))
	_add_wall_poster(Vector3(-ROOM_HALF + 0.08, 2.3, 6.0), PI * 0.5, "res://assets/textures/prop_soda_can_90s.png", Vector2(2.4, 2.2))
	_add_wall_poster(Vector3(ROOM_HALF - 0.08, 2.3, 6.0), -PI * 0.5, "res://assets/textures/prop_pizza_box_90s.png", Vector2(2.3, 2.3))

	var env_node := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.13, 0.11, 0.18)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.88, 0.88, 0.94)
	env.ambient_light_energy = 0.78
	env_node.environment = env
	add_child(env_node)

	var sun := DirectionalLight3D.new()
	sun.name = "ApartmentLight"
	sun.light_color = Color(1.0, 0.94, 0.85)
	sun.light_energy = 1.25
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 32.0
	sun.rotation_degrees = Vector3(-54.0, 34.0, 0.0)
	add_child(sun)

	props_root = Node3D.new()
	props_root.name = "PropsContainer"
	add_child(props_root)


func _add_area_rug(parent: Node3D, x: float, z: float, w: float, d: float, tex_path: String) -> void:
	var rug_mesh := MeshInstance3D.new()
	rug_mesh.name = "AreaRug"
	var rplane := PlaneMesh.new()
	rplane.size = Vector2(w, d)
	rug_mesh.mesh = rplane
	rug_mesh.position = Vector3(x, 0.009, z)
	rug_mesh.material_override = PropCatalog.make_env_material(tex_path, Vector2.ONE)
	rug_mesh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(rug_mesh)


func _add_backlit_window(pos: Vector3, rot_y: float, size: Vector2, tint: Color) -> void:
	var win_root := Node3D.new()
	win_root.name = "BacklitWindow"
	win_root.position = pos
	win_root.rotation.y = rot_y

	var frame_mat := StandardMaterial3D.new()
	frame_mat.albedo_color = Color(0.15, 0.12, 0.17)
	frame_mat.roughness = 0.88

	var glass_mat := StandardMaterial3D.new()
	glass_mat.albedo_color = tint
	glass_mat.emission_enabled = true
	glass_mat.emission = tint
	glass_mat.emission_energy_multiplier = 1.15
	glass_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED

	# Glowing backlit glass pane
	var glass := MeshInstance3D.new()
	var gq := QuadMesh.new()
	gq.size = size
	glass.mesh = gq
	glass.position = Vector3(0.0, 0.0, 0.01)
	glass.material_override = glass_mat
	glass.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	win_root.add_child(glass)

	# Dark outer architectural frame (header, deeper sill, left/right jambs)
	var frame_parts := [
		[Vector3(0.0, size.y * 0.5 + 0.045, 0.025), Vector3(size.x + 0.18, 0.09, 0.09)],
		[Vector3(0.0, -size.y * 0.5 - 0.05, 0.04), Vector3(size.x + 0.24, 0.10, 0.13)],
		[Vector3(-size.x * 0.5 - 0.045, 0.0, 0.025), Vector3(0.09, size.y + 0.09, 0.09)],
		[Vector3(size.x * 0.5 + 0.045, 0.0, 0.025), Vector3(0.09, size.y + 0.09, 0.09)],
		# Horizontal center mullion
		[Vector3(0.0, 0.0, 0.03), Vector3(size.x, 0.055, 0.045)],
	]
	if size.x >= 3.0:
		frame_parts.append([Vector3(-size.x * 0.18, 0.0, 0.03), Vector3(0.055, size.y, 0.045)])
		frame_parts.append([Vector3(size.x * 0.18, 0.0, 0.03), Vector3(0.055, size.y, 0.045)])
	else:
		frame_parts.append([Vector3(0.0, 0.0, 0.03), Vector3(0.055, size.y, 0.045)])

	for fp in frame_parts:
		var bar := MeshInstance3D.new()
		var bm := BoxMesh.new()
		bm.size = fp[1]
		bar.mesh = bm
		bar.position = fp[0]
		bar.material_override = frame_mat
		bar.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		win_root.add_child(bar)

	add_child(win_root)


func _add_furniture_piece(parent: Node3D, furn_id: String, x: float, z: float, yaw: float) -> void:
	if not PropCatalog.FURNITURE.has(furn_id):
		return
	var spec: Dictionary = PropCatalog.FURNITURE[furn_id]
	var w := float(spec["w"])
	var h := float(spec["h"])
	var d := float(spec["d"])

	var body := StaticBody3D.new()
	body.name = furn_id
	body.collision_layer = 1
	body.collision_mask = 0
	body.position = Vector3(x, h * 0.5, z)
	body.rotation.y = yaw

	var mesh_root: Node3D = null
	var scene := PropCatalog.get_furniture_scene(furn_id)
	if scene != null:
		mesh_root = scene.instantiate() as Node3D
		if mesh_root != null:
			body.add_child(mesh_root)
			_apply_material_recursive(mesh_root, PropCatalog.get_furniture_material(furn_id))

	var col := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(w, h, d)
	col.shape = box
	body.add_child(col)

	var swap_xz := absf(sin(yaw)) > 0.5
	var world_half_w := (d if swap_xz else w) * 0.5
	var world_half_d := (w if swap_xz else d) * 0.5

	# Tag shakable furniture StaticBody3Ds so KatamariBall can detect, rattle & shake loot off them!
	if furn_id in SHAKABLE_FURNITURE:
		body.set_meta("shakable", true)
		body.set_meta("furniture_type", furn_id)
		body.set_meta("furniture_name", str(spec["name"]))
		body.set_meta("half_w", w * 0.5)
		body.set_meta("half_d", d * 0.5)
		body.set_meta("world_half_w", world_half_w)
		body.set_meta("world_half_d", world_half_d)
		body.set_meta("top_y", h)
		body.set_meta("yaw", yaw)
		body.set_meta("base_pos", body.position)
		body.set_meta("shake_cooldown_until", 0.0)
		if mesh_root != null:
			body.set_meta("mesh_root", mesh_root)

	parent.add_child(body)

	_furniture_footprints.append({
		"x": x,
		"z": z,
		"half_w": world_half_w,
		"half_d": world_half_d,
	})


func _add_sky_bridge(
	parent: Node3D,
	x: float,
	z: float,
	w: float,
	d: float,
	deck_y: float
) -> void:
	# Crisp thin beveled Neo-PS1 wooden/cardboard plank sky-bridge with top flush at y = deck_y
	var plank_h := 0.05
	var body := StaticBody3D.new()
	body.name = "SkyBridge"
	body.collision_layer = 1
	body.collision_mask = 0
	body.position = Vector3(x, deck_y - plank_h * 0.5, z)

	var bridge_mat := PropCatalog.get_furniture_material("ramp_wedge")
	var trim_mat := StandardMaterial3D.new()
	trim_mat.albedo_color = Color(0.361, 0.243, 0.149) # 0x5c3e26
	trim_mat.roughness = 0.88

	var plank_mesh := MeshInstance3D.new()
	var pbox := BoxMesh.new()
	pbox.size = Vector3(w, plank_h, d)
	plank_mesh.mesh = pbox
	plank_mesh.material_override = bridge_mat
	plank_mesh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	body.add_child(plank_mesh)

	# Subtle low beveled side trim rails along the bridge span so sky-bridges pop visually
	var trim_h := 0.022
	var trim_thick := 0.038
	var rail_y := plank_h * 0.5 + trim_h * 0.35
	if w >= d:
		var rbox := BoxMesh.new()
		rbox.size = Vector3(w, trim_h, trim_thick)
		for side in [-1.0, 1.0]:
			var rail := MeshInstance3D.new()
			rail.mesh = rbox
			rail.position = Vector3(0.0, rail_y, side * (d * 0.5 - trim_thick * 0.5))
			rail.material_override = trim_mat
			body.add_child(rail)
	else:
		var rbox := BoxMesh.new()
		rbox.size = Vector3(trim_thick, trim_h, d)
		for side in [-1.0, 1.0]:
			var rail := MeshInstance3D.new()
			rail.mesh = rbox
			rail.position = Vector3(side * (w * 0.5 - trim_thick * 0.5), rail_y, 0.0)
			rail.material_override = trim_mat
			body.add_child(rail)

	var col := CollisionShape3D.new()
	var bshape := BoxShape3D.new()
	bshape.size = Vector3(w, plank_h, d)
	col.shape = bshape
	body.add_child(col)
	parent.add_child(body)

	# Elevated sky-bridges (deck_y > 0.30) leave the floor underneath open for floor clutter!
	if deck_y <= 0.30:
		_ramp_footprints.append({
			"x": x,
			"z": z,
			"half_w": w * 0.5,
			"half_d": d * 0.5,
		})


func _add_ramp_wedge(
	parent: Node3D,
	x: float,
	z: float,
	w: float,
	d: float,
	low_y: float,
	high_y: float,
	dir: String,
	is_bridge: bool = false
) -> void:
	if is_bridge or absf(high_y - low_y) < 0.02:
		_add_sky_bridge(parent, x, z, w, d, low_y)
		return

	var yaw := 0.0
	var swap_xz := false
	match dir.to_lower():
		"+z", "south":
			yaw = PI
		"-x", "west":
			yaw = PI * 0.5
			swap_xz = true
		"+x", "east":
			yaw = -PI * 0.5
			swap_xz = true
		_:
			yaw = 0.0

	var local_w := d if swap_xz else w
	var local_d := w if swap_xz else d
	var h_span := maxf(0.05, high_y - low_y)

	var body := StaticBody3D.new()
	body.name = "RampWedge"
	body.collision_layer = 1
	body.collision_mask = 0
	body.position = Vector3(x, (low_y + high_y) * 0.5, z)
	body.rotation.y = yaw

	var ramp_spec: Dictionary = PropCatalog.FURNITURE["ramp_wedge"]
	var scene := PropCatalog.get_furniture_scene("ramp_wedge")
	if scene != null:
		var mesh_root := scene.instantiate() as Node3D
		if mesh_root != null:
			# Dynamic Y-scale: (high_y - low_y) / 0.42 so ramps climb cleanly to 0.42m, 0.72m, 0.76m+!
			mesh_root.scale = Vector3(
				local_w / float(ramp_spec["w"]),
				h_span / 0.42,
				local_d / float(ramp_spec["d"])
			)
			body.add_child(mesh_root)
			_apply_material_recursive(mesh_root, PropCatalog.get_furniture_material("ramp_wedge"))

	# Exact 6-vertex ConvexPolygonShape3D rising linearly from +Z (low) to -Z (high)
	var hw := local_w * 0.5
	var hh := h_span * 0.5
	var hd := local_d * 0.5
	var col := CollisionShape3D.new()
	var convex := ConvexPolygonShape3D.new()
	convex.points = PackedVector3Array([
		Vector3(-hw, -hh, hd),
		Vector3(hw, -hh, hd),
		Vector3(-hw, -hh, -hd),
		Vector3(hw, -hh, -hd),
		Vector3(-hw, hh, -hd),
		Vector3(hw, hh, -hd),
	])
	col.shape = convex
	body.add_child(col)
	parent.add_child(body)

	# Elevated step-up ramps (low_y > 0.30) leave floor space underneath open!
	if low_y <= 0.30:
		_ramp_footprints.append({
			"x": x,
			"z": z,
			"half_w": w * 0.5,
			"half_d": d * 0.5,
		})


func _apply_material_recursive(node: Node, mat: Material) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		mi.material_override = mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	for child in node.get_children():
		_apply_material_recursive(child, mat)


func _add_wall_poster(pos: Vector3, rot_y: float, tex_path: String, size: Vector2) -> void:
	var mi := MeshInstance3D.new()
	var q := QuadMesh.new()
	q.size = size
	mi.mesh = q
	mi.position = pos
	mi.rotation.y = rot_y
	mi.material_override = PropCatalog.make_env_material(tex_path, Vector2.ONE)
	add_child(mi)


func populate_props(seed_val: int = 1995) -> Array[PickupProp]:
	for child in props_root.get_children():
		child.queue_free()

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var spawned: Array[PickupProp] = []
	var occupied: Array[Vector3] = [Vector3(SPAWN_XZ.x, SPAWN_XZ.y, 0.56)]

	# 1. Starter Micro-Ring right around Entryway Foyer spawn (-6.0, 8.8) — all 100% pickable at 12 cm start!
	var starter_ids := ["penny_coin", "battery_pack", "sticky_note", "arcade_token"]
	for i in range(14):
		var angle := (float(i) / 14.0) * TAU + rng.randf_range(-0.11, 0.11)
		var dist := rng.randf_range(0.62, 1.77)
		var pos := Vector2(SPAWN_XZ.x + cos(angle) * dist, SPAWN_XZ.y + sin(angle) * dist)
		if not _overlaps_wall(pos, 0.22) and not _overlaps_furniture_or_ramp(pos, 0.16):
			var prop := _spawn_one(starter_ids[i % starter_ids.size()], pos, rng.randf_range(0.0, TAU), 0.0)
			spawned.append(prop)
			occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.06))

	# 2. Hand-authored Entryway Drop, Breadcrumb Trails, Tabletop & Shelf-Hosted Loot, Clutter Rings & Barricades
	# Format: [id, Vector2(x, z), yaw, surface_y] (synced 1:1 with Sprint 3 Map 1 in docs/maps.js)
	var fixed := [
		# --- Gate 1: Trash Bin Barricade across Galley Kitchenette doorway (x = 1.5, z = 4.3..7.7; unlocks ~32.4cm!) ---
		["trash_bin", Vector2(1.5, 4.75), 0.08, 0.0],
		["trash_bin", Vector2(1.5, 5.58), -0.06, 0.0],
		["trash_bin", Vector2(1.5, 6.42), 0.11, 0.0],
		["trash_bin", Vector2(1.5, 7.25), -0.09, 0.0],

		# --- Gate 2: Living Suite Archway Barricade (z = 0, x = -3.4..1.0; unlocks ~51-55cm!) ---
		["pizza_box", Vector2(-2.85, 0.0), 0.05, 0.0],
		["cardboard_box", Vector2(-1.75, 0.0), -0.08, 0.0],
		["cardboard_box", Vector2(-0.65, 0.0), 0.12, 0.0],
		["pizza_box", Vector2(0.45, 0.0), -0.06, 0.0],

		# --- Zone 1 Vignette A: Study Coffee Table TOP (surface_y: 0.42, via Ramp 1!) ---
		["penny_coin", Vector2(-6.38, 5.04), 0.2, 0.42],
		["sticky_note", Vector2(-6.10, 5.02), -0.15, 0.42],
		["floppy_disk", Vector2(-5.82, 5.02), 0.3, 0.42],
		["exposure_buck", Vector2(-5.54, 5.00), -0.2, 0.42],
		["soda_can", Vector2(-6.42, 4.62), 0.1, 0.42],
		["coffee_mug", Vector2(-5.56, 4.62), -0.4, 0.42],
		["magazine_pile", Vector2(-6.00, 4.64), 0.04, 0.42],

		# --- Zone 1 Vignette B: West Study Desk Workstation TOP (surface_y: 0.76, via Ramp 2!) ---
		["penny_coin", Vector2(-11.58, 5.20), 0.2, 0.76],
		["sticky_note", Vector2(-11.20, 5.22), -0.2, 0.76],
		["floppy_disk", Vector2(-11.58, 5.60), 0.1, 0.76],
		["mouse_ball", Vector2(-11.18, 5.58), PI * 0.5, 0.76],
		["coffee_mug", Vector2(-11.58, 5.98), 0.4, 0.76],
		["stapler", Vector2(-11.18, 5.96), 0.1, 0.76],
		["desk_phone", Vector2(-11.52, 6.38), PI * 0.5, 0.76],
		["trial_cd", Vector2(-11.16, 6.36), 0.3, 0.76],
		["trash_bin", Vector2(-10.55, 4.55), 0.2, 0.0],

		# --- Zone 1 Vignette C: West Study Bookshelf SHELVES (bump-to-shake! surface_y: 0.65 & 1.05) ---
		["penny_coin", Vector2(-11.58, 2.36), 0.1, 0.65],
		["floppy_disk", Vector2(-11.58, 2.80), -0.2, 0.65],
		["vhs_tape", Vector2(-11.58, 3.24), 0.15, 1.05],
		["battery_pack", Vector2(-11.58, 2.58), 0.2, 1.05],

		# --- Zone 1 Vignette D: Study TV Console TOP (surface_y: 0.56 — bump-to-shake!) ---
		["vhs_tape", Vector2(-6.42, 0.75), 0.2, 0.56],
		["ramen_cup", Vector2(-6.00, 0.75), 0.0, 0.56],
		["soda_can", Vector2(-5.58, 0.75), 0.1, 0.56],

		# --- Zone 1 Vignette E: Entryway Shoe & Mail Drop + Breadcrumb Trails ---
		["sneaker", Vector2(-7.15, 10.65), 0.28, 0.0],
		["sneaker", Vector2(-6.55, 10.75), -0.18, 0.0],
		["rent_bill", Vector2(-5.85, 10.55), 0.15, 0.0],
		["rent_bill", Vector2(-5.35, 10.72), -0.22, 0.0],
		["magazine_pile", Vector2(-6.00, 10.05), 0.12, 0.0],
		["penny_coin", Vector2(-5.45, 10.15), 0.0, 0.0],
		["textbook", Vector2(-8.40, 10.85), 0.08, 0.0],
		# Penny trail straight from spawn (-6.0, 8.8) up Ramp 1
		["penny_coin", Vector2(-6.00, 8.20), 0.0, 0.0],
		["sticky_note", Vector2(-6.18, 7.82), -0.25, 0.0],
		["penny_coin", Vector2(-5.82, 7.82), 0.2, 0.0],
		["battery_pack", Vector2(-6.00, 7.46), 0.4, 0.0],
		["floppy_disk", Vector2(-6.22, 7.12), 0.15, 0.0],
		["exposure_buck", Vector2(-5.78, 7.12), -0.3, 0.0],
		["trial_cd", Vector2(-6.00, 6.78), 0.1, 0.0],
		# Trail west toward Ramp 2 (Study Desk climb!)
		["penny_coin", Vector2(-7.65, 5.80), 0.1, 0.0],
		["sticky_note", Vector2(-8.15, 5.80), -0.2, 0.0],
		["floppy_disk", Vector2(-8.65, 5.80), 0.15, 0.0],
		# Trail east from Study Coffee Table -> Galley Kitchen Gate 1 (x = 1.5)
		["penny_coin", Vector2(-4.85, 6.00), 0.1, 0.0],
		["sticky_note", Vector2(-3.55, 6.00), -0.2, 0.0],
		["floppy_disk", Vector2(-2.85, 6.00), 0.3, 0.0],
		["trial_cd", Vector2(-2.15, 6.00), -0.1, 0.0],
		["magazine_pile", Vector2(-1.40, 6.00), 0.15, 0.0],
		["soda_can", Vector2(-0.60, 6.00), 0.0, 0.0],
		["ramen_cup", Vector2(0.25, 6.00), 0.2, 0.0],
		# Messy living/study floor clutter ring (kept desk-scale!)
		["magazine_pile", Vector2(-3.30, 10.15), 0.2, 0.0],
		["vhs_tape", Vector2(-2.65, 10.15), -0.15, 0.0],
		["soda_can", Vector2(-2.05, 10.22), 0.0, 0.0],
		["textbook", Vector2(-0.95, 10.55), 0.18, 0.0],
		["sneaker", Vector2(-7.55, 4.55), -0.15, 0.0],
		["textbook", Vector2(-7.60, 3.45), 0.1, 0.0],
		["textbook", Vector2(-7.05, 3.30), -0.3, 0.0],
		["vhs_tape", Vector2(-4.75, 3.70), 0.1, 0.0],
		["vhs_tape", Vector2(-4.40, 3.75), -0.12, 0.0],
		["vhs_tape", Vector2(-4.05, 3.70), 0.2, 0.0],
		["ramen_cup", Vector2(-4.65, 6.60), 0.0, 0.0],
		["soda_can", Vector2(-4.35, 6.82), 0.5, 0.0],
		["vhs_tape", Vector2(-8.40, 8.35), -0.1, 0.0],
		["textbook", Vector2(-3.40, 8.60), 0.4, 0.0],
		["magazine_pile", Vector2(-2.40, 3.60), 0.15, 0.0],
		["magazine_pile", Vector2(-6.00, 1.75), 0.12, 0.0],
		["vhs_tape", Vector2(-5.45, 1.75), -0.15, 0.0],
		["soda_can", Vector2(-6.55, 1.75), 0.2, 0.0],
		["trash_bin", Vector2(-0.40, 2.10), -0.15, 0.0],
		["sneaker", Vector2(-9.45, 7.55), 0.3, 0.0],

		# --- Zone 2 Vignette A: L-Shaped Galley Kitchen Counters TOP (surface_y: 0.86, bump-to-shake!) ---
		["microwave", Vector2(11.40, 3.65), -PI * 0.5, 0.86],
		["ramen_cup", Vector2(11.35, 4.45), 0.2, 0.86],
		["coffee_mug", Vector2(11.35, 4.95), -0.3, 0.86],
		["pizza_box", Vector2(11.40, 6.95), 0.1, 0.86],
		["soda_can", Vector2(11.35, 7.70), 0.0, 0.86],
		["soda_can", Vector2(11.35, 8.15), 0.4, 0.86],
		["playdebt_console", Vector2(9.65, 11.40), PI, 0.86],
		["desk_phone", Vector2(8.55, 11.40), PI, 0.86],
		["ramen_cup", Vector2(9.05, 11.20), 0.2, 0.86],
		["trash_bin", Vector2(10.45, 5.80), 0.15, 0.0],
		["trash_bin", Vector2(7.55, 11.20), -0.2, 0.0],

		# --- Zone 2 Vignette B: Kitchen Bookshelf SHELVES (bump-to-shake! surface_y: 0.65 & 1.05) ---
		["ramen_cup", Vector2(3.20, 0.65), 0.1, 0.65],
		["coffee_mug", Vector2(3.60, 0.65), -0.2, 0.65],
		["soda_can", Vector2(4.00, 0.65), 0.2, 1.05],
		["rent_bill", Vector2(3.40, 0.65), 0.0, 1.05],

		# --- Zone 2 Vignette C: Kitchenette Low Island TOP (surface_y: 0.42, via Ramp 3!) + Trail ---
		["pizza_box", Vector2(5.50, 3.16), 0.12, 0.42],
		["ramen_cup", Vector2(6.06, 3.36), 0.0, 0.42],
		["soda_can", Vector2(6.28, 3.04), 0.2, 0.42],
		["rent_bill", Vector2(5.88, 2.94), -0.25, 0.42],
		["penny_coin", Vector2(2.65, 5.95), 0.0, 0.0],
		["soda_can", Vector2(3.45, 5.75), 0.2, 0.0],
		["magazine_pile", Vector2(4.30, 5.50), -0.15, 0.0],
		["ramen_cup", Vector2(5.15, 5.30), 0.1, 0.0],
		["trial_cd", Vector2(5.80, 5.35), 0.2, 0.0],

		# --- Zone 2 Vignette D: Breakfast Dining Table TOP (surface_y: 0.72, via Ramp 4!) ---
		["pizza_box", Vector2(5.60, 9.20), 0.15, 0.72],
		["soda_can", Vector2(5.20, 8.84), 0.0, 0.72],
		["coffee_mug", Vector2(5.98, 9.54), -0.4, 0.72],
		["playdebt_console", Vector2(5.94, 8.84), 0.2, 0.72],
		["magazine_pile", Vector2(3.40, 7.80), 0.25, 0.0],
		["ramen_cup", Vector2(4.20, 7.80), -0.2, 0.0],
		["pizza_box", Vector2(7.95, 7.55), 0.15, 0.0],
		["soda_can", Vector2(8.80, 9.20), 0.0, 0.0],
		["cardboard_box", Vector2(9.60, 5.80), -PI * 0.5, 0.0],
		["crt_monitor", Vector2(8.40, 1.80), -0.2, 0.0],
		["cardboard_box", Vector2(2.85, 10.65), 0.0, 0.0],
		["keyboard_90s", Vector2(3.85, 9.20), PI * 0.5, 0.0],
		["keyboard_90s", Vector2(7.35, 9.20), -PI * 0.5, 0.0],

		# --- Zone 3 Vignette A: NE TV & Lounge Coffee Table TOP (surface_y: 0.42, via Ramp 5!) + TV Console (0.56) ---
		["playdebt_console", Vector2(4.20, -9.20), 0.0, 0.42],
		["vhs_tape", Vector2(3.74, -9.10), 0.2, 0.42],
		["soda_can", Vector2(4.68, -9.06), 0.0, 0.42],
		["trial_cd", Vector2(4.62, -9.42), -0.3, 0.42],
		["boombox", Vector2(4.20, -11.35), 0.0, 0.56],
		["vhs_tape", Vector2(3.74, -11.35), 0.2, 0.56],
		["magazine_pile", Vector2(4.66, -11.35), -0.15, 0.56],
		# Zone 3 Bookshelves SHELVES (West & East — bump-to-shake!)
		["vhs_tape", Vector2(-11.58, -5.60), 0.1, 0.65],
		["magazine_pile", Vector2(-11.58, -5.20), -0.1, 0.65],
		["trial_cd", Vector2(-11.58, -4.80), 0.2, 1.05],
		["vhs_tape", Vector2(11.58, -6.00), -0.1, 0.65],
		["soda_can", Vector2(11.58, -5.60), 0.0, 0.65],
		["coffee_mug", Vector2(11.58, -5.20), 0.3, 1.05],
		# Messy living rug ring around NE sofa & coffee table
		["magazine_pile", Vector2(2.40, -7.50), 0.18, 0.0],
		["pizza_box", Vector2(6.10, -9.20), 0.22, 0.0],
		["ramen_cup", Vector2(5.65, -10.30), -0.15, 0.0],
		["vhs_tape", Vector2(2.80, -10.35), 0.12, 0.0],
		["soda_can", Vector2(5.60, -8.35), -0.1, 0.0],
		["trash_bin", Vector2(7.20, -7.40), -0.2, 0.0],

		# --- Zone 3 Vignette B: NW Sleeping Alcove Writing Desk TOP (surface_y: 0.76, via Ramp 6!) ---
		["crt_monitor", Vector2(-9.50, -1.38), 0.0, 0.76],
		["keyboard_90s", Vector2(-9.30, -0.96), 0.0, 0.76],
		["desk_phone", Vector2(-10.00, -1.25), 0.15, 0.76],
		["coffee_mug", Vector2(-8.85, -1.15), 0.2, 0.76],
		["trash_bin", Vector2(-8.15, -1.20), 0.1, 0.0],
		["office_chair", Vector2(-7.40, -2.55), PI, 0.0],
		# Bedroom Alcove: Futon Bed flanked by 2 Nightstands + Sneakers + CRT TV
		["futon_bed", Vector2(-8.4, -8.8), 0.0, 0.0],
		["nightstand", Vector2(-10.4, -8.8), 0.0, 0.0],
		["nightstand", Vector2(-6.4, -8.8), 0.0, 0.0],
		["sneaker", Vector2(-8.8, -7.2), 0.25, 0.0],
		["sneaker", Vector2(-8.1, -7.2), -0.2, 0.0],
		["crt_tv", Vector2(-6.8, -5.8), PI * 0.5, 0.0],

		# --- Zone 3 Vignette C: Entertainment Wall & Guest Daybed Futon ---
		["crt_tv", Vector2(1.6, -11.0), 0.0, 0.0],
		["crt_tv", Vector2(7.0, -11.0), 0.0, 0.0],
		["nightstand", Vector2(0.2, -10.8), 0.0, 0.0],
		["nightstand", Vector2(9.8, -11.2), 0.0, 0.0],
		["futon_bed", Vector2(9.8, -8.8), -PI * 0.5, 0.0],
		["crt_tv", Vector2(10.2, -2.4), -PI * 0.5, 0.0],
		["nightstand", Vector2(8.2, -1.8), 0.0, 0.0],
		["magazine_pile", Vector2(-5.4, -7.4), 0.2, 0.0],
		["pizza_box", Vector2(8.2, -6.6), -0.2, 0.0],
	]
	for fp in fixed:
		var id: String = fp[0]
		var xz: Vector2 = fp[1]
		var yaw: float = fp[2]
		var sy: float = fp[3]
		var prop := _spawn_one(id, xz, yaw, sy)
		spawned.append(prop)
		if sy < 0.05:
			occupied.append(Vector3(xz.x, xz.y, prop.collider_radius + 0.18))

	# 3. Dense Lived-In Zone-Scoped Clusters tuned for slower Sprint 3 pacing (12 -> 78 cm Quota, 108 cm S-Rank)
	var zones := [
		# Zone 1: Entryway Foyer & Study Nook micro & desktop scatter (grows 12 -> ~45cm!)
		[Vector4(-10.2, 0.4, 1.8, 10.4), [
			["penny_coin", 18], ["battery_pack", 14], ["sticky_note", 16], ["floppy_disk", 12],
			["exposure_buck", 11], ["trial_cd", 10], ["mouse_ball", 9], ["coffee_mug", 8],
			["stapler", 7], ["soda_can", 7], ["ramen_cup", 6], ["magazine_pile", 5],
			["desk_phone", 3], ["rent_bill", 5], ["vhs_tape", 4], ["sneaker", 2], ["textbook", 1],
		]],
		# Zone 2: Galley Kitchenette snacks, dishes & small appliances (grows ~45 -> ~67cm!)
		[Vector4(2.6, 10.0, 1.8, 10.4), [
			["penny_coin", 6], ["soda_can", 8], ["ramen_cup", 8], ["coffee_mug", 6],
			["magazine_pile", 6], ["rent_bill", 5], ["pizza_box", 5], ["trash_bin", 4],
			["cardboard_box", 4], ["crt_monitor", 3], ["playdebt_console", 3],
		]],
		# Zone 3: Sleeping Alcove & TV Lounge (pushes past 78cm Quota, 108cm S-Rank & 116cm Futons -> ~138cm!)
		[Vector4(-10.2, 10.0, -10.2, -1.8), [
			["magazine_pile", 6], ["vhs_tape", 6], ["soda_can", 5], ["pizza_box", 4],
			["cardboard_box", 4], ["crt_monitor", 4], ["microwave", 5], ["boombox", 5],
			["office_chair", 7], ["water_cooler", 3], ["crt_tv", 3], ["nightstand", 2],
		]],
	]
	for z in zones:
		var b: Vector4 = z[0]
		for item in z[1]:
			var id: String = item[0]
			var cnt: int = item[1]
			var rad := float(PropCatalog.PROPS[id]["collider_radius"])
			for _k in range(cnt):
				for _a in range(36):
					var p := Vector2(rng.randf_range(b.x, b.y), rng.randf_range(b.z, b.w))
					if _is_spot_clear(p, rad + 0.10, occupied):
						var prop := _spawn_one(id, p, rng.randf_range(0.0, TAU), 0.0)
						spawned.append(prop)
						occupied.append(Vector3(p.x, p.y, rad + 0.10))
						break

	return spawned


func _overlaps_wall(pos: Vector2, rad: float) -> bool:
	for w in _wall_footprints:
		if (
			pos.x + rad > float(w["min_x"])
			and pos.x - rad < float(w["max_x"])
			and pos.y + rad > float(w["min_z"])
			and pos.y - rad < float(w["max_z"])
		):
			return true
	return false


func _overlaps_furniture_or_ramp(pos: Vector2, rad: float) -> bool:
	for f in _furniture_footprints:
		if (
			absf(pos.x - float(f["x"])) < float(f["half_w"]) + rad
			and absf(pos.y - float(f["z"])) < float(f["half_d"]) + rad
		):
			return true
	for r in _ramp_footprints:
		if (
			absf(pos.x - float(r["x"])) < float(r["half_w"]) + rad
			and absf(pos.y - float(r["z"])) < float(r["half_d"]) + rad
		):
			return true
	return false


func _is_spot_clear(pos: Vector2, rad: float, occupied: Array[Vector3]) -> bool:
	if _overlaps_wall(pos, rad + 0.14):
		return false
	if _overlaps_furniture_or_ramp(pos, rad + 0.12):
		return false
	for o in occupied:
		var dx := pos.x - o.x
		var dz := pos.y - o.y
		var md := rad + o.z
		if dx * dx + dz * dz < md * md:
			return false
	return true


func _spawn_one(id: String, xz: Vector2, yaw: float, surface_y: float = 0.0) -> PickupProp:
	var prop := PickupProp.new()
	prop.setup(id)
	prop.position = Vector3(xz.x, surface_y + prop.y_offset, xz.y)
	prop.rotation.y = yaw
	props_root.add_child(prop)
	return prop
