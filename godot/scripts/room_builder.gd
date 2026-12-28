class_name RoomBuilder
extends Node3D
## Builds the 24m x 24m Over-and-Under Studio Apartment '95 (Gaming Study Island
## + Architect Drafting Crown, Rolling Butcher-Block Kitchen Island & 138cm Loft
## Bed Cave/Summit + Lounge Sky-Loop) synced 1:1 with Sprint 5 Map 1
## (12->65 cm Quota, 95 cm S-Rank, 210s / 03:30) in docs/maps.js:
## - 5 architectural partition walls (Galley Kitchen at x=1.5, Archway at z=0, Bedroom stub-wall)
## - 4 retro bordered area rugs (rug_90s_accent.png at y = 0.009)
## - 7 glowing backlit framed architectural windows on outer walls
## - 35 architectural furniture set-pieces with true over-and-under tabletop
##   colliders (`under_clearance`), shakable metadata for bump-to-shake
##   (including loft_bed, drafting_table, kitchen_island & display_pyramid),
##   and stepped_tiers multi-tier colliders
## - 22 sculpted natural climbs & horizontal wooden yardstick sky-bridges
##   (PropCatalog.CLIMBS: skateboard, book_steps, binder, ruler, ironing_board, pallet)
## - Starter micro-ring around (-6.0, 9.4), 219 fixed props (107 elevated tabletop/shelf
##   props + 36 secret `under_host` under-furniture stashes + 76 floor vignettes &
##   Gate 1/2 barricades), and Sprint 5 zoneSpawns.

