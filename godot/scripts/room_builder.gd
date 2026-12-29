class_name RoomBuilder
extends Node3D
## Builds the 28m x 28m Warm Golden-Hour L-Loft Studio Apartment '95
## (South Hardwood Living Lounge, NE Galley Kitchenette & Butcher-Block Island,
## NW Carpeted Bedroom Loft & 138cm College Loft Bed) synced 1:1 with Sprint 7
## (v10: Grand Strategic Worlds) Map 1 (12->78 cm Quota, 118 cm S-Rank, 155s / 02:35)
## in docs/maps.js:
## - Base honey-oak hardwood floor (floor_hardwood_studio.png), NE Galley Kitchen
##   linoleum patch (floor_kitchen_90s.png), NW Bedroom Loft carpet patch
##   (room_carpet_90s.png), and 2 retro bordered area rugs (rug_90s_accent.png).
## - 4 interior partition walls forming the L-loft flow (Gate 1 NE Kitchen, Gate 2 NW Bedroom).
## - 6 glowing golden-hour backlit framed windows (0xffc88a) + 4 retro posters + warm
##   sunset lighting (hemiSky 0xffe9cc, dirColor 0xffd29e, skyColor 0x2b1d28, fog 18..54).
## - 31 apartment furniture set-pieces with true over-and-under tabletop colliders,
##   rollable_furniture & shakable metadata, shelf_host flags, and storefront_arch
##   open-portal support.
## - 17 apartment climbs & wide wooden yardstick sky-bridges (skateboard, book_steps,
##   ruler, ironing_board).
## - 1 patrolling Landlord Robo-Vac hazard in the NE Kitchenette fast lane
##   (speed 1.38, rollable_size 0.74, growth_volume 0.016).
## - Starter micro-ring around (-10.5, 11.4), 203 fixed props (incl. shelf_host &
##   under_host stashes), and 7 Sprint 7 zoneSpawns sub-bounds.

const ROOM_HALF := 14.0
const WALL_HEIGHT := 4.8
const SPAWN_XZ := Vector2(-10.5, 11.4)
const RUG_ACCENT_TEX := "res://assets/textures/rug_90s_accent.png"
const SHAKABLE_FURNITURE := [
	"study_desk",
	"bookshelf",
	"kitchen_counter",
	"kitchen_island",
	"display_pyramid",
	"dining_table",
	"tv_stand",
	"coffee_table",
	"file_cabinet",
	"vhs_shelf",
	"loft_bed",
	"conference_table",
	"mall_arch_kiosk",
	"drafting_table",
	"mall_balcony",
	"mall_planter",
]
const PATROL_HAZARDS := [
	{
		"id": "patrol_hazard",
		"name": "Landlord Robo-Vac",
		"waypoints": [
			Vector2(5.0, 1.2),
			Vector2(7.8, 1.2),
			Vector2(7.8, -2.6),
			Vector2(5.0, -2.6),
		],
		"speed": 1.38,
		"collider_radius": 0.34,
		"rollable_size": 0.74,
		"growth_volume": 0.016,
		"quip": "SECURITY DEPOSIT VIOLATION DETECTED!",
	},
]

var props_root: Node3D = null
var hazards_root: Node3D = null

var _wall_footprints: Array[Dictionary] = []
var _furniture_footprints: Array[Dictionary] = []
var _shelf_hosts: Array[Dictionary] = []
var _ramp_footprints: Array[Dictionary] = []
var _active_hazards: Array[Dictionary] = []


func _process(delta: float) -> void:
	for h in _active_hazards:
		var node: Node3D = h.get("node", null) as Node3D
		if node == null or not is_instance_valid(node) or bool(node.get_meta("attached", false)):
			continue
		var wps: Array = h["waypoints"]
		if wps.size() < 2:
			continue
		var wp_idx: int = int(h["wp_idx"])
		var target_wp: Vector2 = wps[wp_idx]
		var dx := target_wp.x - node.position.x
		var dz := target_wp.y - node.position.z
		var dist := sqrt(dx * dx + dz * dz)
		var step := float(h["speed"]) * delta
		if dist <= maxf(0.06, step):
			node.position.x = target_wp.x
			node.position.z = target_wp.y
			h["wp_idx"] = (wp_idx + 1) % wps.size()
		else:
			node.position.x += (dx / dist) * step
			node.position.z += (dz / dist) * step
			node.rotation.y = atan2(dx, dz)


