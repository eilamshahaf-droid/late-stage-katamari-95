class_name RoomBuilder
extends Node3D
## Builds the 24m x 24m multi-zone Studio Apartment '95 (Study Nook, Kitchenette
## with linoleum tile, Living Alcove) with interior partition walls, doorways,
## size-gated Moving Box & Microwave barricades, and micro-to-macro props.

const ROOM_HALF := 12.0
const WALL_HEIGHT := 4.8

var props_root: Node3D = null


func build_room_shell() -> void:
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
		var pb := StaticBody3D.new()
		pb.collision_layer = 1
		pb.collision_mask = 0
		pb.position = part[0]
		var pm := MeshInstance3D.new()
		var bmesh := BoxMesh.new()
		bmesh.size = part[1]
		pm.mesh = bmesh
		pm.material_override = wall_mat
		pb.add_child(pm)
		var pc := CollisionShape3D.new()
		var bshape := BoxShape3D.new()
		bshape.size = part[1]
		pc.shape = bshape
		pb.add_child(pc)
		add_child(pb)

	# 4. Wall Posters & Balanced Warm/Cool Environment Lighting
	_add_wall_poster(Vector3(-6.0, 2.4, -ROOM_HALF + 0.06), 0.0, "res://assets/textures/prop_vhs_sleeve_90s.png", Vector2(2.3, 2.6))
	_add_wall_poster(Vector3(6.0, 2.4, -ROOM_HALF + 0.06), 0.0, "res://assets/textures/prop_final_notice_90s.png", Vector2(2.3, 2.5))
	_add_wall_poster(Vector3(-ROOM_HALF + 0.06, 2.3, 6.0), PI * 0.5, "res://assets/textures/prop_soda_can_90s.png", Vector2(2.4, 2.2))
	_add_wall_poster(Vector3(ROOM_HALF - 0.06, 2.3, 6.0), -PI * 0.5, "res://assets/textures/prop_pizza_box_90s.png", Vector2(2.3, 2.3))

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
	var occupied: Array[Vector3] = [Vector3(-6.2, 6.4, 0.72)]

	# 1. Starter Micro Ring around spawn (-6.2, 6.4)
	var starter_ids := ["penny_coin", "battery_pack", "sticky_note", "floppy_disk"]
	for i in range(16):
		var angle := (float(i) / 16.0) * TAU + rng.randf_range(-0.1, 0.1)
		var dist := rng.randf_range(0.85, 2.2)
		var pos := Vector2(-6.2 + cos(angle) * dist, 6.4 + sin(angle) * dist)
		var prop := _spawn_one(starter_ids[i % starter_ids.size()], pos, rng.randf_range(0.0, TAU))
		spawned.append(prop)
		occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.08))

	# 2. Gate Barricades & Climax Hero Furniture
	var fixed := [
		["cardboard_box", Vector2(0.0, 5.0), 0.1],
		["cardboard_box", Vector2(0.0, 6.0), -0.08],
		["cardboard_box", Vector2(0.0, 7.0), 0.14],
		["microwave", Vector2(-1.35, 0.0), 0.05],
		["pizza_box", Vector2(0.0, 0.0), 0.3],
		["microwave", Vector2(1.35, 0.0), -0.1],
		["futon_bed", Vector2(-7.5, -8.6), 0.35],
		["futon_bed", Vector2(7.6, -8.4), -0.4],
		["crt_tv", Vector2(0.0, -9.8), 0.0],
		["crt_tv", Vector2(-9.6, -3.2), 1.2],
		["nightstand", Vector2(-3.6, -10.2), 0.0],
		["nightstand", Vector2(3.6, -10.2), 0.0],
		["vending_machine", Vector2(9.8, -3.0), -PI * 0.5],
		["arcade_cabinet", Vector2(9.6, 2.2), -PI * 0.5],
	]
	for fp in fixed:
		var prop := _spawn_one(fp[0], fp[1], fp[2])
		spawned.append(prop)
		occupied.append(Vector3(fp[1].x, fp[1].y, prop.collider_radius + 0.25))

	# 3. Zone-Scoped Quotas (Study Nook -> Kitchenette -> Living Alcove)
	var zones := [
		[Vector4(-10.8, -1.2, 1.4, 10.8), [
			["penny_coin", 12], ["battery_pack", 10], ["sticky_note", 10], ["floppy_disk", 10],
			["exposure_buck", 9], ["trial_cd", 8], ["mouse_ball", 6], ["rent_bill", 6],
			["coffee_mug", 6], ["soda_can", 7], ["vhs_tape", 6], ["keyboard_90s", 4], ["sneaker", 4],
		]],
		[Vector4(1.4, 10.8, 1.4, 10.8), [
			["exposure_buck", 5], ["coffee_mug", 6], ["soda_can", 8], ["ramen_cup", 8],
			["vhs_tape", 5], ["cardboard_box", 4], ["pizza_box", 6], ["microwave", 3],
			["playdebt_console", 4], ["textbook", 5], ["boombox", 3],
		]],
		[Vector4(-10.8, 10.8, -10.6, -1.5), [
			["ramen_cup", 5], ["sneaker", 5], ["textbook", 6], ["playdebt_console", 4],
			["pizza_box", 5], ["boombox", 4], ["office_chair", 4], ["crt_monitor", 4],
			["crt_tv", 3], ["nightstand", 3], ["water_cooler", 3],
		]],
	]
	for z in zones:
		var b: Vector4 = z[0]
		for item in z[1]:
			var id: String = item[0]
			var cnt: int = item[1]
			var rad := float(PropCatalog.PROPS[id]["collider_radius"])
			for _k in range(cnt):
				for _a in range(30):
					var p := Vector2(rng.randf_range(b.x, b.y), rng.randf_range(b.z, b.w))
					if _is_spot_clear(p, rad + 0.12, occupied):
						var prop := _spawn_one(id, p, rng.randf_range(0.0, TAU))
						spawned.append(prop)
						occupied.append(Vector3(p.x, p.y, rad + 0.12))
						break

	return spawned


func _is_spot_clear(pos: Vector2, rad: float, occupied: Array[Vector3]) -> bool:
	for o in occupied:
		var dx := pos.x - o.x
		var dz := pos.y - o.y
		var md := rad + o.z
		if dx * dx + dz * dz < md * md:
			return false
	return true


func _spawn_one(id: String, xz: Vector2, yaw: float) -> PickupProp:
	var prop := PickupProp.new()
	prop.setup(id)
	prop.position = Vector3(xz.x, prop.y_offset, xz.y)
	prop.rotation.y = yaw
	props_root.add_child(prop)
	return prop
