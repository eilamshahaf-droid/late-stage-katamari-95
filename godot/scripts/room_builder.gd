class_name RoomBuilder
extends Node3D
## Builds the 18m x 18m "Chaotic 90s Bedroom" with Memphis carpet, shabby striped
## apartment wallpaper, satirical wall posters, lighting, and ~112 curated props
## across 4 size tiers guaranteed to grow the Katamari past 200 cm.

const ROOM_HALF := 9.0
const WALL_HEIGHT := 5.2

var props_root: Node3D = null


func build_room_shell() -> void:
	# 1. Floor (90s Memphis arcade carpet)
	var floor_body := StaticBody3D.new()
	floor_body.name = "BedroomFloor"
	floor_body.collision_layer = 1
	floor_body.collision_mask = 0

	var floor_mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(ROOM_HALF * 2.0, ROOM_HALF * 2.0)
	plane.subdivide_width = 8
	plane.subdivide_depth = 8
	floor_mesh.mesh = plane
	floor_mesh.material_override = PropCatalog.make_env_material(
		"res://assets/textures/room_carpet_90s.png",
		Vector2(6.0, 6.0)
	)
	floor_body.add_child(floor_mesh)

	var floor_col := CollisionShape3D.new()
	var floor_box := BoxShape3D.new()
	floor_box.size = Vector3(ROOM_HALF * 2.0 + 1.0, 0.5, ROOM_HALF * 2.0 + 1.0)
	floor_col.shape = floor_box
	floor_col.position = Vector3(0.0, -0.25, 0.0)
	floor_body.add_child(floor_col)
	add_child(floor_body)

	# 2. Four Wallpapered Bedroom Walls
	var wall_mat := PropCatalog.make_env_material(
		"res://assets/textures/room_wallpaper_90s.png",
		Vector2(4.0, 1.0)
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

	# 3. Satirical 90s Wall Posters (gives crisp directional landmarks while rolling)
	_add_wall_poster(Vector3(-4.2, 2.5, -ROOM_HALF + 0.06), 0.0, "res://assets/textures/prop_vhs_sleeve_90s.png", Vector2(2.2, 2.6))
	_add_wall_poster(Vector3(4.2, 2.5, -ROOM_HALF + 0.06), 0.0, "res://assets/textures/prop_final_notice_90s.png", Vector2(2.2, 2.4))
	_add_wall_poster(Vector3(-ROOM_HALF + 0.06, 2.4, 2.5), PI * 0.5, "res://assets/textures/prop_soda_can_90s.png", Vector2(2.4, 2.2))
	_add_wall_poster(Vector3(ROOM_HALF - 0.06, 2.4, -2.5), -PI * 0.5, "res://assets/textures/prop_pizza_box_90s.png", Vector2(2.2, 2.2))

	# 4. Warm 90s Ceiling Bulb + Cozy Retro WorldEnvironment
	var env_node := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.10, 0.07, 0.14)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.95, 0.88, 0.80)
	env.ambient_light_energy = 0.85
	env_node.environment = env
	add_child(env_node)

	var sun := DirectionalLight3D.new()
	sun.name = "BedroomLampLight"
	sun.light_color = Color(1.0, 0.94, 0.82)
	sun.light_energy = 1.05
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 26.0
	sun.rotation_degrees = Vector3(-56.0, 32.0, 0.0)
	add_child(sun)

	props_root = Node3D.new()
	props_root.name = "PropsContainer"
	add_child(props_root)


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
	# Clear any existing props on restart
	for child in props_root.get_children():
		child.queue_free()

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var spawned: Array[PickupProp] = []
	var occupied: Array[Vector3] = [] # (x, z, radius)

	# 1. Starter Donut Ring right around spawn (0,0) -> guaranteed immediate pickups!
	var starter_ids := ["exposure_buck", "trial_cd", "rent_bill"]
	for i in range(18):
		var angle := (float(i) / 18.0) * TAU + rng.randf_range(-0.12, 0.12)
		var dist := rng.randf_range(1.15, 2.75)
		var pos := Vector2(cos(angle) * dist, sin(angle) * dist)
		var id: String = starter_ids[i % starter_ids.size()]
		var prop := _spawn_one(id, pos, rng.randf_range(0.0, TAU))
		spawned.append(prop)
		occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.12))

	# 2. Iconic Hero Furniture Anchors (Tier 4) near bedroom walls/corners
	var hero_placements := [
		["futon_bed", Vector2(0.0, -7.1), 0.0],
		["futon_bed", Vector2(-7.0, 0.8), PI * 0.5],
		["crt_tv", Vector2(5.4, -6.2), -0.45],
		["crt_tv", Vector2(-5.8, -5.8), 0.55],
		["crt_tv", Vector2(6.5, 4.6), -2.4],
		["nightstand", Vector2(-3.2, -7.2), 0.0],
		["nightstand", Vector2(3.1, -7.2), 0.0],
		["nightstand", Vector2(7.2, -1.6), -PI * 0.5],
		["nightstand", Vector2(-6.5, 6.4), 0.4],
	]
	for hp in hero_placements:
		var prop := _spawn_one(hp[0], hp[1], hp[2])
		spawned.append(prop)
		occupied.append(Vector3(hp[1].x, hp[1].y, prop.collider_radius + 0.35))

	# 3. Tiered Bedroom Clutter Quotas (tested for smooth cubic growth past 200 cm!)
	var quotas := [
		# Tier 1 extras across the floor
		["exposure_buck", 12, 2.2, 7.8],
		["trial_cd", 11, 2.2, 7.8],
		["rent_bill", 10, 2.4, 7.8],
		# Tier 2 small clutter clusters
		["soda_can", 10, 2.6, 7.6],
		["ramen_cup", 8, 2.8, 7.6],
		["vhs_tape", 9, 2.8, 7.8],
		["sneaker", 7, 3.0, 7.8],
		# Tier 3 medium electronics, textbooks & pizza boxes
		["textbook", 6, 3.4, 7.6],
		["playdebt_console", 5, 3.6, 7.5],
		["pizza_box", 6, 3.2, 7.6],
		["boombox", 4, 4.0, 7.5],
	]

	for q in quotas:
		var id: String = q[0]
		var count: int = q[1]
		var min_r: float = q[2]
		var max_r: float = q[3]
		var rad := float(PropCatalog.PROPS[id]["collider_radius"])

		for _k in range(count):
			var placed := false
			for _attempt in range(28):
				var px := rng.randf_range(-max_r, max_r)
				var pz := rng.randf_range(-max_r, max_r)
				var v2 := Vector2(px, pz)
				if v2.length() < min_r:
					continue
				if _is_spot_clear(v2, rad + 0.14, occupied):
					var prop := _spawn_one(id, v2, rng.randf_range(0.0, TAU))
					spawned.append(prop)
					occupied.append(Vector3(px, pz, rad + 0.14))
					placed = true
					break
			if not placed:
				var fallback := Vector2(rng.randf_range(-7.4, 7.4), rng.randf_range(-7.4, 7.4))
				if fallback.length() < 1.5:
					fallback = Vector2(3.5, 3.5)
				var prop := _spawn_one(id, fallback, rng.randf_range(0.0, TAU))
				spawned.append(prop)

	return spawned


func _is_spot_clear(pos: Vector2, rad: float, occupied: Array[Vector3]) -> bool:
	for o in occupied:
		var dx := pos.x - o.x
		var dz := pos.y - o.y
		var min_dist := rad + o.z
		if dx * dx + dz * dz < min_dist * min_dist:
			return false
	return true


func _spawn_one(id: String, xz: Vector2, yaw: float) -> PickupProp:
	var prop := PickupProp.new()
	prop.setup(id)
	prop.position = Vector3(xz.x, prop.y_offset, xz.y)
	prop.rotation.y = yaw
	props_root.add_child(prop)
	return prop