const ROOM_HALF := 12.0
const WALL_HEIGHT := 4.8
const SPAWN_XZ := Vector2(-6.0, 9.4)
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

	# 4 Cozy retro bordered area rugs (Entryway Foyer mat, Gaming Study Island, Sleeping Alcove, Lounge Sky-Loop)
	var rug_defs := [
		{"x": -6.0, "z": 10.2, "w": 3.8, "d": 2.6, "tex": RUG_ACCENT_TEX},
		{"x": -6.0, "z": 5.4, "w": 6.4, "d": 4.8, "tex": RUG_ACCENT_TEX},
		{"x": -8.0, "z": -8.2, "w": 5.4, "d": 5.0, "tex": RUG_ACCENT_TEX},
		{"x": 4.4, "z": -8.8, "w": 6.4, "d": 5.4, "tex": RUG_ACCENT_TEX},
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

	# 4. Architectural Furniture Set-Pieces & Natural Climbs/Sky-Bridges (35 furniture + 22 climbs synced with Sprint 5 Map 1 in docs/maps.js)
	var furniture_root := Node3D.new()
	furniture_root.name = "FurnitureContainer"
	add_child(furniture_root)

	var furniture_defs := [
		# Zone 1 Centerpiece: Gaming Study Island (Coffee Table + 4 Bridged Study Desks + Architect Drafting Table Crown + TV Console) + perimeter (13)
		{"type": "coffee_table", "x": -6.00, "z": 5.40, "yaw": 0.0},
		{"type": "study_desk", "x": -8.38, "z": 5.40, "yaw": PI * 0.5},
		{"type": "study_desk", "x": -3.62, "z": 5.40, "yaw": -PI * 0.5},
		{"type": "study_desk", "x": -8.38, "z": 2.20, "yaw": 0.0},
		{"type": "study_desk", "x": -3.62, "z": 2.20, "yaw": 0.0},
		{"type": "drafting_table", "x": -6.00, "z": 2.10, "yaw": 0.0},
		{"type": "tv_stand", "x": -6.00, "z": 3.39, "yaw": 0.0},
		{"type": "couch_sofa", "x": -2.80, "z": 11.20, "yaw": PI},
		{"type": "bookshelf", "x": -11.58, "z": 5.40, "yaw": PI * 0.5},
		{"type": "file_cabinet", "x": -11.45, "z": 8.20, "yaw": PI * 0.5},
		{"type": "floor_lamp", "x": -11.35, "z": 11.35, "yaw": 0.0},
		{"type": "potted_plant", "x": 0.75, "z": 3.85, "yaw": 0.0},
		{"type": "potted_plant", "x": 0.75, "z": 8.15, "yaw": 0.0},

		# Zone 2 Centerpiece: Rolling Butcher-Block Kitchen Island (0.86m) + Linked Counters, Dining & Breakfast Table (7)
		{"type": "kitchen_island", "x": 7.40, "z": 5.80, "yaw": 0.0},
		{"type": "kitchen_counter", "x": 11.40, "z": 5.80, "yaw": -PI * 0.5},
		{"type": "kitchen_counter", "x": 9.20, "z": 11.40, "yaw": PI},
		{"type": "dining_table", "x": 7.40, "z": 8.30, "yaw": 0.0},
		{"type": "coffee_table", "x": 7.40, "z": 3.30, "yaw": 0.0},
		{"type": "bookshelf", "x": 3.60, "z": 0.65, "yaw": 0.0},
		{"type": "floor_lamp", "x": 11.35, "z": 0.90, "yaw": 0.0},

		# Zone 3 Centerpiece: 90s College Loft Bed (1.38m Summit / 0.96m Cave!) + Lounge Sky-Loop + East Drafting Table (15 — total 35)
		{"type": "coffee_table", "x": 4.20, "z": -9.20, "yaw": 0.0},
		{"type": "tv_stand", "x": 4.20, "z": -11.35, "yaw": 0.0},
		{"type": "study_desk", "x": 6.62, "z": -9.20, "yaw": -PI * 0.5},
		{"type": "study_desk", "x": 6.62, "z": -6.20, "yaw": 0.0},
		{"type": "drafting_table", "x": 6.62, "z": -4.10, "yaw": 0.0},
		{"type": "couch_sofa", "x": 4.20, "z": -7.20, "yaw": PI},
		{"type": "study_desk", "x": -9.00, "z": -1.60, "yaw": 0.0},
		{"type": "study_desk", "x": -5.60, "z": -1.60, "yaw": 0.0},
		{"type": "loft_bed", "x": -9.00, "z": -4.60, "yaw": 0.0},
		{"type": "bookshelf", "x": -11.58, "z": -5.20, "yaw": PI * 0.5},
		{"type": "bookshelf", "x": 11.58, "z": -5.60, "yaw": -PI * 0.5},
		{"type": "floor_lamp", "x": -11.35, "z": -11.35, "yaw": 0.0},
		{"type": "floor_lamp", "x": 8.40, "z": -6.20, "yaw": 0.0},
		{"type": "potted_plant", "x": -3.80, "z": -0.75, "yaw": 0.0},
		{"type": "potted_plant", "x": 1.60, "z": -0.75, "yaw": 0.0},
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
		# --- Zone 1: Gaming Study Island + Drafting Table Crown Vertical Circuit ---
		# 1. Skateboard climb: Entryway floor -> Central Study Coffee Table (0 -> 0.42)
		{"x": -6.00, "z": 6.51, "w": 0.90, "d": 1.40, "low_y": 0.0, "high_y": 0.42, "dir": "-z", "is_bridge": false, "visual": "skateboard"},
		# 2. Book Steps step-up: Coffee Table (0.42) -> West Study Desk #1 (0.76)
		{"x": -7.33, "z": 5.40, "w": 1.26, "d": 0.82, "low_y": 0.42, "high_y": 0.76, "dir": "-x", "is_bridge": false, "visual": "book_steps"},
		# 3. Binder step-up: Coffee Table (0.42) -> East Study Desk #2 (0.76)
		{"x": -4.67, "z": 5.40, "w": 1.26, "d": 0.82, "low_y": 0.42, "high_y": 0.76, "dir": "+x", "is_bridge": false, "visual": "binder"},
		# 4. Binder step-up: Coffee Table (0.42) -> Central TV Console (0.56)
		{"x": -6.00, "z": 4.34, "w": 0.90, "d": 1.30, "low_y": 0.42, "high_y": 0.56, "dir": "-z", "is_bridge": false, "visual": "binder"},
		# 5. Ruler Sky-Bridge: West Study Desk #1 <-> NW Study Desk #3 (0.76 -> 0.76)
		{"x": -8.38, "z": 3.61, "w": 0.84, "d": 1.98, "low_y": 0.76, "high_y": 0.76, "dir": "-z", "is_bridge": true, "visual": "ruler"},
		# 6. Ruler Sky-Bridge: East Study Desk #2 <-> NE Study Desk #4 (0.76 -> 0.76)
		{"x": -3.62, "z": 3.61, "w": 0.84, "d": 1.98, "low_y": 0.76, "high_y": 0.76, "dir": "-z", "is_bridge": true, "visual": "ruler"},
		# 7. Binder step-up: NW Study Desk #3 (0.76) -> Architect Drafting Table (0.88)
		{"x": -7.2525, "z": 2.20, "w": 0.655, "d": 0.80, "low_y": 0.76, "high_y": 0.88, "dir": "+x", "is_bridge": false, "visual": "binder"},
		# 8. Binder step-up: NE Study Desk #4 (0.76) -> Architect Drafting Table (0.88)
		{"x": -4.7475, "z": 2.20, "w": 0.655, "d": 0.80, "low_y": 0.76, "high_y": 0.88, "dir": "-x", "is_bridge": false, "visual": "binder"},

		# --- Zone 2: Rolling Butcher-Block Kitchen Island Skyline ---
		# 9. Ironing Board climb: Kitchen floor -> Central Butcher-Block Island (0 -> 0.86)
		{"x": 5.575, "z": 5.80, "w": 1.95, "d": 0.96, "low_y": 0.0, "high_y": 0.86, "dir": "+x", "is_bridge": false, "visual": "ironing_board"},
		# 10. Ruler Sky-Bridge: Butcher-Block Island <-> East Kitchen Counter (0.86 -> 0.86)
		{"x": 9.61, "z": 5.80, "w": 2.72, "d": 0.96, "low_y": 0.86, "high_y": 0.86, "dir": "+x", "is_bridge": true, "visual": "ruler"},
		# 11. Book Steps climb: Kitchen floor -> Breakfast Dining Table (0 -> 0.72)
		{"x": 5.97, "z": 8.30, "w": 1.60, "d": 0.96, "low_y": 0.0, "high_y": 0.72, "dir": "+x", "is_bridge": false, "visual": "book_steps"},
		# 12. Binder step-up: Breakfast Dining Table (0.72) -> Butcher-Block Island (0.86)
		{"x": 7.40, "z": 7.0725, "w": 0.96, "d": 1.195, "low_y": 0.72, "high_y": 0.86, "dir": "-z", "is_bridge": false, "visual": "binder"},
		# 13. Skateboard climb: Kitchen floor -> North Breakfast Coffee Table (0 -> 0.42)
		{"x": 6.00, "z": 3.30, "w": 1.40, "d": 0.82, "low_y": 0.0, "high_y": 0.42, "dir": "+x", "is_bridge": false, "visual": "skateboard"},
		# 14. Book Steps step-up: North Coffee Table (0.42) -> Butcher-Block Island (0.86)
		{"x": 7.40, "z": 4.4175, "w": 0.96, "d": 1.415, "low_y": 0.42, "high_y": 0.86, "dir": "+z", "is_bridge": false, "visual": "book_steps"},

		# --- Zone 3: Lounge Sky-Loop, East Drafting Extension & 138cm Loft Bed Summit ---
		# 15. Skateboard climb: Lounge floor -> Lounge Coffee Table (0 -> 0.42)
		{"x": 2.80, "z": -9.20, "w": 1.40, "d": 0.82, "low_y": 0.0, "high_y": 0.42, "dir": "+x", "is_bridge": false, "visual": "skateboard"},
		# 16. Binder step-up: Lounge Coffee Table (0.42) -> Entertainment TV Console (0.56)
		{"x": 4.20, "z": -10.33, "w": 0.90, "d": 1.44, "low_y": 0.42, "high_y": 0.56, "dir": "-z", "is_bridge": false, "visual": "binder"},
		# 17. Book Steps step-up: Lounge Coffee Table (0.42) -> East Lounge Desk #5 (0.76)
		{"x": 5.55, "z": -9.20, "w": 1.30, "d": 0.82, "low_y": 0.42, "high_y": 0.76, "dir": "+x", "is_bridge": false, "visual": "book_steps"},
		# 18. Ruler Sky-Bridge: East Lounge Desk #5 <-> Overlook Desk #6 (0.76 -> 0.76)
		{"x": 6.62, "z": -7.51, "w": 0.84, "d": 1.78, "low_y": 0.76, "high_y": 0.76, "dir": "+z", "is_bridge": true, "visual": "ruler"},
		# 19. Binder step-up: Overlook Desk #6 (0.76) -> East Architect Drafting Table (0.88)
		{"x": 6.62, "z": -5.2025, "w": 0.90, "d": 1.155, "low_y": 0.76, "high_y": 0.88, "dir": "+z", "is_bridge": false, "visual": "binder"},
		# 20. Ironing Board climb: Alcove floor -> Alcove Desk #8 (0 -> 0.76)
		{"x": -5.60, "z": -2.97, "w": 0.90, "d": 1.90, "low_y": 0.0, "high_y": 0.76, "dir": "+z", "is_bridge": false, "visual": "ironing_board"},
		# 21. Ruler Sky-Bridge: Alcove Desk #8 <-> NW Writing Desk #7 (0.76 -> 0.76)
		{"x": -7.30, "z": -1.60, "w": 1.80, "d": 0.84, "low_y": 0.76, "high_y": 0.76, "dir": "-x", "is_bridge": true, "visual": "ruler"},
		# 22. Ironing Board summit climb: NW Writing Desk #7 (0.76) -> 90s College Loft Bed (1.38!)
		{"x": -9.00, "z": -2.985, "w": 0.90, "d": 1.93, "low_y": 0.76, "high_y": 1.38, "dir": "-z", "is_bridge": false, "visual": "ironing_board"},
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

	# Support multi-tier stepped colliders (display_pyramid), true Over-and-Under raised
	# tabletop colliders (under_clearance > 0), or full-height solid box colliders
	var uc := float(spec.get("under_clearance", 0.0))
	var stepped_tiers: Array = spec.get("stepped_tiers", [])
	if not stepped_tiers.is_empty():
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

	# Store Over-and-Under & spatial metadata on every furniture body
	body.set_meta("under_clearance", uc)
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
	if uc > 0.0:
		body.add_to_group("under_clearance_furniture")

	# Tag shakable furniture StaticBody3Ds so KatamariBall can detect, rattle & shake loot off them!
	if furn_id in SHAKABLE_FURNITURE:
		body.set_meta("shakable", true)
		body.set_meta("shake_cooldown_until", 0.0)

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

	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	var spawned: Array[PickupProp] = []
	var occupied: Array[Vector3] = [Vector3(SPAWN_XZ.x, SPAWN_XZ.y, 0.56)]

	# 1. Starter Micro-Ring right around Entryway Foyer spawn (-6.0, 9.4) — all 100% pickable at 12 cm start!
	var starter_ids := ["penny_coin", "battery_pack", "sticky_note", "arcade_token"]
	for i in range(14):
		var angle := (float(i) / 14.0) * TAU + rng.randf_range(-0.11, 0.11)
		var dist := rng.randf_range(0.62, 1.77)
		var pos := Vector2(SPAWN_XZ.x + cos(angle) * dist, SPAWN_XZ.y + sin(angle) * dist)
		if not _overlaps_wall(pos, 0.22) and not _overlaps_furniture_or_ramp(pos, 0.16):
			var prop := _spawn_one(starter_ids[i % starter_ids.size()], pos, rng.randf_range(0.0, TAU), 0.0)
			spawned.append(prop)
			occupied.append(Vector3(pos.x, pos.y, prop.collider_radius + 0.06))

	# 2. Hand-authored Entryway Drop, Breadcrumb Trails, Tabletop & Shelf-Hosted Loot,
	#    Secret Under-Furniture Stashes (`under_host = true`), Clutter Rings & Barricades
	# Format: [id, Vector2(x, z), yaw, surface_y] or [id, Vector2(x, z), yaw, 0.0, true] (219 synced 1:1 with Sprint 5 Map 1 in docs/maps.js)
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

		# --- Zone 1 Elevated: Gaming Study Island + Drafting Table Crown (0.42, 0.56, 0.76, 0.88, 0.65/1.05, 1.24) ---
		# Central Coffee Table (-6.00, 5.40, h=0.42)
		["penny_coin", Vector2(-6.42, 5.64), 0.2, 0.42],
		["paperclip_pile", Vector2(-6.12, 5.62), -0.15, 0.42],
		["tamagotchi", Vector2(-5.82, 5.62), 0.3, 0.42],
		["cassette_tape", Vector2(-5.52, 5.60), -0.2, 0.42],
		["soda_can", Vector2(-6.42, 5.20), 0.1, 0.42],
		["coffee_mug", Vector2(-5.56, 5.20), -0.4, 0.42],
		["donut_box", Vector2(-6.00, 5.22), 0.04, 0.42],
		# Central TV Console (-6.00, 3.39, h=0.56)
		["game_cartridge", Vector2(-6.44, 3.39), 0.2, 0.56],
		["ramen_cup", Vector2(-6.00, 3.39), 0.0, 0.56],
		["vhs_tape", Vector2(-5.56, 3.39), 0.1, 0.56],
		# West Study Desk #1 (-8.38, 5.40, yaw: PI/2, x:-8.80..-7.96, z:4.60..6.20, h=0.76)
		["paperclip_pile", Vector2(-8.56, 4.84), 0.2, 0.76],
		["sticky_note", Vector2(-8.18, 4.86), -0.2, 0.76],
		["floppy_disk", Vector2(-8.56, 5.24), 0.1, 0.76],
		["mouse_ball", Vector2(-8.18, 5.22), PI * 0.5, 0.76],
		["coffee_mug", Vector2(-8.56, 5.62), 0.4, 0.76],
		["stapler", Vector2(-8.18, 5.60), 0.1, 0.76],
		["desk_lamp", Vector2(-8.48, 6.00), PI * 0.5, 0.76],
		["trial_cd", Vector2(-8.14, 5.98), 0.3, 0.76],
		# East Study Desk #2 (-3.62, 5.40, yaw: -PI/2, x:-4.04..-3.20, z:4.60..6.20, h=0.76)
		["battery_pack", Vector2(-3.82, 4.84), 0.1, 0.76],
		["tamagotchi", Vector2(-3.42, 4.84), -0.2, 0.76],
		["soda_can", Vector2(-3.82, 5.24), 0.0, 0.76],
		["ramen_cup", Vector2(-3.42, 5.24), 0.3, 0.76],
		["cassette_tape", Vector2(-3.82, 5.64), -0.1, 0.76],
		["coffee_mug", Vector2(-3.42, 5.64), 0.4, 0.76],
		["desk_lamp", Vector2(-3.62, 6.00), 0.2, 0.76],
		# NW Study Desk #3 (-8.38, 2.20, yaw: 0, x:-9.18..-7.58, z:1.78..2.62, h=0.76)
		["sticky_note", Vector2(-8.90, 2.38), 0.1, 0.76],
		["game_cartridge", Vector2(-8.38, 2.38), -0.2, 0.76],
		["trial_cd", Vector2(-7.86, 2.38), 0.25, 0.76],
		["keyboard_90s", Vector2(-8.38, 2.00), 0.0, 0.76],
		["lava_lamp", Vector2(-7.82, 2.00), -0.3, 0.76],
		# NE Study Desk #4 (-3.62, 2.20, yaw: 0, x:-4.42..-2.82, z:1.78..2.62, h=0.76)
		["paperclip_pile", Vector2(-4.14, 2.38), 0.0, 0.76],
		["mouse_ball", Vector2(-3.62, 2.38), 0.1, 0.76],
		["soda_can", Vector2(-3.10, 2.38), 0.0, 0.76],
		["donut_box", Vector2(-3.96, 2.00), 0.15, 0.76],
		["desk_phone", Vector2(-3.26, 2.00), -0.1, 0.76],
		# Zone 1 Architect Drafting Table Crown (-6.00, 2.10, x:-6.925..-5.075, z:1.575..2.625, h=0.88)
		["desk_lamp", Vector2(-6.62, 1.84), 0.2, 0.88],
		["donut_box", Vector2(-6.00, 1.86), -0.05, 0.88],
		["lava_lamp", Vector2(-5.36, 1.84), 0.1, 0.88],
		["paperclip_pile", Vector2(-6.54, 2.38), 0.25, 0.88],
		["tamagotchi", Vector2(-6.00, 2.38), -0.15, 0.88],
		["game_cartridge", Vector2(-5.46, 2.38), 0.1, 0.88],
		# West Bookshelf (-11.58, 5.40) + File Cabinet Top (-11.45, 8.20, h=1.24)
		["penny_coin", Vector2(-11.58, 4.96), 0.1, 0.65],
		["cassette_tape", Vector2(-11.58, 5.40), -0.2, 0.65],
		["vhs_tape", Vector2(-11.58, 5.84), 0.15, 1.05],
		["tamagotchi", Vector2(-11.58, 5.18), 0.2, 1.05],
		["lava_lamp", Vector2(-11.45, 8.20), 0.2, 1.24],

		# --- Zone 1 Secret UNDER-FURNITURE Stashes (`under_host = true`, `surface_y = 0.0`) ---
		# Under Central Coffee Table (-6.00, 5.40, under_clearance: 0.34)
		["penny_coin", Vector2(-6.38, 5.56), 0.1, 0.0, true],
		["paperclip_pile", Vector2(-5.62, 5.56), -0.2, 0.0, true],
		["tamagotchi", Vector2(-6.36, 5.22), 0.3, 0.0, true],
		["cassette_tape", Vector2(-5.62, 5.22), -0.1, 0.0, true],
		# Under West Study Desk #1 (-8.38, 5.40, under_clearance: 0.66)
		["pc_tower", Vector2(-8.38, 5.76), PI * 0.5, 0.0, true],
		["paperclip_pile", Vector2(-8.38, 5.24), 0.2, 0.0, true],
		["tamagotchi", Vector2(-8.38, 4.90), -0.15, 0.0, true],
		# Under East Study Desk #2 (-3.62, 5.40, under_clearance: 0.66)
		["donut_box", Vector2(-3.62, 5.76), 0.1, 0.0, true],
		["cassette_tape", Vector2(-3.62, 5.26), -0.2, 0.0, true],
		["game_cartridge", Vector2(-3.62, 4.92), 0.25, 0.0, true],
		# Under NW Study Desk #3 (-8.38, 2.20, under_clearance: 0.66)
		["game_cartridge", Vector2(-8.72, 2.20), 0.15, 0.0, true],
		["tamagotchi", Vector2(-8.04, 2.20), -0.2, 0.0, true],
		# Under NE Study Desk #4 (-3.62, 2.20, under_clearance: 0.66)
		["cassette_tape", Vector2(-3.96, 2.20), -0.1, 0.0, true],
		["paperclip_pile", Vector2(-3.28, 2.20), 0.2, 0.0, true],
		# Under Zone 1 Architect Drafting Table (-6.00, 2.10, under_clearance: 0.74)
		["pc_tower", Vector2(-6.46, 2.10), 0.0, 0.0, true],
		["donut_box", Vector2(-5.54, 2.10), 0.12, 0.0, true],
		["tamagotchi", Vector2(-6.00, 1.82), -0.2, 0.0, true],
		["game_cartridge", Vector2(-6.00, 2.38), 0.18, 0.0, true],
		["paperclip_pile", Vector2(-6.00, 2.10), 0.05, 0.0, true],

		# --- Zone 1 Floor Trails & Clutter ---
		["sneaker", Vector2(-7.35, 10.75), 0.28, 0.0],
		["sneaker", Vector2(-6.70, 10.85), -0.18, 0.0],
		["rent_bill", Vector2(-5.85, 10.65), 0.15, 0.0],
		["rent_bill", Vector2(-5.30, 10.82), -0.22, 0.0],
		["magazine_pile", Vector2(-6.00, 10.25), 0.12, 0.0],
		["textbook", Vector2(-8.60, 10.85), 0.08, 0.0],
		# Trail straight from spawn (-6.0, 9.4) up the Skateboard ramp (z=7.21)
		["penny_coin", Vector2(-6.00, 8.75), 0.0, 0.0],
		["paperclip_pile", Vector2(-6.20, 8.38), -0.25, 0.0],
		["tamagotchi", Vector2(-5.80, 8.38), 0.2, 0.0],
		["battery_pack", Vector2(-6.00, 8.00), 0.4, 0.0],
		["cassette_tape", Vector2(-6.22, 7.64), 0.15, 0.0],
		["game_cartridge", Vector2(-5.78, 7.64), -0.3, 0.0],
		# Trail east from Gaming Island toward Galley Kitchen Gate 1 (x = 1.5)
		["penny_coin", Vector2(-2.50, 5.80), 0.1, 0.0],
		["sticky_note", Vector2(-1.90, 5.80), -0.2, 0.0],
		["floppy_disk", Vector2(-1.30, 5.80), 0.3, 0.0],
		["trial_cd", Vector2(-0.70, 5.80), -0.1, 0.0],
		["magazine_pile", Vector2(-0.05, 5.80), 0.15, 0.0],
		["soda_can", Vector2(0.65, 5.80), 0.0, 0.0],
		# Room floor scatter
		["magazine_pile", Vector2(-3.30, 10.05), 0.2, 0.0],
		["vhs_tape", Vector2(-2.55, 10.05), -0.15, 0.0],
		["soda_can", Vector2(-1.90, 10.12), 0.0, 0.0],
		["textbook", Vector2(-0.85, 10.55), 0.18, 0.0],
		["trash_bin", Vector2(-10.35, 4.55), 0.2, 0.0],
		["trash_bin", Vector2(-0.40, 2.10), -0.15, 0.0],
		["sneaker", Vector2(-10.20, 6.95), 0.3, 0.0],
		["textbook", Vector2(-10.20, 3.15), 0.1, 0.0],
		["vhs_tape", Vector2(-1.60, 3.55), 0.1, 0.0],
		["ramen_cup", Vector2(-2.20, 7.45), 0.0, 0.0],
		["soda_can", Vector2(-1.75, 7.70), 0.5, 0.0],
		["vhs_tape", Vector2(-8.60, 8.65), -0.1, 0.0],
		["textbook", Vector2(-3.40, 8.60), 0.4, 0.0],
		["magazine_pile", Vector2(-1.60, 1.45), 0.15, 0.0],
		["vhs_tape", Vector2(-6.00, 0.95), -0.15, 0.0],

		# --- Zone 2 Elevated: Rolling Butcher-Block Kitchen Island (0.86) + Linked Counters (0.86), Dining (0.72), Breakfast Table (0.42), Bookshelf ---
		# Butcher-Block Island (7.40, 5.80, x:6.55..8.25, z:5.125..6.475, h=0.86)
		["donut_box", Vector2(7.12, 5.56), 0.1, 0.86],
		["ramen_cup", Vector2(7.86, 5.50), 0.2, 0.86],
		["coffee_mug", Vector2(7.90, 6.08), -0.3, 0.86],
		["soda_can", Vector2(6.92, 6.14), 0.0, 0.86],
		["playdebt_console", Vector2(7.40, 6.12), 0.15, 0.86],
		# East Kitchen Counter (11.40, 5.80, yaw:-PI/2, x:10.97..11.83, z:4.60..7.00, h=0.86)
		["microwave", Vector2(11.40, 5.05), -PI * 0.5, 0.86],
		["donut_box", Vector2(11.35, 5.75), 0.2, 0.86],
		["coffee_mug", Vector2(11.35, 6.20), -0.3, 0.86],
		["soda_can", Vector2(11.35, 6.65), 0.0, 0.86],
		# South-East Kitchen Counter (9.20, 11.40, x:8.00..10.40, z:10.97..11.83, h=0.86)
		["printer_inkjet", Vector2(9.75, 11.40), PI, 0.86],
		["desk_lamp", Vector2(8.55, 11.40), PI, 0.86],
		["ramen_cup", Vector2(9.15, 11.25), 0.2, 0.86],
		# Breakfast Dining Table (7.40, 8.30, x:6.77..8.03, z:7.67..8.93, h=0.72)
		["pizza_box", Vector2(7.36, 8.30), 0.15, 0.72],
		["soda_can", Vector2(6.96, 7.94), 0.0, 0.72],
		["coffee_mug", Vector2(7.80, 8.64), -0.4, 0.72],
		["ramen_cup", Vector2(7.80, 7.94), 0.2, 0.72],
		# North Kitchen Coffee Table (7.40, 3.30, x:6.70..8.10, z:2.89..3.71, h=0.42)
		["donut_box", Vector2(7.12, 3.30), 0.12, 0.42],
		["ramen_cup", Vector2(7.72, 3.48), 0.0, 0.42],
		["soda_can", Vector2(7.88, 3.12), 0.2, 0.42],
		["rent_bill", Vector2(7.56, 3.12), -0.25, 0.42],
		# Kitchen Bookshelf (3.60, 0.65)
		["ramen_cup", Vector2(3.20, 0.65), 0.1, 0.65],
		["coffee_mug", Vector2(3.60, 0.65), -0.2, 0.65],
		["soda_can", Vector2(4.00, 0.65), 0.2, 1.05],
		["cassette_tape", Vector2(3.40, 0.65), 0.0, 1.05],

		# --- Zone 2 Secret UNDER-FURNITURE Stashes (`under_host = true`, `surface_y = 0.0`) ---
		# Under Breakfast Dining Table (7.40, 8.30, under_clearance: 0.64)
		["shopping_basket", Vector2(7.08, 8.30), 0.2, 0.0, true],
		["donut_box", Vector2(7.72, 8.30), -0.15, 0.0, true],
		["cassette_tape", Vector2(7.40, 8.66), 0.1, 0.0, true],
		# Under North Kitchen Coffee Table (7.40, 3.30, under_clearance: 0.34)
		["paperclip_pile", Vector2(7.10, 3.30), 0.2, 0.0, true],
		["tamagotchi", Vector2(7.70, 3.30), -0.15, 0.0, true],

		# --- Zone 2 Floor Trail & Clutter ---
		["penny_coin", Vector2(2.55, 5.80), 0.0, 0.0],
		["soda_can", Vector2(3.20, 5.80), 0.2, 0.0],
		["magazine_pile", Vector2(3.90, 5.80), -0.15, 0.0],
		["trash_bin", Vector2(10.45, 3.80), 0.15, 0.0],
		["trash_bin", Vector2(7.20, 11.20), -0.2, 0.0],
		["shopping_basket", Vector2(3.40, 7.80), 0.25, 0.0],
		["ramen_cup", Vector2(4.10, 7.80), -0.2, 0.0],
		["pizza_box", Vector2(9.60, 8.60), 0.15, 0.0],
		["soda_can", Vector2(10.60, 9.20), 0.0, 0.0],
		["cardboard_box", Vector2(10.60, 2.60), -PI * 0.5, 0.0],
		["crt_monitor", Vector2(8.80, 1.60), -0.2, 0.0],
		["cardboard_box", Vector2(2.85, 10.65), 0.0, 0.0],
		["keyboard_90s", Vector2(4.40, 10.40), PI * 0.5, 0.0],
		["pc_tower", Vector2(9.80, 7.50), -PI * 0.5, 0.0],

		# --- Zone 3 Elevated: 138cm Loft Bed Summit + Lounge Sky-Loop + East Drafting Table + Desks + Bookshelves ---
		# 90s College Loft Bed Rooftop (-9.00, -4.60, x:-10.10..-7.90, z:-5.25..-3.95, h=1.38!)
		["lava_lamp", Vector2(-9.76, -4.90), 0.1, 1.38],
		["playdebt_console", Vector2(-9.00, -4.90), 0.0, 1.38],
		["donut_box", Vector2(-8.26, -4.90), -0.15, 1.38],
		["tamagotchi", Vector2(-9.68, -4.28), 0.25, 1.38],
		["game_cartridge", Vector2(-9.00, -4.28), 0.0, 1.38],
		["cassette_tape", Vector2(-8.32, -4.28), -0.2, 1.38],
		# East Architect Drafting Table (6.62, -4.10, x:5.695..7.545, z:-4.625..-3.575, h=0.88)
		["printer_inkjet", Vector2(6.12, -4.28), 0.0, 0.88],
		["desk_lamp", Vector2(7.14, -4.28), -0.2, 0.88],
		["donut_box", Vector2(6.62, -3.86), 0.1, 0.88],
		["cassette_tape", Vector2(6.02, -3.82), 0.15, 0.88],
		["paperclip_pile", Vector2(7.22, -3.82), -0.1, 0.88],
		# Lounge Coffee Table (4.20, -9.20, h=0.42)
		["playdebt_console", Vector2(4.20, -9.20), 0.0, 0.42],
		["game_cartridge", Vector2(3.74, -9.10), 0.2, 0.42],
		["soda_can", Vector2(4.68, -9.06), 0.0, 0.42],
		["trial_cd", Vector2(4.62, -9.42), -0.3, 0.42],
		# Entertainment TV Console (4.20, -11.35, h=0.56)
		["boombox", Vector2(4.20, -11.35), 0.0, 0.56],
		["vhs_tape", Vector2(3.74, -11.35), 0.2, 0.56],
		["lava_lamp", Vector2(4.66, -11.35), -0.15, 0.56],
		# East Lounge Desk #5 (6.62, -9.20, yaw:-PI/2, x:6.20..7.04, z:-10.00..-8.40, h=0.76)
		["crt_monitor", Vector2(6.62, -9.58), -PI * 0.5, 0.76],
		["keyboard_90s", Vector2(6.62, -9.02), -PI * 0.5, 0.76],
		["desk_lamp", Vector2(6.62, -8.62), 0.3, 0.76],
		# Overlook Desk #6 (6.62, -6.20, yaw:0, x:5.82..7.42, z:-6.62..-5.78, h=0.76)
		["boombox", Vector2(6.26, -6.20), 0.1, 0.76],
		["playdebt_console", Vector2(6.94, -6.20), -0.1, 0.76],
		["soda_can", Vector2(7.26, -6.02), 0.0, 0.76],
		# NW Writing Desk #7 (-9.00, -1.60, x:-9.80..-8.20, z:-2.02..-1.18, h=0.76)
		["crt_monitor", Vector2(-9.14, -1.72), 0.0, 0.76],
		["keyboard_90s", Vector2(-8.90, -1.36), 0.0, 0.76],
		["desk_lamp", Vector2(-9.60, -1.55), 0.15, 0.76],
		["coffee_mug", Vector2(-8.40, -1.50), 0.2, 0.76],
		# NW Alcove Desk #8 (-5.60, -1.60, x:-6.40..-4.80, z:-2.02..-1.18, h=0.76)
		["printer_inkjet", Vector2(-5.92, -1.60), 0.0, 0.76],
		["vhs_tape", Vector2(-5.24, -1.42), 0.2, 0.76],
		["ramen_cup", Vector2(-5.18, -1.80), -0.1, 0.76],
		# Zone 3 Bookshelves
		["vhs_tape", Vector2(-11.58, -5.60), 0.1, 0.65],
		["magazine_pile", Vector2(-11.58, -5.20), -0.1, 0.65],
		["trial_cd", Vector2(-11.58, -4.80), 0.2, 1.05],
		["vhs_tape", Vector2(11.58, -6.00), -0.1, 0.65],
		["soda_can", Vector2(11.58, -5.60), 0.0, 0.65],
		["coffee_mug", Vector2(11.58, -5.20), 0.3, 1.05],

		# --- Zone 3 Secret UNDER-FURNITURE Stashes (`under_host = true`, `surface_y = 0.0`) ---
		# Under 90s College Loft Bed Dorm Cave (-9.00, -4.60, under_clearance: 0.96!)
		["pc_tower", Vector2(-9.62, -4.85), 0.1, 0.0, true],
		["lava_lamp", Vector2(-8.36, -4.85), -0.1, 0.0, true],
		["donut_box", Vector2(-9.00, -4.88), 0.08, 0.0, true],
		["game_cartridge", Vector2(-9.56, -4.28), 0.2, 0.0, true],
		["tamagotchi", Vector2(-9.00, -4.28), -0.15, 0.0, true],
		["cassette_tape", Vector2(-8.44, -4.28), 0.12, 0.0, true],
		["penny_coin", Vector2(-9.00, -4.56), 0.0, 0.0, true],
		# Under East Architect Drafting Table (6.62, -4.10, under_clearance: 0.74)
		["pc_tower", Vector2(6.10, -4.10), 0.0, 0.0, true],
		["printer_inkjet", Vector2(7.14, -4.10), 0.1, 0.0, true],
		["lava_lamp", Vector2(6.62, -4.34), -0.1, 0.0, true],
		["game_cartridge", Vector2(6.62, -3.86), 0.2, 0.0, true],
		["cassette_tape", Vector2(6.62, -4.10), -0.2, 0.0, true],

		# --- Zone 3 Floor Vignettes & Climax Futons ---
		["magazine_pile", Vector2(2.20, -7.50), 0.18, 0.0],
		["ramen_cup", Vector2(5.65, -10.45), -0.15, 0.0],
		["vhs_tape", Vector2(2.80, -10.45), 0.12, 0.0],
		["trash_bin", Vector2(7.90, -7.60), -0.2, 0.0],
		["trash_bin", Vector2(-10.60, -2.80), 0.1, 0.0],
		["office_chair", Vector2(-6.80, -6.20), PI, 0.0],
		["futon_bed", Vector2(-8.4, -8.8), 0.0, 0.0],
		["nightstand", Vector2(-10.4, -8.8), 0.0, 0.0],
		["nightstand", Vector2(-6.4, -8.8), 0.0, 0.0],
		["sneaker", Vector2(-8.8, -7.2), 0.25, 0.0],
		["sneaker", Vector2(-8.1, -7.2), -0.2, 0.0],
		["crt_tv", Vector2(-5.4, -7.4), PI * 0.5, 0.0],
		["crt_tv", Vector2(1.4, -11.0), 0.0, 0.0],
		["crt_tv", Vector2(7.4, -11.0), 0.0, 0.0],
		["nightstand", Vector2(0.0, -10.8), 0.0, 0.0],
		["nightstand", Vector2(9.8, -11.2), 0.0, 0.0],
		["futon_bed", Vector2(9.8, -8.8), -PI * 0.5, 0.0],
		["crt_tv", Vector2(10.2, -2.4), -PI * 0.5, 0.0],
		["nightstand", Vector2(8.2, -1.8), 0.0, 0.0],
		["magazine_pile", Vector2(-4.6, -8.6), 0.2, 0.0],
		["pizza_box", Vector2(9.4, -5.6), -0.2, 0.0],
	]
	for fp in fixed:
		var id: String = fp[0]
		var xz: Vector2 = fp[1]
		var yaw: float = fp[2]
		var is_under: bool = fp.size() > 4 and bool(fp[4])
		var sy: float = 0.0 if is_under else float(fp[3])
		var prop := _spawn_one(id, xz, yaw, sy, is_under)
		spawned.append(prop)
		if sy < 0.05:
			occupied.append(Vector3(xz.x, xz.y, prop.collider_radius + (0.12 if is_under else 0.18)))

	# 3. Dense Lived-In Zone-Scoped Clusters tuned for Sprint 5 pacing (12 -> 65 cm Quota, 95 cm S-Rank, 210s)
	var zones := [
		# Zone 1: Entryway & Gaming Study Island perimeter micro scatter (145 items)
		[Vector4(-10.8, 0.6, 1.0, 10.6), [
			["penny_coin", 12], ["paperclip_pile", 11], ["tamagotchi", 9], ["battery_pack", 9],
			["sticky_note", 11], ["cassette_tape", 9], ["floppy_disk", 8], ["game_cartridge", 8],
			["exposure_buck", 8], ["trial_cd", 7], ["mouse_ball", 7], ["coffee_mug", 6],
			["stapler", 6], ["soda_can", 6], ["ramen_cup", 5], ["magazine_pile", 5],
			["desk_phone", 3], ["rent_bill", 4], ["donut_box", 4], ["vhs_tape", 4],
			["desk_lamp", 2], ["sneaker", 2],
		]],
		# Zone 2: Galley Kitchenette scatter (68 items)
		[Vector4(2.4, 10.4, 1.4, 10.4), [
			["penny_coin", 5], ["paperclip_pile", 5], ["cassette_tape", 4], ["soda_can", 7],
			["ramen_cup", 7], ["coffee_mug", 6], ["donut_box", 5], ["magazine_pile", 5],
			["rent_bill", 4], ["shopping_basket", 4], ["pizza_box", 3], ["trash_bin", 3],
			["cardboard_box", 3], ["printer_inkjet", 2], ["crt_monitor", 2], ["playdebt_console", 3],
		]],
		# Zone 3: Loft Alcove & Lounge Sky-Loop
		[Vector4(-10.4, 10.4, -10.4, -1.6), [
			["tamagotchi", 4], ["cassette_tape", 4], ["game_cartridge", 4], ["magazine_pile", 5],
			["vhs_tape", 5], ["soda_can", 4], ["donut_box", 4], ["desk_lamp", 3],
			["lava_lamp", 4], ["pc_tower", 3], ["printer_inkjet", 3], ["pizza_box", 3],
			["cardboard_box", 3], ["crt_monitor", 3], ["microwave", 4], ["boombox", 4],
			["office_chair", 5], ["water_cooler", 2], ["crt_tv", 2], ["nightstand", 2],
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


func _spawn_one(id: String, xz: Vector2, yaw: float, surface_y: float = 0.0, under_host: bool = false) -> PickupProp:
	var prop := PickupProp.new()
	prop.setup(id)
	prop.position = Vector3(xz.x, surface_y + prop.y_offset, xz.y)
	prop.rotation.y = yaw
	if under_host:
		prop.set_meta("under_host", true)
	props_root.add_child(prop)
	return prop