func build_room_shell() -> void:
	_wall_footprints.clear()
	_furniture_footprints.clear()
	_shelf_hosts.clear()
	_ramp_footprints.clear()
	_active_hazards.clear()

	# 1. Base South Lounge honey-oak hardwood floor + NE Kitchen & NW Bedroom patches
	var floor_body := StaticBody3D.new()
	floor_body.name = "ApartmentFloor"
	floor_body.collision_layer = 1
	floor_body.collision_mask = 0

	var floor_mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(ROOM_HALF * 2.0, ROOM_HALF * 2.0)
	floor_mesh.mesh = plane
	floor_mesh.material_override = PropCatalog.make_named_env_material(
		"hardwood_floor",
		Vector2(8.0, 8.0)
	)
	floor_body.add_child(floor_mesh)

	# NE Galley Kitchenette linoleum tile floor patch
	var kitchen_mesh := MeshInstance3D.new()
	var kplane := PlaneMesh.new()
	kplane.size = Vector2(10.4, 16.9)
	kitchen_mesh.mesh = kplane
	kitchen_mesh.position = Vector3(8.75, 0.008, -5.5)
	kitchen_mesh.material_override = PropCatalog.make_named_env_material(
		"kitchen_floor",
		Vector2(5.0, 8.0)
	)
	floor_body.add_child(kitchen_mesh)

	# NW Bedroom Loft carpet floor patch
	var bedroom_mesh := MeshInstance3D.new()
	var bplane := PlaneMesh.new()
	bplane.size = Vector2(17.4, 16.9)
	bedroom_mesh.mesh = bplane
	bedroom_mesh.position = Vector3(-5.25, 0.008, -5.5)
	bedroom_mesh.material_override = PropCatalog.make_named_env_material(
		"carpet",
		Vector2(6.0, 6.0)
	)
	floor_body.add_child(bedroom_mesh)

	# 2 Cozy retro bordered area rugs (South Living Lounge & NW Bedroom Loft)
	var rug_defs := [
		{"x": -2.0, "z": 8.4, "w": 8.4, "d": 5.2, "tex": RUG_ACCENT_TEX},
		{"x": -4.5, "z": -8.2, "w": 7.4, "d": 5.4, "tex": RUG_ACCENT_TEX},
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

	# 2. Outer Perimeter Walls (28m x 28m, 4.8m tall)
	var wall_mat := PropCatalog.make_named_env_material(
		"wallpaper",
		Vector2(7.0, 1.0)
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

	# 3. L-Loft Interior Partitions (4 walls: z = 3.0 Lounge/North divider + x = 3.5 Kitchen/Bedroom divider)
	var partitions := [
		[Vector3(-3.75, 1.8, 3.0), Vector3(20.5, 3.6, 0.42)],
		[Vector3(12.25, 1.8, 3.0), Vector3(3.5, 3.6, 0.42)],
		[Vector3(3.5, 1.8, -10.75), Vector3(0.42, 3.6, 6.5)],
		[Vector3(3.5, 1.8, -0.355), Vector3(0.42, 3.6, 6.29)],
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

	# 4. Studio '95 Architectural Furniture Set-Pieces (31 apartment pieces) & Climbs/Sky-Bridges (17)
	var furniture_root := Node3D.new()
	furniture_root.name = "FurnitureContainer"
	add_child(furniture_root)

	var furniture_defs := [
		{"type": "coffee_table", "x": -2.0, "z": 8.4, "yaw": 0.0},
		{"type": "tv_stand", "x": -2.0, "z": 5.2, "yaw": 0.0},
		{"type": "study_desk", "x": -5.4, "z": 8.4, "yaw": PI * 0.5},
		{"type": "study_desk", "x": -8.6, "z": 8.4, "yaw": PI * 0.5},
		{"type": "study_desk", "x": 1.4, "z": 8.4, "yaw": -PI * 0.5},
		{"type": "study_desk", "x": 4.6, "z": 8.4, "yaw": -PI * 0.5},
		{"type": "coffee_table", "x": 10.6, "z": 8.6, "yaw": 0.0},
		{"type": "couch_sofa", "x": -2.0, "z": 13.0, "yaw": PI},
		{"type": "couch_sofa", "x": 10.6, "z": 13.0, "yaw": PI},
		{"type": "bookshelf", "x": -13.55, "z": 7.4, "yaw": PI * 0.5},
		{"type": "bookshelf", "x": 13.55, "z": 8.6, "yaw": -PI * 0.5},
		{"type": "floor_lamp", "x": -13.2, "z": 13.2, "yaw": 0.0},
		{"type": "floor_lamp", "x": 13.2, "z": 13.2, "yaw": 0.0},
		{"type": "potted_plant", "x": 5.8, "z": 3.9, "yaw": 0.0},
		{"type": "potted_plant", "x": 11.2, "z": 3.9, "yaw": 0.0},
		{"type": "kitchen_island", "x": 10.0, "z": -4.4, "yaw": 0.0},
		{"type": "kitchen_counter", "x": 13.2, "z": -4.4, "yaw": -PI * 0.5},
		{"type": "dining_table", "x": 10.0, "z": -8.2, "yaw": 0.0},
		{"type": "kitchen_counter", "x": 10.0, "z": -13.2, "yaw": 0.0},
		{"type": "bookshelf", "x": 4.15, "z": 0.4, "yaw": PI * 0.5},
		{"type": "potted_plant", "x": 13.1, "z": 1.6, "yaw": 0.0},
		{"type": "floor_lamp", "x": 13.2, "z": -13.2, "yaw": 0.0},
		{"type": "loft_bed", "x": -9.8, "z": -8.0, "yaw": 0.0},
		{"type": "study_desk", "x": -9.8, "z": -4.4, "yaw": 0.0},
		{"type": "study_desk", "x": -9.8, "z": -0.6, "yaw": 0.0},
		{"type": "coffee_table", "x": -2.4, "z": -8.0, "yaw": 0.0},
		{"type": "tv_stand", "x": -2.4, "z": -11.2, "yaw": 0.0},
		{"type": "bookshelf", "x": -13.55, "z": -7.6, "yaw": PI * 0.5},
		{"type": "bookshelf", "x": -5.6, "z": -13.55, "yaw": 0.0},
		{"type": "floor_lamp", "x": -13.2, "z": -13.2, "yaw": 0.0},
		{"type": "potted_plant", "x": 2.5, "z": -2.4, "yaw": 0.0},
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
		{"x": -2.0, "z": 9.535, "w": 1.0, "d": 1.45, "low_y": 0.0, "high_y": 0.42, "dir": "-z", "is_bridge": false, "visual": "skateboard"},
		{"x": -2.0, "z": 6.745, "w": 1.15, "d": 2.49, "low_y": 0.42, "high_y": 0.56, "dir": "-z", "is_bridge": false, "visual": "book_steps"},
		{"x": -3.84, "z": 8.4, "w": 2.28, "d": 0.8, "low_y": 0.42, "high_y": 0.76, "dir": "-x", "is_bridge": false, "visual": "book_steps"},
		{"x": -7.0, "z": 8.4, "w": 2.36, "d": 1.3, "low_y": 0.76, "high_y": 0.76, "dir": "-x", "is_bridge": true, "visual": "ruler"},
		{"x": -0.16, "z": 8.4, "w": 2.28, "d": 0.8, "low_y": 0.42, "high_y": 0.76, "dir": "+x", "is_bridge": false, "visual": "book_steps"},
		{"x": 3.0, "z": 8.4, "w": 2.36, "d": 1.3, "low_y": 0.76, "high_y": 0.76, "dir": "+x", "is_bridge": true, "visual": "ruler"},
		{"x": 10.6, "z": 7.465, "w": 1.0, "d": 1.45, "low_y": 0.0, "high_y": 0.42, "dir": "+z", "is_bridge": false, "visual": "skateboard"},
		{"x": 10.0, "z": -2.35, "w": 1.15, "d": 2.75, "low_y": 0.0, "high_y": 0.86, "dir": "-z", "is_bridge": false, "visual": "ironing_board"},
		{"x": 11.81, "z": -4.4, "w": 1.92, "d": 1.25, "low_y": 0.86, "high_y": 0.86, "dir": "+x", "is_bridge": true, "visual": "ruler"},
		{"x": 11.805, "z": -8.2, "w": 2.35, "d": 1.1, "low_y": 0.0, "high_y": 0.72, "dir": "-x", "is_bridge": false, "visual": "book_steps"},
		{"x": 10.0, "z": -6.3225, "w": 1.15, "d": 2.495, "low_y": 0.72, "high_y": 0.86, "dir": "+z", "is_bridge": false, "visual": "book_steps"},
		{"x": 10.0, "z": -10.8, "w": 1.15, "d": 3.94, "low_y": 0.72, "high_y": 0.86, "dir": "-z", "is_bridge": false, "visual": "book_steps"},
		{"x": -7.775, "z": -0.6, "w": 2.45, "d": 0.82, "low_y": 0.0, "high_y": 0.76, "dir": "-x", "is_bridge": false, "visual": "ironing_board"},
		{"x": -9.8, "z": -2.5, "w": 1.3, "d": 2.96, "low_y": 0.76, "high_y": 0.76, "dir": "-z", "is_bridge": true, "visual": "ruler"},
		{"x": -9.8, "z": -6.085, "w": 1.15, "d": 2.53, "low_y": 0.76, "high_y": 1.38, "dir": "-z", "is_bridge": false, "visual": "ironing_board"},
		{"x": -2.4, "z": -6.865, "w": 1.0, "d": 1.45, "low_y": 0.0, "high_y": 0.42, "dir": "-z", "is_bridge": false, "visual": "skateboard"},
		{"x": -2.4, "z": -9.655, "w": 1.15, "d": 2.49, "low_y": 0.42, "high_y": 0.56, "dir": "-z", "is_bridge": false, "visual": "book_steps"},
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
			bool(r.get("is_bridge", false)),
			str(r.get("visual", ""))
		)

	# 5. Glowing Backlit Framed Golden-Hour Windows (6 synced with Studio '95 in docs/maps.js)
	var window_tint := Color.html("#ffc88a") # 0xffc88a warm golden-hour sunset glow
	var window_defs := [
		{"pos": Vector3(-5.0, 2.55, -13.92), "ry": 0.0, "size": Vector2(3.4, 2.0), "tint": window_tint},
		{"pos": Vector3(8.5, 2.55, -13.92), "ry": 0.0, "size": Vector2(3.2, 2.0), "tint": window_tint},
		{"pos": Vector3(-13.92, 2.55, -2.5), "ry": PI * 0.5, "size": Vector2(3.0, 2.0), "tint": window_tint},
		{"pos": Vector3(13.92, 2.55, -6.5), "ry": -PI * 0.5, "size": Vector2(3.0, 2.0), "tint": window_tint},
		{"pos": Vector3(-6.0, 2.55, 13.92), "ry": PI, "size": Vector2(3.4, 2.0), "tint": window_tint},
		{"pos": Vector3(6.0, 2.55, 13.92), "ry": PI, "size": Vector2(3.2, 2.0), "tint": window_tint},
	]
	for win in window_defs:
		_add_backlit_window(win["pos"], float(win["ry"]), win["size"], win["tint"])

	# 6. Wall Posters & Warm Golden-Hour Sunset Lighting (hemiSky 0xffe9cc, dirColor 0xffd29e, skyColor 0x2b1d28, fog 18..54)
	_add_wall_poster(Vector3(-10.4, 2.5, -13.92), 0.0, "res://assets/textures/prop_vhs_sleeve_90s.png", Vector2(2.3, 2.4))
	_add_wall_poster(Vector3(1.2, 2.5, -13.92), 0.0, "res://assets/textures/prop_final_notice_90s.png", Vector2(2.3, 2.4))
	_add_wall_poster(Vector3(-13.92, 2.4, 7.8), PI * 0.5, "res://assets/textures/prop_soda_can_90s.png", Vector2(2.4, 2.2))
	_add_wall_poster(Vector3(13.92, 2.4, 7.8), -PI * 0.5, "res://assets/textures/prop_pizza_box_90s.png", Vector2(2.4, 2.2))

	var env_node := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color.html("#2b1d28") # skyColor 0x2b1d28
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color.html("#ffe9cc") # hemiSky 0xffe9cc
	env.ambient_light_energy = 0.88
	env.fog_enabled = true
	env.fog_mode = Environment.FOG_MODE_DEPTH
	env.fog_light_color = Color.html("#33222d") # fogColor 0x33222d
	env.fog_depth_begin = 18.0
	env.fog_depth_end = 54.0
	env.fog_density = 0.32
	env_node.environment = env
	add_child(env_node)

	var sun := DirectionalLight3D.new()
	sun.name = "ApartmentLight"
	sun.light_color = Color.html("#ffd29e") # dirColor 0xffd29e
	sun.light_energy = 1.45
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 44.0
	sun.rotation_degrees = Vector3(-52.0, 34.0, 0.0)
	add_child(sun)

	# 7. Patrolling Hazards Container (Landlord Robo-Vac synced with Studio '95)
	hazards_root = Node3D.new()
	hazards_root.name = "HazardsContainer"
	add_child(hazards_root)
	_build_patrol_hazards()

	props_root = Node3D.new()
	props_root.name = "PropsContainer"
	add_child(props_root)


func _build_patrol_hazards() -> void:
	if hazards_root == null:
		return
	for child in hazards_root.get_children():
		child.queue_free()
	_active_hazards.clear()

	for hdef in PATROL_HAZARDS:
		var hid := str(hdef.get("id", "patrol_hazard"))
		var wps: Array = hdef.get("waypoints", [])
		var start_wp: Vector2 = wps[0] if not wps.is_empty() else Vector2.ZERO
		var hnode := Node3D.new()
		hnode.name = "PatrolHazard_" + str(hdef.get("name", hid)).replace(" ", "_")
		hnode.position = Vector3(start_wp.x, 0.20, start_wp.y)
		hnode.set_meta("hazard_id", hid)
		hnode.set_meta("hazard_name", str(hdef.get("name", "Patrol Bot")))
		hnode.set_meta("waypoints", wps)
		hnode.set_meta("speed", float(hdef.get("speed", 1.38)))
		hnode.set_meta("collider_radius", float(hdef.get("collider_radius", 0.34)))
		hnode.set_meta("rollable_size", float(hdef.get("rollable_size", 0.74)))
		hnode.set_meta("growth_volume", float(hdef.get("growth_volume", 0.016)))
		hnode.set_meta("quip", str(hdef.get("quip", "")))
		hnode.set_meta("attached", false)
		hnode.add_to_group("patrol_hazards")

		var scene := PropCatalog.get_hazard_scene(hid)
		if scene != null:
			var mesh_root := scene.instantiate() as Node3D
			if mesh_root != null:
				hnode.add_child(mesh_root)
				_apply_material_recursive(mesh_root, PropCatalog.get_hazard_material(hid))

		hazards_root.add_child(hnode)
		_active_hazards.append({
			"node": hnode,
			"waypoints": wps,
			"wp_idx": 1 if wps.size() > 1 else 0,
			"speed": float(hdef.get("speed", 1.38)),
			"collider_radius": float(hdef.get("collider_radius", 0.34)),
			"rollable_size": float(hdef.get("rollable_size", 0.74)),
			"growth_volume": float(hdef.get("growth_volume", 0.016)),
		})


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
	frame_mat.roughness = 0.85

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

	# Support open storefront_arch portals (twin outer pillars + overhead lintel),
	# multi-tier stepped colliders (display_pyramid), true Over-and-Under raised
	# tabletop colliders (under_clearance > 0), or full-height solid box colliders
	var uc := float(spec.get("under_clearance", 0.0))
	var is_shelf_host := bool(spec.get("shelf_host", false))
	var climbable := bool(spec.get("climbable", false))
	var rollable_size := float(spec.get("rollable_size", 0.0))
	var growth_vol := float(spec.get("growth_volume", 0.12))
	var stepped_tiers: Array = spec.get("stepped_tiers", [])

	if furn_id == "storefront_arch" and uc > 0.0:
		# Wide open shop portal: twin 0.40m outer side pillars + overhead marquee lintel
		var pillar_w := 0.40
		var pillar_offset_x := w * 0.5 - pillar_w * 0.5
		for side in [-1.0, 1.0]:
			var p_col := CollisionShape3D.new()
			var p_box := BoxShape3D.new()
			p_box.size = Vector3(pillar_w, h, d)
			p_col.shape = p_box
			p_col.position = Vector3(side * pillar_offset_x, 0.0, 0.0)
			body.add_child(p_col)
		var lintel_col := CollisionShape3D.new()
		var lintel_box := BoxShape3D.new()
		lintel_box.size = Vector3(w, maxf(0.12, h - uc), d)
		lintel_col.shape = lintel_box
		lintel_col.position = Vector3(0.0, (uc + h) * 0.5 - h * 0.5, 0.0)
		body.add_child(lintel_col)
	elif not stepped_tiers.is_empty():
		var prev_h := 0.0
		for tier in stepped_tiers:
			var tier_h := float(tier["h"])
			var slab_h := maxf(0.02, tier_h - prev_h)
			var t_col := CollisionShape3D.new()
			var t_box := BoxShape3D.new()
			t_box.size = Vector3(float(tier["half_w"]) * 2.0, slab_h, float(tier["half_d"]) * 2.0)
			t_col.shape = t_box
			t_col.position = Vector3(0.0, (prev_h + tier_h) * 0.5 - h * 0.5, 0.0)
			body.add_child(t_col)
			prev_h = tier_h
	elif uc > 0.0:
		# Raise BoxShape3D tabletop so its bottom sits cleanly at world Y = under_clearance
		# and its top sits flush at world Y = h — small Katamari rolls FREELY underneath!
		var col := CollisionShape3D.new()
		var box := BoxShape3D.new()
		box.size = Vector3(w, maxf(0.08, h - uc), d)
		col.shape = box
		col.position = Vector3(0.0, (uc + h) * 0.5 - h * 0.5, 0.0)
		body.add_child(col)
	else:
		var col := CollisionShape3D.new()
		var box := BoxShape3D.new()
		box.size = Vector3(w, h, d)
		col.shape = box
		body.add_child(col)

	var swap_xz := absf(sin(yaw)) > 0.5
	var world_half_w := (d if swap_xz else w) * 0.5
	var world_half_d := (w if swap_xz else d) * 0.5

	# Store Sprint 6 Over-and-Under, rollable, climbable, shelf_host & spatial metadata
	body.set_meta("under_clearance", uc)
	body.set_meta("shelf_host", is_shelf_host)
	body.set_meta("climbable", climbable)
	body.set_meta("rollable_size", rollable_size)
	body.set_meta("growth_volume", growth_vol)
	body.set_meta("attached", false)
	body.set_meta("half_w", w * 0.5)
	body.set_meta("half_d", d * 0.5)
	body.set_meta("world_half_w", world_half_w)
	body.set_meta("world_half_d", world_half_d)
	body.set_meta("furn_type", furn_id)
	body.set_meta("furn_name", str(spec["name"]))
	body.set_meta("furniture_type", furn_id)
	body.set_meta("furniture_name", str(spec["name"]))
	body.set_meta("top_y", h)
	body.set_meta("yaw", yaw)
	body.set_meta("base_pos", body.position)
	if mesh_root != null:
		body.set_meta("mesh_root", mesh_root)
	if uc > 0.0 and uc < 1.8 and furn_id != "storefront_arch":
		body.add_to_group("under_clearance_furniture")
	if rollable_size > 0.0 or climbable:
		body.add_to_group("rollable_furniture")

	# Tag shakable furniture StaticBody3Ds so KatamariBall can rattle, drop tabletop/shelf loot & flush under_host!
	if furn_id in SHAKABLE_FURNITURE or uc > 0.0 or is_shelf_host:
		body.set_meta("shakable", true)
		body.set_meta("shake_cooldown_until", 0.0)

	parent.add_child(body)

	_furniture_footprints.append({
		"x": x,
		"z": z,
		"half_w": world_half_w,
		"half_d": world_half_d,
	})
	if is_shelf_host:
		_shelf_hosts.append({
			"x": x,
			"z": z,
			"half_w": w * 0.5,
			"half_d": d * 0.5,
			"cos_y": cos(yaw),
			"sin_y": sin(yaw),
		})


func _add_sky_bridge(
	parent: Node3D,
	x: float,
	z: float,
	w: float,
	d: float,
	deck_y: float,
	visual: String = "ruler"
) -> void:
	# Horizontal wooden yardstick sky-bridge (PropCatalog.CLIMBS["ruler"]) with top flush at y = deck_y
	var visual_key := visual if (visual != "" and PropCatalog.CLIMBS.has(visual)) else "ruler"
	var climb_spec: Dictionary = PropCatalog.CLIMBS[visual_key]
	var base_w := float(climb_spec.get("base_w", 1.30))
	var base_h := float(climb_spec.get("base_h", 0.06))
	var base_d := float(climb_spec.get("base_d", 0.68))

	var along_x := w >= d
	var yaw := 0.0 if along_x else PI * 0.5
	var long_span := w if along_x else d
	var short_span := d if along_x else w

	var body := StaticBody3D.new()
	body.name = "SkyBridge_" + visual_key
	body.collision_layer = 1
	body.collision_mask = 0
	body.position = Vector3(x, deck_y - base_h * 0.5, z)
	body.rotation.y = yaw
	body.set_meta("is_climb_surface", true)
	body.set_meta("is_bridge", true)
	body.set_meta("climb_center", Vector2(x, z))
	body.set_meta("climb_along_x", along_x)
	body.set_meta("climb_half_lat", short_span * 0.5)

	var scene := PropCatalog.get_climb_scene(visual_key)
	if scene != null:
		var mesh_root := scene.instantiate() as Node3D
		if mesh_root != null:
			mesh_root.scale = Vector3(long_span / base_w, 1.0, short_span / base_d)
			body.add_child(mesh_root)
			_apply_material_recursive(mesh_root, PropCatalog.get_climb_material(visual_key))
	else:
		var plank_mesh := MeshInstance3D.new()
		var pbox := BoxMesh.new()
		pbox.size = Vector3(long_span, base_h, short_span)
		plank_mesh.mesh = pbox
		plank_mesh.material_override = PropCatalog.get_climb_material(visual_key)
		plank_mesh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		body.add_child(plank_mesh)

	var col := CollisionShape3D.new()
	var bshape := BoxShape3D.new()
	bshape.size = Vector3(long_span, base_h, short_span)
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
	is_bridge: bool = false,
	visual: String = ""
) -> void:
	if is_bridge or absf(high_y - low_y) < 0.02:
		_add_sky_bridge(parent, x, z, w, d, low_y, visual if visual != "" else "ruler")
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
	var visual_key := visual if (visual != "" and PropCatalog.CLIMBS.has(visual)) else "book_steps"
	var climb_spec: Dictionary = PropCatalog.CLIMBS[visual_key]
	var base_w := float(climb_spec.get("base_w", 0.96))
	var base_h := float(climb_spec.get("base_h", 0.42))
	var base_d := float(climb_spec.get("base_d", 1.26))

	var body := StaticBody3D.new()
	body.name = "NaturalClimb_" + visual_key
	body.collision_layer = 1
	body.collision_mask = 0
	body.position = Vector3(x, (low_y + high_y) * 0.5, z)
	body.rotation.y = yaw
	body.set_meta("is_climb_surface", true)
	body.set_meta("is_bridge", false)
	body.set_meta("climb_center", Vector2(x, z))
	body.set_meta("climb_along_x", swap_xz)
	body.set_meta("climb_half_lat", local_w * 0.5)

	var scene := PropCatalog.get_climb_scene(visual_key)
	if scene != null:
		var mesh_root := scene.instantiate() as Node3D
		if mesh_root != null:
			# Scale sculpted natural climb GLB cleanly to match footprint & elevation span
			mesh_root.scale = Vector3(
				local_w / base_w,
				h_span / base_h,
				local_d / base_d
			)
			body.add_child(mesh_root)
			_apply_material_recursive(mesh_root, PropCatalog.get_climb_material(visual_key))
	else:
		var ramp_spec: Dictionary = PropCatalog.FURNITURE["ramp_wedge"]
		var fallback_scene := PropCatalog.get_furniture_scene("ramp_wedge")
		if fallback_scene != null:
			var fallback_root := fallback_scene.instantiate() as Node3D
			if fallback_root != null:
				fallback_root.scale = Vector3(
					local_w / float(ramp_spec["w"]),
					h_span / float(ramp_spec["h"]),
					local_d / float(ramp_spec["d"])
				)
				body.add_child(fallback_root)
				_apply_material_recursive(fallback_root, PropCatalog.get_furniture_material("ramp_wedge"))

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
	_build_patrol_hazards()

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var spawned: Array[PickupProp] = []
	var occupied: Array[Vector3] = [Vector3(SPAWN_XZ.x, SPAWN_XZ.y, 0.56)]

	# 1. Starter Micro-Ring right around Studio '95 spawn (-10.5, 11.4) — strictly apartment micro-props!
	var starter_ids := ["penny_coin", "battery_pack", "cassette_tape", "tamagotchi"]
	for i in range(14):
		var angle := (float(i) / 14.0) * TAU + rng.randf_range(-0.11, 0.11)
		var dist := rng.randf_range(0.62, 1.77)
		var pos := Vector2(SPAWN_XZ.x + cos(angle) * dist, SPAWN_XZ.y + sin(angle) * dist)
		if not _overlaps_wall(pos, 0.22) and not _overlaps_furniture_or_ramp(pos, 0.16):
			var prop := _spawn_one(starter_ids[i % starter_ids.size()], pos, rng.randf_range(0.0, TAU), 0.0, false, false)
			spawned.append(prop)
			occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.06))

	# 2. Hand-authored Studio '95 Clutter Vignettes, Tabletop/Shelf-Hosted Loot,
	#    Secret Under-Furniture Stashes & Gate Barricades (203 synced 1:1 with Sprint 7 docs/maps.js)
	# Format: [id, Vector2(x, z), yaw, surface_y, under_host, shelf_host]
	var fixed := [
		["pizza_box", Vector2(7.3, 3.0), 0.06, 0.0, false, false],
		["trash_bin", Vector2(8.15, 3.0), -0.08, 0.0, false, false],
		["trash_bin", Vector2(8.85, 3.0), 0.11, 0.0, false, false],
		["pizza_box", Vector2(9.7, 3.0), -0.05, 0.0, false, false],
		["crt_monitor", Vector2(3.5, -6.75), 0.08, 0.0, false, false],
		["cardboard_box", Vector2(3.5, -5.85), -0.06, 0.0, false, false],
		["cardboard_box", Vector2(3.5, -4.95), 0.1, 0.0, false, false],
		["crt_monitor", Vector2(3.5, -4.05), -0.09, 0.0, false, false],
		["penny_coin", Vector2(-2.45, 8.6), 0.2, 0.42, false, false],
		["tamagotchi", Vector2(-2.15, 8.6), -0.15, 0.42, false, false],
		["cassette_tape", Vector2(-1.85, 8.6), 0.3, 0.42, false, false],
		["battery_pack", Vector2(-1.55, 8.6), -0.2, 0.42, false, false],
		["soda_can", Vector2(-2.42, 8.22), 0.1, 0.42, false, false],
		["donut_box", Vector2(-2.0, 8.24), 0.05, 0.42, false, false],
		["coffee_mug", Vector2(-1.58, 8.22), -0.3, 0.42, false, false],
		["game_cartridge", Vector2(-2.42, 5.2), 0.2, 0.56, false, false],
		["playdebt_console", Vector2(-2.0, 5.2), 0.0, 0.56, false, false],
		["vhs_tape", Vector2(-1.58, 5.2), 0.1, 0.56, false, false],
		["floppy_disk", Vector2(-5.58, 7.84), 0.1, 0.76, false, false],
		["mouse_ball", Vector2(-5.22, 7.84), -0.2, 0.76, false, false],
		["coffee_mug", Vector2(-5.58, 8.22), 0.3, 0.76, false, false],
		["trial_cd", Vector2(-5.22, 8.22), 0.0, 0.76, false, false],
		["keyboard_90s", Vector2(-5.4, 8.62), PI * 0.5, 0.76, false, false],
		["desk_lamp", Vector2(-5.4, 8.98), 0.2, 0.76, false, false],
		["tamagotchi", Vector2(-8.78, 7.84), 0.1, 0.76, false, false],
		["game_cartridge", Vector2(-8.42, 7.84), -0.15, 0.76, false, false],
		["soda_can", Vector2(-8.78, 8.22), 0.0, 0.76, false, false],
		["ramen_cup", Vector2(-8.42, 8.22), 0.2, 0.76, false, false],
		["lava_lamp", Vector2(-8.74, 8.62), 0.1, 0.76, false, false],
		["playdebt_console", Vector2(-8.48, 8.96), -0.2, 0.76, false, false],
		["battery_pack", Vector2(1.22, 7.84), 0.1, 0.76, false, false],
		["cassette_tape", Vector2(1.58, 7.84), -0.2, 0.76, false, false],
		["coffee_mug", Vector2(1.22, 8.22), 0.4, 0.76, false, false],
		["soda_can", Vector2(1.58, 8.22), 0.0, 0.76, false, false],
		["donut_box", Vector2(1.4, 8.6), 0.1, 0.76, false, false],
		["desk_lamp", Vector2(1.4, 8.98), -0.15, 0.76, false, false],
		["floppy_disk", Vector2(4.42, 7.82), -0.1, 0.76, false, false],
		["trial_cd", Vector2(4.78, 7.82), 0.2, 0.76, false, false],
		["ramen_cup", Vector2(4.42, 8.18), 0.1, 0.76, false, false],
		["lava_lamp", Vector2(4.78, 8.18), -0.2, 0.76, false, false],
		["playdebt_console", Vector2(4.6, 8.52), 0.0, 0.76, false, false],
		["boombox", Vector2(4.6, 8.98), 0.1, 0.76, false, false],
		["penny_coin", Vector2(10.16, 8.78), 0.0, 0.42, false, false],
		["cassette_tape", Vector2(10.48, 8.78), 0.2, 0.42, false, false],
		["tamagotchi", Vector2(10.82, 8.78), -0.15, 0.42, false, false],
		["magazine_pile", Vector2(10.26, 8.42), 0.1, 0.42, false, false],
		["soda_can", Vector2(10.7, 8.42), 0.0, 0.42, false, false],
		["coffee_mug", Vector2(11.04, 8.44), 0.3, 0.42, false, false],
		["penny_coin", Vector2(-13.55, 6.96), 0.1, 0.65, false, true],
		["cassette_tape", Vector2(-13.55, 7.4), -0.2, 0.65, false, true],
		["vhs_tape", Vector2(-13.55, 7.84), 0.15, 0.65, false, true],
		["tamagotchi", Vector2(-13.55, 7.16), 0.2, 1.05, false, true],
		["trial_cd", Vector2(-13.55, 7.64), -0.1, 1.05, false, true],
		["game_cartridge", Vector2(13.55, 8.16), 0.1, 0.65, false, true],
		["floppy_disk", Vector2(13.55, 8.6), -0.1, 0.65, false, true],
		["vhs_tape", Vector2(13.55, 9.04), 0.2, 0.65, false, true],
		["ramen_cup", Vector2(13.55, 8.36), 0.0, 1.05, false, true],
		["soda_can", Vector2(13.55, 8.84), 0.15, 1.05, false, true],
		["playdebt_console", Vector2(-8.6, 8.82), 0.1, 0.0, true, false],
		["donut_box", Vector2(-8.6, 8.38), -0.1, 0.0, true, false],
		["game_cartridge", Vector2(-8.76, 7.96), 0.2, 0.0, true, false],
		["battery_pack", Vector2(-8.42, 7.96), -0.15, 0.0, true, false],
		["pc_tower", Vector2(-5.4, 8.8), PI * 0.5, 0.0, true, false],
		["tamagotchi", Vector2(-5.4, 8.32), 0.1, 0.0, true, false],
		["cassette_tape", Vector2(-5.4, 7.96), -0.2, 0.0, true, false],
		["penny_coin", Vector2(-2.38, 8.56), 0.1, 0.0, true, false],
		["tamagotchi", Vector2(-1.62, 8.56), -0.2, 0.0, true, false],
		["cassette_tape", Vector2(-2.38, 8.24), 0.25, 0.0, true, false],
		["battery_pack", Vector2(-1.62, 8.24), -0.1, 0.0, true, false],
		["playdebt_console", Vector2(1.4, 8.78), 0.1, 0.0, true, false],
		["trial_cd", Vector2(1.4, 8.34), -0.2, 0.0, true, false],
		["floppy_disk", Vector2(1.4, 7.96), 0.15, 0.0, true, false],
		["pc_tower", Vector2(4.6, 8.8), -PI * 0.5, 0.0, true, false],
		["donut_box", Vector2(4.6, 8.34), 0.1, 0.0, true, false],
		["game_cartridge", Vector2(4.6, 7.96), -0.15, 0.0, true, false],
		["penny_coin", Vector2(10.26, 8.6), 0.0, 0.0, true, false],
		["cassette_tape", Vector2(10.94, 8.6), 0.15, 0.0, true, false],
		["penny_coin", Vector2(-9.5, 11.1), 0.0, 0.0, false, false],
		["battery_pack", Vector2(-8.6, 10.7), 0.2, 0.0, false, false],
		["tamagotchi", Vector2(-7.6, 10.6), -0.15, 0.0, false, false],
		["cassette_tape", Vector2(-6.5, 10.6), 0.1, 0.0, false, false],
		["floppy_disk", Vector2(-5.4, 10.6), -0.2, 0.0, false, false],
		["game_cartridge", Vector2(-4.2, 10.5), 0.15, 0.0, false, false],
		["trial_cd", Vector2(-3.0, 10.5), -0.1, 0.0, false, false],
		["penny_coin", Vector2(-9.3, 10.2), 0.1, 0.0, false, false],
		["cassette_tape", Vector2(-9.0, 9.5), -0.15, 0.0, false, false],
		["sneaker", Vector2(-11.4, 12.6), 0.25, 0.0, false, false],
		["sneaker", Vector2(-10.6, 12.7), -0.18, 0.0, false, false],
		["rent_bill", Vector2(-8.8, 12.5), 0.15, 0.0, false, false],
		["magazine_pile", Vector2(-7.2, 12.4), -0.1, 0.0, false, false],
		["textbook", Vector2(-5.6, 12.5), 0.2, 0.0, false, false],
		["soda_can", Vector2(2.2, 12.0), 0.0, 0.0, false, false],
		["ramen_cup", Vector2(3.2, 12.0), 0.2, 0.0, false, false],
		["vhs_tape", Vector2(4.4, 12.0), -0.15, 0.0, false, false],
		["magazine_pile", Vector2(5.6, 12.0), 0.1, 0.0, false, false],
		["trash_bin", Vector2(-12.4, 4.4), 0.15, 0.0, false, false],
		["trash_bin", Vector2(0.8, 4.4), -0.1, 0.0, false, false],
		["pizza_box", Vector2(7.2, 7.6), 0.12, 0.0, false, false],
		["trash_bin", Vector2(7.2, 8.6), -0.08, 0.0, false, false],
		["soda_can", Vector2(8.5, 6.2), -0.1, 0.0, false, false],
		["ramen_cup", Vector2(8.5, 5.2), 0.15, 0.0, false, false],
		["vhs_tape", Vector2(8.5, 4.2), 0.05, 0.0, false, false],
		["boombox", Vector2(9.56, -4.74), 0.1, 0.86, false, false],
		["microwave", Vector2(10.38, -4.72), 0.0, 0.86, false, false],
		["pizza_box", Vector2(9.64, -4.06), -0.12, 0.86, false, false],
		["playdebt_console", Vector2(10.38, -4.06), 0.15, 0.86, false, false],
		["microwave", Vector2(13.2, -5.22), -PI * 0.5, 0.86, false, false],
		["boombox", Vector2(13.2, -4.52), -PI * 0.5, 0.86, false, false],
		["donut_box", Vector2(13.2, -3.92), 0.2, 0.86, false, false],
		["soda_can", Vector2(13.2, -3.48), 0.0, 0.86, false, false],
		["microwave", Vector2(9.22, -13.2), 0.0, 0.86, false, false],
		["boombox", Vector2(10.0, -13.2), 0.1, 0.86, false, false],
		["crt_monitor", Vector2(10.78, -13.2), -0.1, 0.86, false, false],
		["boombox", Vector2(9.74, -8.46), 0.12, 0.72, false, false],
		["pizza_box", Vector2(10.28, -7.94), -0.1, 0.72, false, false],
		["coffee_mug", Vector2(9.66, -7.88), -0.3, 0.72, false, false],
		["ramen_cup", Vector2(10.34, -8.52), 0.2, 0.72, false, false],
		["ramen_cup", Vector2(4.15, 0.0), 0.1, 0.65, false, true],
		["coffee_mug", Vector2(4.15, 0.4), -0.2, 0.65, false, true],
		["soda_can", Vector2(4.15, 0.8), 0.2, 0.65, false, true],
		["cassette_tape", Vector2(4.15, 0.18), 0.0, 1.05, false, true],
		["trial_cd", Vector2(4.15, 0.62), -0.15, 1.05, false, true],
		["boombox", Vector2(9.74, -8.2), 0.1, 0.0, true, false],
		["playdebt_console", Vector2(10.28, -8.42), -0.1, 0.0, true, false],
		["donut_box", Vector2(10.28, -7.96), 0.15, 0.0, true, false],
		["boombox", Vector2(6.4, 0.15), 0.15, 0.0, false, false],
		["microwave", Vector2(6.4, -0.85), -0.1, 0.0, false, false],
		["crt_monitor", Vector2(6.4, -1.75), 0.2, 0.0, false, false],
		["cardboard_box", Vector2(6.4, -6.2), 0.1, 0.0, false, false],
		["crt_monitor", Vector2(6.4, -7.2), -0.12, 0.0, false, false],
		["soda_can", Vector2(9.6, 1.4), 0.0, 0.0, false, false],
		["ramen_cup", Vector2(10.6, 1.2), 0.2, 0.0, false, false],
		["trash_bin", Vector2(12.8, -0.6), 0.1, 0.0, false, false],
		["cardboard_box", Vector2(12.8, -10.8), -0.1, 0.0, false, false],
		["pizza_box", Vector2(5.6, -11.4), -0.15, 0.0, false, false],
		["pc_tower", Vector2(12.8, -1.8), -PI * 0.5, 0.0, false, false],
		["boombox", Vector2(-10.48, -8.3), 0.1, 1.38, false, false],
		["playdebt_console", Vector2(-9.8, -8.3), 0.0, 1.38, false, false],
		["lava_lamp", Vector2(-9.1, -8.3), -0.15, 1.38, false, false],
		["crt_monitor", Vector2(-10.44, -7.7), 0.1, 1.38, false, false],
		["microwave", Vector2(-9.74, -7.7), -0.05, 1.38, false, false],
		["donut_box", Vector2(-9.08, -7.7), 0.2, 1.38, false, false],
		["crt_monitor", Vector2(-10.2, -4.46), 0.0, 0.76, false, false],
		["keyboard_90s", Vector2(-9.62, -4.28), 0.0, 0.76, false, false],
		["desk_lamp", Vector2(-9.26, -4.58), 0.2, 0.76, false, false],
		["coffee_mug", Vector2(-10.38, -4.18), -0.2, 0.76, false, false],
		["boombox", Vector2(-10.16, -0.6), 0.1, 0.76, false, false],
		["vhs_tape", Vector2(-9.46, -0.42), -0.15, 0.76, false, false],
		["ramen_cup", Vector2(-9.44, -0.78), 0.0, 0.76, false, false],
		["playdebt_console", Vector2(-2.4, -8.0), 0.0, 0.42, false, false],
		["game_cartridge", Vector2(-2.84, -7.86), 0.2, 0.42, false, false],
		["soda_can", Vector2(-1.96, -7.86), 0.0, 0.42, false, false],
		["trial_cd", Vector2(-2.0, -8.2), -0.3, 0.42, false, false],
		["boombox", Vector2(-2.4, -11.2), 0.0, 0.56, false, false],
		["vhs_tape", Vector2(-2.84, -11.2), 0.2, 0.56, false, false],
		["lava_lamp", Vector2(-1.96, -11.2), -0.15, 0.56, false, false],
		["vhs_tape", Vector2(-13.55, -8.0), 0.1, 0.65, false, true],
		["magazine_pile", Vector2(-13.55, -7.6), -0.1, 0.65, false, true],
		["trial_cd", Vector2(-13.55, -7.2), 0.2, 0.65, false, true],
		["cassette_tape", Vector2(-13.55, -7.82), 0.0, 1.05, false, true],
		["tamagotchi", Vector2(-13.55, -7.38), -0.2, 1.05, false, true],
		["vhs_tape", Vector2(-6.0, -13.55), -0.1, 0.65, false, true],
		["soda_can", Vector2(-5.6, -13.55), 0.0, 0.65, false, true],
		["coffee_mug", Vector2(-5.2, -13.55), 0.3, 0.65, false, true],
		["game_cartridge", Vector2(-5.6, -13.55), 0.1, 1.05, false, true],
		["boombox", Vector2(-10.48, -8.28), 0.1, 0.0, true, false],
		["pc_tower", Vector2(-9.8, -8.28), 0.0, 0.0, true, false],
		["lava_lamp", Vector2(-9.1, -8.28), -0.1, 0.0, true, false],
		["playdebt_console", Vector2(-10.44, -7.72), 0.2, 0.0, true, false],
		["donut_box", Vector2(-9.76, -7.72), -0.15, 0.0, true, false],
		["game_cartridge", Vector2(-9.12, -7.72), 0.12, 0.0, true, false],
		["pc_tower", Vector2(-10.18, -4.4), 0.0, 0.0, true, false],
		["donut_box", Vector2(-9.44, -4.4), 0.1, 0.0, true, false],
		["playdebt_console", Vector2(-10.16, -0.6), 0.1, 0.0, true, false],
		["game_cartridge", Vector2(-9.44, -0.6), -0.15, 0.0, true, false],
		["penny_coin", Vector2(-2.74, -8.0), 0.0, 0.0, true, false],
		["tamagotchi", Vector2(-2.06, -8.0), 0.2, 0.0, true, false],
		["futon_bed", Vector2(-9.8, -12.2), 0.0, 0.0, false, false],
		["futon_bed", Vector2(-2.4, -0.4), 0.0, 0.0, false, false],
		["futon_bed", Vector2(-6.0, -11.4), 0.0, 0.0, false, false],
		["nightstand", Vector2(-6.0, -7.8), 0.0, 0.0, false, false],
		["nightstand", Vector2(1.2, -12.4), 0.0, 0.0, false, false],
		["nightstand", Vector2(-4.8, 1.4), 0.0, 0.0, false, false],
		["nightstand", Vector2(1.2, 1.4), 0.0, 0.0, false, false],
		["nightstand", Vector2(-12.6, -3.2), PI * 0.5, 0.0, false, false],
		["nightstand", Vector2(-12.6, -1.2), PI * 0.5, 0.0, false, false],
		["nightstand", Vector2(-6.2, -4.4), 0.0, 0.0, false, false],
		["nightstand", Vector2(1.2, -9.8), 0.0, 0.0, false, false],
		["nightstand", Vector2(-2.4, -4.4), 0.0, 0.0, false, false],
		["crt_tv", Vector2(-12.6, 1.2), PI * 0.5, 0.0, false, false],
		["crt_tv", Vector2(1.2, -7.8), -PI * 0.5, 0.0, false, false],
		["crt_tv", Vector2(-5.8, -1.6), 0.0, 0.0, false, false],
		["crt_tv", Vector2(1.4, -1.0), -PI * 0.5, 0.0, false, false],
		["crt_tv", Vector2(-0.4, -12.6), 0.0, 0.0, false, false],
		["crt_tv", Vector2(-12.6, -10.8), PI * 0.5, 0.0, false, false],
		["crt_tv", Vector2(-6.0, -6.0), 0.0, 0.0, false, false],
		["boombox", Vector2(0.6, -4.4), -0.2, 0.0, false, false],
		["boombox", Vector2(-5.8, -9.4), 0.15, 0.0, false, false],
		["microwave", Vector2(-0.4, -6.0), 0.1, 0.0, false, false],
		["microwave", Vector2(-5.8, -3.0), -0.1, 0.0, false, false],
		["crt_monitor", Vector2(0.8, -2.6), 0.2, 0.0, false, false],
		["trash_bin", Vector2(-12.8, 2.0), 0.1, 0.0, false, false],
		["pizza_box", Vector2(0.8, -6.2), 0.15, 0.0, false, false],
	]
	for fp in fixed:
		var id: String = fp[0]
		var xz: Vector2 = fp[1]
		var yaw: float = fp[2]
		var is_under: bool = fp.size() > 4 and bool(fp[4])
		var sy: float = 0.0 if is_under else float(fp[3])
		var is_shelf: bool = fp.size() > 5 and bool(fp[5])
		# Auto-detect shelf_host if a fixed prop is placed inside a bookshelf or vhs_shelf footprint
		if not is_shelf and not is_under and sy > 0.05:
			for sh in _shelf_hosts:
				var pdx := xz.x - float(sh["x"])
				var pdz := xz.y - float(sh["z"])
				var plx := pdx * float(sh["cos_y"]) - pdz * float(sh["sin_y"])
				var plz := pdx * float(sh["sin_y"]) + pdz * float(sh["cos_y"])
				if absf(plx) <= float(sh["half_w"]) + 0.15 and absf(plz) <= float(sh["half_d"]) + 0.15:
					is_shelf = true
					break
		var prop := _spawn_one(id, xz, yaw, sy, is_under, is_shelf)
		spawned.append(prop)
		if sy < 0.05:
			occupied.append(Vector3(xz.x, xz.y, prop.collider_radius + (0.12 if is_under else 0.18)))

	# 3. Studio '95 Zone-Scoped Clusters tuned for Sprint 7 pacing (7 sub-bounds: 12 -> 78 cm Quota, 118 cm S-Rank, 155s)
	var zones := [
		# Zone sub-bound 1
		[Vector4(-12.6, -3.8, 9.8, 12.2), [
			["penny_coin", 5], ["tamagotchi", 4], ["battery_pack", 4], ["cassette_tape", 4],
			["floppy_disk", 3], ["game_cartridge", 3], ["soda_can", 2],
		]],
		# Zone sub-bound 2
		[Vector4(-12.0, 5.2, 3.8, 6.2), [
			["penny_coin", 4], ["trial_cd", 4], ["mouse_ball", 3], ["coffee_mug", 3],
			["ramen_cup", 3], ["rent_bill", 3], ["vhs_tape", 3], ["sneaker", 2],
		]],
		# Zone sub-bound 3
		[Vector4(6.4, 12.6, 4.4, 7.2), [
			["cassette_tape", 2], ["game_cartridge", 2], ["donut_box", 2], ["magazine_pile", 2],
			["textbook", 2],
		]],
		# Zone sub-bound 4
		[Vector4(8.4, 12.8, -2.0, 2.2), [
			["soda_can", 4], ["ramen_cup", 4], ["coffee_mug", 3], ["donut_box", 3],
			["pizza_box", 2], ["magazine_pile", 2],
		]],
		# Zone sub-bound 5
		[Vector4(4.4, 8.6, -12.6, -8.2), [
			["rent_bill", 2], ["donut_box", 2], ["pizza_box", 2], ["trash_bin", 2],
			["cardboard_box", 2], ["playdebt_console", 2],
		]],
		# Zone sub-bound 6
		[Vector4(-12.4, -3.6, -12.4, 2.0), [
			["vhs_tape", 3], ["desk_lamp", 3], ["lava_lamp", 3], ["pc_tower", 3],
			["cardboard_box", 3], ["crt_monitor", 3], ["microwave", 2], ["boombox", 2],
		]],
		# Zone sub-bound 7
		[Vector4(-1.2, 2.4, -11.6, 1.8), [
			["pizza_box", 2], ["cardboard_box", 2], ["crt_monitor", 2], ["microwave", 2],
			["boombox", 2], ["nightstand", 2], ["crt_tv", 1],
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
						var prop := _spawn_one(id, p, rng.randf_range(0.0, TAU), 0.0, false, false)
						spawned.append(prop)
						occupied.append(Vector3(p.x, p.y, rad + 0.10))
						break

	return spawned


func _overlaps_wall(pos: Vector2, rad: float) -> bool:
	if absf(pos.x) + rad > ROOM_HALF - 0.25 or absf(pos.y) + rad > ROOM_HALF - 0.25:
		return true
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


func _spawn_one(
	id: String,
	xz: Vector2,
	yaw: float,
	surface_y: float = 0.0,
	under_host: bool = false,
	shelf_host: bool = false
) -> PickupProp:
	var prop := PickupProp.new()
	prop.setup(id)
	prop.position = Vector3(xz.x, surface_y + prop.y_offset, xz.y)
	prop.rotation.y = yaw
	prop.surface_y = surface_y
	prop.under_host = under_host
	prop.shelf_host = shelf_host
	prop.wall_limit = ROOM_HALF - 0.65
	if under_host:
		prop.set_meta("under_host", true)
	if shelf_host:
		prop.set_meta("shelf_host", true)
	props_root.add_child(prop)
	return prop
