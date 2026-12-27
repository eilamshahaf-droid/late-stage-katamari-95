class_name RoomBuilder
extends Node3D
## Builds the 24m x 24m multi-zone Studio Apartment '95 (Study Nook, Kitchenette
## with linoleum tile, Living Alcove) synced with Map 1 in docs/maps.js:
## - Interior partition walls & doorways
## - 9 architectural furniture set-pieces (study_desk, coffee_table, kitchen_counter, dining_table)
## - 3 sloped cardboard ramp_wedge ramps flush to the 3 coffee tables
## - Starter micro-ring around (-6.0, 8.6), tabletop & floor fixedProps, and zone-scoped clusters.

const ROOM_HALF := 12.0
const WALL_HEIGHT := 4.8
const SPAWN_XZ := Vector2(-6.0, 8.6)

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

	# Zone 2 Kitchenette linoleum tile floor patch
	var kitchen_mesh := MeshInstance3D.new()
	var kplane := PlaneMesh.new()
	kplane.size = Vector2(11.9, 11.9)
	kitchen_mesh.mesh = kplane
	kitchen_mesh.position = Vector3(6.0, 0.008, 6.0)
	kitchen_mesh.material_override = PropCatalog.make_env_material(
		"res://assets/textures/floor_kitchen_90s.png",
		Vector2(4.0, 4.0)
	)
	floor_body.add_child(kitchen_mesh)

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

	# 3. Solid Interior Partition Walls with Doorways (Study -> Kitchenette -> Living Alcove)
	var partitions := [
		[Vector3(0.0, 1.7, 2.15), Vector3(0.45, 3.4, 4.3)],
		[Vector3(0.0, 1.7, 9.85), Vector3(0.45, 3.4, 4.3)],
		[Vector3(-7.1, 1.8, 0.0), Vector3(9.8, 3.6, 0.45)],
		[Vector3(7.1, 1.8, 0.0), Vector3(9.8, 3.6, 0.45)],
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

	# 4. Architectural Furniture Set-Pieces & Climbable Ramps (synced with Map 1 in docs/maps.js)
	var furniture_root := Node3D.new()
	furniture_root.name = "FurnitureContainer"
	add_child(furniture_root)

	var furniture_defs := [
		# Zone 1: Study Nook
		{"type": "coffee_table", "x": -6.0, "z": 4.8, "yaw": 0.0},
		{"type": "study_desk", "x": -11.40, "z": 6.2, "yaw": PI * 0.5},
		{"type": "study_desk", "x": -3.6, "z": 0.85, "yaw": 0.0},
		# Zone 2: Kitchenette
		{"type": "kitchen_counter", "x": 11.40, "z": 3.4, "yaw": -PI * 0.5},
		{"type": "kitchen_counter", "x": 11.40, "z": 8.6, "yaw": -PI * 0.5},
		{"type": "dining_table", "x": 6.0, "z": 9.2, "yaw": 0.0},
		{"type": "coffee_table", "x": 5.6, "z": 3.2, "yaw": 0.0},
		# Zone 3: Living Alcove
		{"type": "coffee_table", "x": 0.0, "z": -6.4, "yaw": 0.0},
		{"type": "study_desk", "x": -9.8, "z": -1.4, "yaw": 0.0},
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
		# Ramp 1: Study rug -> Study Coffee Table (right ahead of spawn!)
		{"x": -6.0, "z": 5.91, "w": 1.10, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z"},
		# Ramp 2: Kitchenette floor -> Kitchenette Low Island Coffee Table
		{"x": 5.6, "z": 4.31, "w": 1.10, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z"},
		# Ramp 3: Living Alcove floor -> Living Room Coffee Table
		{"x": 0.0, "z": -5.29, "w": 1.10, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z"},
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
			str(r["dir"])
		)

	# 5. Wall Posters & Balanced Warm/Cool Environment Lighting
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

	var scene := PropCatalog.get_furniture_scene(furn_id)
	if scene != null:
		var mesh_root := scene.instantiate() as Node3D
		if mesh_root != null:
			body.add_child(mesh_root)
			_apply_material_recursive(mesh_root, PropCatalog.get_furniture_material(furn_id))

	var col := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(w, h, d)
	col.shape = box
	body.add_child(col)
	parent.add_child(body)

	var swap_xz := absf(sin(yaw)) > 0.5
	_furniture_footprints.append({
		"x": x,
		"z": z,
		"half_w": (d if swap_xz else w) * 0.5,
		"half_d": (w if swap_xz else d) * 0.5,
	})


func _add_ramp_wedge(
	parent: Node3D,
	x: float,
	z: float,
	w: float,
	d: float,
	low_y: float,
	high_y: float,
	dir: String
) -> void:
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
			mesh_root.scale = Vector3(
				local_w / float(ramp_spec["w"]),
				h_span / float(ramp_spec["h"]),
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

	# 1. Starter Micro-Ring right around spawn (-6.0, 8.6)
	var starter_ids := ["penny_coin", "battery_pack", "sticky_note", "floppy_disk"]
	for i in range(14):
		var angle := (float(i) / 14.0) * TAU + rng.randf_range(-0.11, 0.11)
		var dist := rng.randf_range(0.62, 1.77)
		var pos := Vector2(SPAWN_XZ.x + cos(angle) * dist, SPAWN_XZ.y + sin(angle) * dist)
		if not _overlaps_wall(pos, 0.22) and not _overlaps_furniture_or_ramp(pos, 0.16):
			var prop := _spawn_one(starter_ids[i % starter_ids.size()], pos, rng.randf_range(0.0, TAU), 0.0)
			spawned.append(prop)
			occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.06))

	# 2. Hand-authored Clutter Vignettes, Tabletop Loot, Gate Barricades & Climax Landmarks
	# Format: [id, Vector2(x, z), yaw, surface_y]
	var fixed := [
		# --- Gate 1: Moving Box Barricade across Kitchenette doorway (x = 0, z = 4.3..7.7) ---
		["cardboard_box", Vector2(0.0, 4.75), 0.08, 0.0],
		["cardboard_box", Vector2(0.0, 5.58), -0.06, 0.0],
		["cardboard_box", Vector2(0.0, 6.42), 0.11, 0.0],
		["cardboard_box", Vector2(0.0, 7.25), -0.09, 0.0],

		# --- Gate 2: Living Alcove Archway Barricade (z = 0, x = -2.2..2.2) ---
		["microwave", Vector2(-1.55, 0.0), 0.05, 0.0],
		["boombox", Vector2(-0.52, 0.0), -0.08, 0.0],
		["boombox", Vector2(0.52, 0.0), 0.12, 0.0],
		["microwave", Vector2(1.55, 0.0), -0.06, 0.0],

		# --- Zone 1 Vignette A: Study Coffee Table TOP (surface_y: 0.42, via Ramp 1!) ---
		["penny_coin", Vector2(-6.36, 5.04), 0.2, 0.42],
		["sticky_note", Vector2(-6.10, 5.02), -0.15, 0.42],
		["floppy_disk", Vector2(-5.82, 5.02), 0.3, 0.42],
		["exposure_buck", Vector2(-5.54, 5.00), -0.2, 0.42],
		["soda_can", Vector2(-6.42, 4.62), 0.1, 0.42],
		["coffee_mug", Vector2(-5.56, 4.62), -0.4, 0.42],
		["playdebt_console", Vector2(-6.00, 4.66), 0.04, 0.42],

		# --- Zone 1 Vignette B: Ramp-lead trail & Coffee Table Floor Clutter ---
		["penny_coin", Vector2(-6.00, 7.50), 0.0, 0.0],
		["battery_pack", Vector2(-6.22, 7.15), 0.4, 0.0],
		["sticky_note", Vector2(-5.78, 7.15), -0.3, 0.0],
		["floppy_disk", Vector2(-6.00, 6.80), 0.15, 0.0],
		["pizza_box", Vector2(-4.25, 4.80), 0.18, 0.0],
		["pizza_box", Vector2(-4.25, 5.65), -0.22, 0.0],
		["sneaker", Vector2(-7.55, 5.15), 0.25, 0.0],
		["sneaker", Vector2(-7.55, 4.45), -0.15, 0.0],
		["textbook", Vector2(-7.60, 3.45), 0.1, 0.0],
		["textbook", Vector2(-7.05, 3.30), -0.3, 0.0],
		["vhs_tape", Vector2(-4.75, 3.70), 0.1, 0.0],
		["vhs_tape", Vector2(-4.40, 3.75), -0.12, 0.0],
		["vhs_tape", Vector2(-4.05, 3.70), 0.2, 0.0],
		["ramen_cup", Vector2(-4.65, 6.50), 0.0, 0.0],
		["soda_can", Vector2(-4.35, 6.72), 0.5, 0.0],
		["playdebt_console", Vector2(-8.35, 7.45), 0.3, 0.0],
		["keyboard_90s", Vector2(-8.40, 8.35), -0.1, 0.0],
		["pizza_box", Vector2(-8.35, 9.45), 0.25, 0.0],
		["textbook", Vector2(-3.40, 8.60), 0.4, 0.0],
		["sneaker", Vector2(-2.85, 9.40), -0.3, 0.0],
		["keyboard_90s", Vector2(-2.40, 3.60), 0.15, 0.0],

		# --- Zone 1 Vignette C: West Study Desk TOP (surface_y: 0.76) + Chair ---
		["crt_monitor", Vector2(-11.60, 6.20), PI * 0.5, 0.76],
		["keyboard_90s", Vector2(-11.14, 6.20), PI * 0.5, 0.76],
		["mouse_ball", Vector2(-11.16, 6.68), PI * 0.5, 0.76],
		["coffee_mug", Vector2(-11.20, 5.65), 0.4, 0.76],
		["sticky_note", Vector2(-11.54, 5.65), 0.2, 0.76],
		["stapler", Vector2(-11.52, 6.72), 0.1, 0.76],
		["office_chair", Vector2(-10.10, 6.20), -PI * 0.5, 0.0],

		# --- Zone 1 Vignette D: North Study Desk TOP (surface_y: 0.76) + Chair ---
		["crt_monitor", Vector2(-3.60, 0.65), 0.0, 0.76],
		["keyboard_90s", Vector2(-3.60, 1.11), 0.0, 0.76],
		["floppy_disk", Vector2(-4.16, 0.94), 0.3, 0.76],
		["rent_bill", Vector2(-3.04, 0.92), -0.2, 0.76],
		["office_chair", Vector2(-3.60, 2.05), PI, 0.0],

		# --- Zone 2 Vignette A: Kitchen Counters TOP (surface_y: 0.86) ---
		["microwave", Vector2(11.40, 2.85), -PI * 0.5, 0.86],
		["ramen_cup", Vector2(11.35, 3.65), 0.2, 0.86],
		["coffee_mug", Vector2(11.35, 4.15), -0.3, 0.86],
		["pizza_box", Vector2(11.40, 8.10), 0.1, 0.86],
		["soda_can", Vector2(11.35, 8.85), 0.0, 0.86],
		["soda_can", Vector2(11.35, 9.25), 0.4, 0.86],

		# --- Zone 2 Vignette B: Kitchenette Low Island TOP (surface_y: 0.42, via Ramp 2!) ---
		["pizza_box", Vector2(5.30, 3.16), 0.12, 0.42],
		["ramen_cup", Vector2(5.86, 3.36), 0.0, 0.42],
		["soda_can", Vector2(6.08, 3.04), 0.2, 0.42],
		["rent_bill", Vector2(5.68, 2.94), -0.25, 0.42],

		# --- Zone 2 Vignette C: Breakfast Dining Table TOP (surface_y: 0.72) + Chairs & Appliances ---
		["pizza_box", Vector2(6.00, 9.20), 0.15, 0.72],
		["soda_can", Vector2(5.60, 8.84), 0.0, 0.72],
		["coffee_mug", Vector2(6.38, 9.54), -0.4, 0.72],
		["office_chair", Vector2(4.45, 9.20), PI * 0.5, 0.0],
		["office_chair", Vector2(7.55, 9.20), -PI * 0.5, 0.0],
		["water_cooler", Vector2(1.85, 1.65), 0.4, 0.0],
		["microwave", Vector2(9.60, 6.00), -PI * 0.5, 0.0],
		["boombox", Vector2(8.40, 1.75), -0.2, 0.0],
		["crt_monitor", Vector2(2.60, 10.20), 0.6, 0.0],
		["arcade_cabinet", Vector2(10.60, 10.80), -PI * 0.5, 0.0],

		# --- Zone 3 Vignette A: Living Room Coffee Table TOP (surface_y: 0.42, via Ramp 3!) ---
		["playdebt_console", Vector2(0.0, -6.40), 0.0, 0.42],
		["vhs_tape", Vector2(-0.46, -6.30), 0.2, 0.42],
		["soda_can", Vector2(0.48, -6.26), 0.0, 0.42],
		["trial_cd", Vector2(0.42, -6.62), -0.3, 0.42],

		# --- Zone 3 Vignette B: NW Gaming Desk TOP (surface_y: 0.76) ---
		["crt_monitor", Vector2(-9.80, -1.60), 0.0, 0.76],
		["keyboard_90s", Vector2(-9.80, -1.14), 0.0, 0.76],
		["soda_can", Vector2(-10.35, -1.35), 0.2, 0.76],

		# --- Zone 3 Vignette C: Entertainment Wall & Climax Furniture ---
		["crt_tv", Vector2(0.0, -10.4), 0.0, 0.0],
		["nightstand", Vector2(-2.6, -10.5), 0.0, 0.0],
		["nightstand", Vector2(2.6, -10.5), 0.0, 0.0],
		["futon_bed", Vector2(-8.2, -8.4), 0.0, 0.0],
		["futon_bed", Vector2(8.2, -8.4), 0.0, 0.0],
		["crt_tv", Vector2(-10.2, -3.4), PI * 0.5, 0.0],
		["water_cooler", Vector2(-10.4, -5.4), PI * 0.5, 0.0],
		["vending_machine", Vector2(10.2, -3.2), -PI * 0.5, 0.0],
		["arcade_cabinet", Vector2(10.2, -5.6), -PI * 0.5, 0.0],
		["nightstand", Vector2(6.4, -1.8), 0.0, 0.0],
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

	# 3. Purposeful Zone-Scoped Clusters (strictly clear of walls, furniture & ramps!)
	var zones := [
		[Vector4(-10.0, -1.2, 2.2, 10.8), [
			["penny_coin", 8], ["battery_pack", 7], ["sticky_note", 7], ["floppy_disk", 7],
			["exposure_buck", 7], ["trial_cd", 6], ["mouse_ball", 5], ["coffee_mug", 5],
			["stapler", 4], ["soda_can", 5], ["ramen_cup", 5], ["rent_bill", 5],
			["vhs_tape", 4], ["sneaker", 2], ["textbook", 2],
		]],
		[Vector4(1.4, 9.8, 1.8, 10.8), [
			["soda_can", 5], ["ramen_cup", 5], ["rent_bill", 4], ["pizza_box", 4],
			["cardboard_box", 4], ["crt_monitor", 3], ["microwave", 2], ["boombox", 2],
		]],
		[Vector4(-10.2, 9.4, -10.4, -2.0), [
			["vhs_tape", 4], ["pizza_box", 3], ["cardboard_box", 3], ["crt_monitor", 3],
			["boombox", 3], ["office_chair", 3], ["water_cooler", 2], ["crt_tv", 2], ["nightstand", 2],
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
