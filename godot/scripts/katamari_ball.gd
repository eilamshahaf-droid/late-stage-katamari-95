class_name KatamariBall
extends CharacterBody3D
## Weighted Katamari sphere controller synced with Sprint 5 docs/game.js:
## - 12 cm tiny starting diameter (start_radius = 0.06) with cubic volume growth.
## - Nimble micro-scale speed curve (base_max_speed = 4.35, 0.76 + r * 1.15),
##   weighty mass-scaled acceleration ramp (2.05 -> 1.48 m/s^2), silky rolling
##   coast (decel = 1.45), crisp counter-steer braking (brake_decel = 4.6),
##   pow(mag, 1.55) analog curve, and DASH boost (Space/Shift/ui_accept).
## - True Over-and-Under Clearance Tracking: roll freely underneath desks,
##   coffee/dining tables, drafting worktables, conference tables, loft beds, and
##   mall arch kiosks to scoop hidden `under_host` stashes with smooth camera duck.
## - Dynamic Furniture Bump-to-Shake: bump (>= 1.45 m/s) or dash into shakable
##   desks, bookshelves, counters, islands, loft beds, drafting/conference tables,
##   and kiosks to rattle them for 0.26s and launch 1-3 (up to 4 when dashing!)
##   tabletop/shelf props tumbling to the floor (ignoring under_host stashes) with
##   ZERO self-scatter penalty.
## - Forgiving normal-velocity impact tiers: slow brush slides (0 loss), medium
##   bump (< 4.4 m/s) bounces cleanly (0 loss), high-speed head-on slam triggers
##   45ms hitstop + max 1-item scatter on walls/furniture/oversized props!
## - Generous vertical climbing (54 deg max slope, 0.16m floor snap, subtle
##   ramp/bridge centering assist) + Sprint 5 +25s checkpoint overtime bonus.

signal size_changed(new_diameter_m: float, item_count: int)
signal item_picked_up(prop: PickupProp, new_diameter_m: float)
signal items_knocked_loose(count: int, impact_strength: float)
signal bumped_obstacle(impact_strength: float)
signal furniture_shaken(furniture_name: String, dropped_count: int)
signal under_furniture_changed(is_under: bool, furniture_name: String, clearance: float)

const SPAWN_XZ := Vector2(-6.0, 9.4)
const CHECKPOINT_OVERTIME_BONUS_SEC := 25.0
const SHAKABLE_FURNITURE_TYPES := [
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
const FURN_SHORT_LABELS: Dictionary = {
	"study_desk": "Study Desk",
	"bookshelf": "Bookshelf",
	"kitchen_counter": "Kitchen Counter",
	"kitchen_island": "Kitchen Island",
	"display_pyramid": "Display Pyramid",
	"dining_table": "Table",
	"tv_stand": "TV Stand",
	"coffee_table": "Coffee Table",
	"file_cabinet": "File Cabinet",
	"vhs_shelf": "VHS Rack",
	"loft_bed": "Loft Bed",
	"conference_table": "Boardroom Table",
	"mall_arch_kiosk": "Mall Kiosk",
	"drafting_table": "Worktable",
}

@export var start_radius: float = 0.06       # 12 cm tiny starting diameter
@export var max_radius: float = 1.65         # 330 cm cap
@export var base_max_speed: float = 4.35
@export var base_accel: float = 2.05
@export var deceleration: float = 1.45
@export var brake_decel: float = 4.6
@export var gravity: float = 18.0
@export var brush_impact_max: float = 2.2
@export var slam_impact_min: float = 4.4
@export var hitstop_duration: float = 0.045
@export var dash_cooldown_sec: float = 3.0
@export var dash_active_duration: float = 0.38
@export var shake_impact_min: float = 1.45
@export var shake_cooldown_sec: float = 1.1
@export var shake_anim_duration: float = 0.26
@export var checkpoint_overtime_bonus_sec: float = CHECKPOINT_OVERTIME_BONUS_SEC
@export var room_half_size: float = 12.0

var current_radius: float = 0.06
var attached_props: Array[PickupProp] = []
var world_props: Array[PickupProp] = []
var props_container: Node3D = null
var camera_rig: Node3D = null
var steer_input: Vector2 = Vector2.ZERO
var controls_enabled: bool = true
var dash_cooldown: float = 0.0
var dash_active_timer: float = 0.0
var is_under_furniture: bool = false
var under_furniture_name: String = ""
var under_furniture_clearance: float = 0.0

var _bump_cooldown: float = 0.0
var _hitstop_timer: float = 0.0
var _shift_was_down: bool = false
var _was_on_floor: bool = true
var _current_climb_body: StaticBody3D = null
var _collision_shape: CollisionShape3D = null
var _sphere_shape: SphereShape3D = null
var _ball_visual: Node3D = null
var _core_mesh: MeshInstance3D = null
var _horiz_vel: Vector3 = Vector3.ZERO
var _vertical_vel: float = 0.0
var _shaking_furniture: Array[Dictionary] = []
var _shaken_props: Array[Dictionary] = []


func _ready() -> void:
	collision_layer = 1
	collision_mask = 1 | 2 # Collide with walls/floor/furniture/ramps (1) and oversized props (2)
	up_direction = Vector3.UP
	floor_max_angle = deg_to_rad(54.0)
	floor_snap_length = 0.16
	floor_stop_on_slope = false
	floor_constant_speed = true

	current_radius = start_radius

	_collision_shape = CollisionShape3D.new()
	_sphere_shape = SphereShape3D.new()
	_sphere_shape.radius = current_radius
	_collision_shape.shape = _sphere_shape
	add_child(_collision_shape)

	_ball_visual = Node3D.new()
	_ball_visual.name = "BallVisual"
	add_child(_ball_visual)

	_core_mesh = MeshInstance3D.new()
	var sphere_mesh := SphereMesh.new()
	sphere_mesh.radius = start_radius
	sphere_mesh.height = start_radius * 2.0
	sphere_mesh.radial_segments = 12
	sphere_mesh.rings = 8
	_core_mesh.mesh = sphere_mesh
	_core_mesh.material_override = PropCatalog.make_env_material(
		"res://assets/textures/katamari_core.png",
		Vector2(2.0, 2.0)
	)
	_ball_visual.add_child(_core_mesh)

	global_position = Vector3(SPAWN_XZ.x, current_radius, SPAWN_XZ.y)


func get_diameter() -> float:
	return current_radius * 2.0


func get_max_speed() -> float:
	return base_max_speed * (0.76 + current_radius * 1.15)


func get_speed_ratio() -> float:
	return minf(1.5, _horiz_vel.length() / maxf(1.0, get_max_speed()))


func is_dashing() -> bool:
	return dash_active_timer > 0.0


func trigger_dash() -> void:
	if not controls_enabled or dash_cooldown > 0.0:
		return
	dash_cooldown = dash_cooldown_sec
	dash_active_timer = dash_active_duration

	var input_vec := _resolve_steer_input()
	var cam_yaw := camera_rig.global_rotation.y if camera_rig != null else 0.0
	var dash_dir := Vector3.ZERO
	if input_vec.length() > 0.08:
		var forward := Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))
		var right := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
		dash_dir = (right * input_vec.x - forward * input_vec.y).normalized()
	elif _horiz_vel.length_squared() > 0.16:
		dash_dir = _horiz_vel.normalized()
	else:
		dash_dir = Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))

	var boost_spd := maxf(_horiz_vel.length() + 2.35, get_max_speed() * 1.46)
	_horiz_vel = dash_dir * boost_spd

	if camera_rig != null and camera_rig.has_method("add_shake"):
		camera_rig.add_shake(0.16)
	if OS.has_feature("mobile"):
		Input.vibrate_handheld(20)


func reset_ball() -> void:
	# Restore any rattling furniture visuals before resetting
	for entry in _shaking_furniture:
		_restore_furniture_transform(entry)
	_shaking_furniture.clear()
	_shaken_props.clear()

	attached_props.clear()
	for child in _ball_visual.get_children():
		if child != _core_mesh:
			child.queue_free()
	current_radius = start_radius
	_sphere_shape.radius = current_radius
	_horiz_vel = Vector3.ZERO
	_vertical_vel = 0.0
	velocity = Vector3.ZERO
	_bump_cooldown = 0.0
	_hitstop_timer = 0.0
	dash_cooldown = 0.0
	dash_active_timer = 0.0
	_was_on_floor = true
	_current_climb_body = null
	is_under_furniture = false
	under_furniture_name = ""
	under_furniture_clearance = 0.0
	global_position = Vector3(SPAWN_XZ.x, current_radius, SPAWN_XZ.y)
	_ball_visual.rotation = Vector3.ZERO
	size_changed.emit(get_diameter(), 0)


func _resolve_steer_input() -> Vector2:
	if not controls_enabled:
		return Vector2.ZERO
	var input_vec := steer_input
	if input_vec.length_squared() < 0.01:
		var kb := Input.get_vector("move_left", "move_right", "move_up", "move_down")
		if kb.length_squared() > 0.01:
			input_vec = kb
	if input_vec.length() > 1.0:
		input_vec = input_vec.normalized()
	return input_vec


func _physics_process(delta: float) -> void:
	if _bump_cooldown > 0.0:
		_bump_cooldown = maxf(0.0, _bump_cooldown - delta)
	if dash_cooldown > 0.0:
		dash_cooldown = maxf(0.0, dash_cooldown - delta)
	if dash_active_timer > 0.0:
		dash_active_timer = maxf(0.0, dash_active_timer - delta)

	_update_shaking_furniture(delta)
	_update_shaken_props(delta)

	# Brief hitstop freeze-frame on heavy head-on slams
	if _hitstop_timer > 0.0:
		_hitstop_timer = maxf(0.0, _hitstop_timer - delta)
		return

	# Check DASH input (ui_accept / Space / Shift)
	var shift_down := Input.is_key_pressed(KEY_SHIFT)
	if controls_enabled and (Input.is_action_just_pressed("ui_accept") or (shift_down and not _shift_was_down)):
		trigger_dash()
	_shift_was_down = shift_down

	# 1. Weighted Katamari momentum steering (analog curve + mass-scaled accel + carving inertia + coast)
	var input_vec := _resolve_steer_input()
	var raw_mag := minf(1.0, input_vec.length())
	var max_spd := get_max_speed()
	var size_t := clampf((current_radius - start_radius) / maxf(0.01, max_radius - start_radius), 0.0, 1.0)
	var cur_spd := _horiz_vel.length()
	var wish_dir := Vector3.ZERO

	if raw_mag > 0.02:
		var curved_mag := pow(raw_mag, 1.55)
		var cam_yaw := camera_rig.global_rotation.y if camera_rig != null else 0.0
		var forward := Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))
		var right := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
		wish_dir = (right * input_vec.x - forward * input_vec.y).normalized()

		var target_spd := max_spd * curved_mag
		var v_along := _horiz_vel.dot(wish_dir)
		var perp_vel := _horiz_vel - wish_dir * v_along

		# Slower, weightier acceleration ramp scaling down smoothly with size (2.05 -> 1.48 m/s^2)
		# Progressive build-up from standstill reaches cruising speed in ~2.4-2.8s of sustained pushing
		var speed_ratio := clampf(v_along / maxf(0.01, max_spd), 0.0, 1.0)
		var mass_accel := base_accel - size_t * 0.57
		var eff_accel := mass_accel * (0.68 + 0.32 * speed_ratio)

		var next_along := v_along
		if v_along < target_spd:
			var rate := brake_decel if v_along < 0.0 else eff_accel
			next_along = minf(target_spd, v_along + rate * delta)
		elif v_along > target_spd and dash_active_timer <= 0.0:
			next_along = maxf(target_spd, v_along - deceleration * delta)

		# Carving inertia: lateral velocity damping (3.4 - size_t * 0.55)
		var perp_len := perp_vel.length()
		if perp_len > 0.001:
			var carve_decel := (3.4 - size_t * 0.55) * delta
			if perp_len <= carve_decel:
				perp_vel = Vector3.ZERO
			else:
				perp_vel *= (perp_len - carve_decel) / perp_len

		_horiz_vel = perp_vel + wish_dir * next_along
	elif cur_spd > 0.001:
		# Silky natural rolling coast when steering is released
		var coast_loss := (deceleration + cur_spd * 0.08) * delta
		if cur_spd <= coast_loss:
			_horiz_vel = Vector3.ZERO
		else:
			_horiz_vel *= (cur_spd - coast_loss) / cur_spd

	# 1b. Gentle Bridge / Ramp Centering Assist (Sprint 4):
	# When rolling along an elevated yardstick bridge or sloped climb, subtly guide toward
	# the centerline so portrait thumbstick rolling stays breezy without fighting turns!
	if controls_enabled and _was_on_floor and _current_climb_body != null and is_instance_valid(_current_climb_body):
		var along_x := bool(_current_climb_body.get_meta("climb_along_x", false))
		var is_bridge := bool(_current_climb_body.get_meta("is_bridge", false))
		var climb_center: Vector2 = _current_climb_body.get_meta("climb_center", Vector2.ZERO)
		var half_lat := maxf(0.18, float(_current_climb_body.get_meta("climb_half_lat", 0.42)) * 0.72)
		var spd := _horiz_vel.length()
		if spd > 0.35:
			var ax := 1.0 if along_x else 0.0
			var az := 0.0 if along_x else 1.0
			var vel_align := absf(_horiz_vel.x * ax + _horiz_vel.z * az) / spd
			var steer_align := absf(wish_dir.x * ax + wish_dir.z * az) if raw_mag > 0.12 else 1.0
			if vel_align > 0.62 and steer_align > 0.58:
				var off := (global_position.z - climb_center.y) if along_x else (global_position.x - climb_center.x)
				var norm_off := clampf(off / half_lat, -1.0, 1.0)
				var guide_spd := 0.68 if is_bridge else 0.54
				var nudge := -norm_off * guide_spd * delta
				var lat_damp := maxf(0.0, 1.0 - 2.2 * delta)
				if along_x:
					global_position.z += nudge
					if off * _horiz_vel.z > 0.0:
						_horiz_vel.z *= lat_damp
				else:
					global_position.x += nudge
					if off * _horiz_vel.x > 0.0:
						_horiz_vel.x *= lat_damp

	# 2. Pre-move sweep: disable blockers on props we can already absorb so rolling feels buttery
	_check_props_interaction()

	# 3. Smooth gravity & move_and_slide for multi-level ramps, sky-bridges, tabletops & drops
	if not is_on_floor():
		_vertical_vel -= gravity * delta
	else:
		_vertical_vel = 0.0

	var pre_pos := global_position
	var pre_vert := _vertical_vel
	velocity = Vector3(_horiz_vel.x, _vertical_vel, _horiz_vel.z)
	move_and_slide()

	# Keep ball above base carpet floor as safety guard, while preserving elevation on ramps/tables
	if global_position.y < current_radius:
		global_position.y = current_radius
		if _vertical_vel < 0.0:
			_vertical_vel = 0.0

	var grounded_now := is_on_floor() or global_position.y <= current_radius + 0.005
	if grounded_now:
		if not _was_on_floor and -pre_vert > 1.6 and camera_rig != null and camera_rig.has_method("add_shake"):
			camera_rig.add_shake(minf(0.16, -pre_vert * 0.025))
		_vertical_vel = 0.0
	else:
		_vertical_vel = velocity.y
	_was_on_floor = grounded_now

	# 4. Handle horizontal wall/furniture/oversized-prop collisions + Dynamic Furniture Bump-to-Shake
	var best_into := 0.0
	var best_normal := Vector3.ZERO
	var best_shakable: StaticBody3D = null
	var best_shakable_into := -1.0
	var best_shakable_normal := Vector3.ZERO
	var next_climb_body: StaticBody3D = null

	for i in range(get_slide_collision_count()):
		var col := get_slide_collision(i)
		var raw_n := col.get_normal()
		var collider := col.get_collider()
		# Track elevated climb/bridge surfaces under the ball; ignore floor/ramp normals for horizontal impacts
		if raw_n.y > 0.55:
			if collider is StaticBody3D and bool((collider as StaticBody3D).get_meta("is_climb_surface", false)):
				next_climb_body = collider as StaticBody3D
			continue
		var n := Vector3(raw_n.x, 0.0, raw_n.z)
		if n.length_squared() > 0.01:
			n = n.normalized()
			var into := -_horiz_vel.dot(n)
			if collider is StaticBody3D:
				var sb := collider as StaticBody3D
				var f_type := str(sb.get_meta("furn_type", sb.get_meta("furniture_type", "")))
				var is_shakable := (sb.has_meta("shakable") and bool(sb.get_meta("shakable"))) or (f_type != "" and f_type in SHAKABLE_FURNITURE_TYPES)
				if is_shakable and into > best_shakable_into:
					best_shakable_into = into
					best_shakable_normal = n
					best_shakable = sb
			if into > best_into:
				best_into = into
				best_normal = n

	_current_climb_body = next_climb_body if grounded_now else null

	var shook_loot := 0
	var shook_any := false
	if controls_enabled and best_shakable != null:
		var dashing := is_dashing()
		if (best_shakable_into >= shake_impact_min or (dashing and best_shakable_into >= 0.25)) and _is_furniture_shake_ready(best_shakable):
			shook_loot = _shake_furniture(
				best_shakable,
				best_shakable_normal,
				maxf(best_shakable_into, 2.6 if dashing else best_shakable_into),
				dashing
			)
			shook_any = true

	if best_into > 0.02:
		if shook_loot > 0:
			# Rewarding tactile bounce with ZERO self-scatter penalty when shaking loot off furniture!
			var tangent_vel := _horiz_vel + best_shakable_normal * best_shakable_into
			tangent_vel.y = 0.0
			var bounce := clampf(best_shakable_into * 0.52, 1.25, 2.8)
			_horiz_vel = best_shakable_normal * bounce + tangent_vel * 0.52
			_bump_cooldown = maxf(_bump_cooldown, 0.24)
		elif shook_any and best_into < brush_impact_max:
			var tangent_vel := _horiz_vel + best_shakable_normal * best_shakable_into
			tangent_vel.y = 0.0
			_horiz_vel = best_shakable_normal * 1.15 + tangent_vel * 0.65
			_bump_cooldown = maxf(_bump_cooldown, 0.20)
		else:
			_handle_smart_impact(best_normal, best_into)

	# 4b. True Over-and-Under tracking: detect when the Katamari is tucked underneath tables,
	# desks, drafting worktables, conference tables, loft beds, or mall arch kiosks!
	_update_under_furniture_state()

	# Keep velocity synced with updated horizontal/vertical state for CameraRig look-ahead
	velocity = Vector3(_horiz_vel.x, _vertical_vel, _horiz_vel.z)

	# 5. Roll the visual sphere accurately from actual ground displacement
	var moved := global_position - pre_pos
	moved.y = 0.0
	var dist := moved.length()
	if dist > 0.0003 and current_radius > 0.03:
		var roll_axis := Vector3.UP.cross(moved.normalized())
		if roll_axis.length_squared() > 0.001:
			var angle := dist / current_radius
			_ball_visual.global_rotate(roll_axis.normalized(), angle)


func _get_under_furniture_label(furn_type: String, furn_name: String) -> String:
	match furn_type:
		"loft_bed":
			return "LOFT BED"
		"conference_table":
			return "BOARDROOM TABLE"
		"mall_arch_kiosk":
			return "MALL KIOSK"
		"drafting_table":
			return "WORKTABLE"
		"study_desk":
			return "STUDY DESK"
		"dining_table":
			return "DINING TABLE"
		"coffee_table":
			return "COFFEE TABLE"
		_:
			var short_lbl := str(FURN_SHORT_LABELS.get(furn_type, furn_name))
			return (short_lbl if short_lbl != "" else "FURNITURE").to_upper()


func _update_under_furniture_state() -> void:
	if not is_inside_tree():
		return
	var ball_bottom := global_position.y - current_radius
	var ball_top := global_position.y + current_radius
	var best_body: StaticBody3D = null
	var best_uc := INF

	for node in get_tree().get_nodes_in_group("under_clearance_furniture"):
		if not (node is StaticBody3D) or not is_instance_valid(node):
			continue
		var sb := node as StaticBody3D
		var uc := float(sb.get_meta("under_clearance", 0.0))
		if uc <= 0.0:
			continue
		var base_pos: Vector3 = sb.get_meta("base_pos", sb.global_position)
		var yaw := float(sb.get_meta("yaw", sb.global_rotation.y))
		var half_w := float(sb.get_meta("half_w", 0.65))
		var half_d := float(sb.get_meta("half_d", 0.42))
		var cos_y := cos(yaw)
		var sin_y := sin(yaw)
		var dx := global_position.x - base_pos.x
		var dz := global_position.z - base_pos.z
		var lx := dx * cos_y - dz * sin_y
		var lz := dx * sin_y + dz * cos_y

		if ball_top <= uc + 0.02 and ball_bottom < 0.14:
			if absf(lx) <= half_w + 0.02 and absf(lz) <= half_d + 0.02:
				if best_body == null or uc < best_uc:
					best_body = sb
					best_uc = uc
		elif is_under_furniture and ball_bottom < 0.14 and ball_top > uc + 0.02 and absf(lx) < half_w and absf(lz) < half_d:
			# Player just outgrew under_clearance while scooping loot underneath -> pop out gently with zero scatter!
			var dl := absf(lx + half_w)
			var dr := absf(half_w - lx)
			var dt_side := absf(lz + half_d)
			var db_side := absf(half_d - lz)
			var min_d := minf(minf(dl, dr), minf(dt_side, db_side))
			var lnx := 0.0
			var lnz := 0.0
			var pen := 0.0
			if min_d == dl:
				lnx = -1.0
				pen = dl + current_radius
			elif min_d == dr:
				lnx = 1.0
				pen = dr + current_radius
			elif min_d == dt_side:
				lnz = -1.0
				pen = dt_side + current_radius
			else:
				lnz = 1.0
				pen = db_side + current_radius
			var wx := lnx * cos_y + lnz * sin_y
			var wz := -lnx * sin_y + lnz * cos_y
			var wall_lim := room_half_size - current_radius - 0.05
			global_position.x = clampf(global_position.x + wx * (pen + 0.015), -wall_lim, wall_lim)
			global_position.z = clampf(global_position.z + wz * (pen + 0.015), -wall_lim, wall_lim)
			var out_spd := maxf(1.4, _horiz_vel.length() * 0.65)
			_horiz_vel = Vector3(wx * out_spd, 0.0, wz * out_spd)

	var next_under := best_body != null
	var next_name := ""
	var next_clearance := 0.0
	if best_body != null:
		var f_type := str(best_body.get_meta("furn_type", best_body.get_meta("furniture_type", "")))
		var f_name := str(best_body.get_meta("furn_name", best_body.get_meta("furniture_name", best_body.name)))
		next_name = _get_under_furniture_label(f_type, f_name)
		next_clearance = best_uc

	var changed := next_under != is_under_furniture or next_name != under_furniture_name
	is_under_furniture = next_under
	under_furniture_name = next_name
	under_furniture_clearance = next_clearance
	if changed:
		under_furniture_changed.emit(is_under_furniture, under_furniture_name, under_furniture_clearance)


func _is_furniture_shake_ready(body: StaticBody3D) -> bool:
	var now_sec := Time.get_ticks_msec() * 0.001
	var ready_at := float(body.get_meta("shake_cooldown_until", 0.0))
	return now_sec >= ready_at


func _shake_furniture(body: StaticBody3D, normal: Vector3, impact_into: float, dashing: bool) -> int:
	var now_sec := Time.get_ticks_msec() * 0.001
	body.set_meta("shake_cooldown_until", now_sec + shake_cooldown_sec)

	var base_pos: Vector3 = body.get_meta("base_pos", body.position)
	var yaw := float(body.get_meta("yaw", body.rotation.y))
	var half_w := float(body.get_meta("half_w", 0.65))
	var half_d := float(body.get_meta("half_d", 0.42))
	var furn_name := str(body.get_meta("furn_name", body.get_meta("furniture_name", body.name)))
	var mesh_root: Node3D = body.get_meta("mesh_root", null) as Node3D

	# Start 0.26s rattle animation on the furniture mesh (updating existing entry if already shaking)
	var shake_dir := Vector2(-normal.x, -normal.z)
	var updated_existing := false
	for entry in _shaking_furniture:
		if entry["body"] == body:
			entry["timer"] = shake_anim_duration
			entry["dir"] = shake_dir
			updated_existing = true
			break
	if not updated_existing:
		_shaking_furniture.append({
			"body": body,
			"mesh_root": mesh_root,
			"base_pos": base_pos,
			"yaw": yaw,
			"dir": shake_dir,
			"timer": shake_anim_duration,
		})

	if camera_rig != null and camera_rig.has_method("add_shake"):
		camera_rig.add_shake(0.22 if dashing else 0.14)
	if OS.has_feature("mobile"):
		Input.vibrate_handheld(22 if dashing else 14)

	# Gather unattached, non-flying props resting on tabletop/shelves (y > 0.15m),
	# safely ignoring under_host stashes tucked underneath furniture!
	var cos_y := cos(yaw)
	var sin_y := sin(yaw)
	var candidates: Array[Dictionary] = []
	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
			continue
		if bool(prop.get_meta("shaken_flying", false)):
			continue
		if bool(prop.get_meta("under_host", false)):
			continue
		if prop.global_position.y <= 0.15:
			continue
		var pdx := prop.global_position.x - base_pos.x
		var pdz := prop.global_position.z - base_pos.z
		var plx := pdx * cos_y - pdz * sin_y
		var plz := pdx * sin_y + pdz * cos_y
		if absf(plx) <= half_w + 0.25 and absf(plz) <= half_d + 0.25:
			var bdx := prop.global_position.x - global_position.x
			var bdz := prop.global_position.z - global_position.z
			candidates.append({
				"prop": prop,
				"plx": plx,
				"plz": plz,
				"dist_sq": bdx * bdx + bdz * bdz,
			})

	if candidates.is_empty():
		return 0

	# Closest props to the side the player bumped tumble off first!
	candidates.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return float(a["dist_sq"]) < float(b["dist_sq"]))
	var max_launch := 4 if dashing else (3 if impact_into >= 2.5 else (2 if impact_into >= 1.85 else 1))
	var launch_count := mini(candidates.size(), max_launch)

	for k in range(launch_count):
		var c: Dictionary = candidates[k]
		var prop: PickupProp = c["prop"]
		var plx := float(c["plx"])
		var plz := float(c["plz"])

		# Blend outward furniture normal toward the player + subtle fan spread so items scatter cleanly
		var to_p := Vector2(global_position.x - prop.global_position.x, global_position.z - prop.global_position.z)
		if to_p.length_squared() > 0.0001:
			to_p = to_p.normalized()
		else:
			to_p = Vector2(normal.x, normal.z)
		var dir2 := (Vector2(normal.x, normal.z) * 0.65 + to_p * 0.35)
		if dir2.length_squared() > 0.0001:
			dir2 = dir2.normalized()
		else:
			dir2 = Vector2(normal.x, normal.z)

		var fan_ang := (float(k) - float(launch_count - 1) * 0.5) * 0.34 + randf_range(-0.07, 0.07)
		var cos_f := cos(fan_ang)
		var sin_f := sin(fan_ang)
		var ux := dir2.x * cos_f - dir2.y * sin_f
		var uz := dir2.x * sin_f + dir2.y * cos_f

		# Compute local distance from prop to furniture exit edge along (ux, uz) so arc clears cleanly
		var lux := ux * cos_y - uz * sin_y
		var luz := ux * sin_y + uz * cos_y
		var dist_to_edge := 0.45
		var tx_edge := ((half_w if lux > 0.0 else -half_w) - plx) / lux if absf(lux) > 0.05 else 99.0
		var tz_edge := ((half_d if luz > 0.0 else -half_d) - plz) / luz if absf(luz) > 0.05 else 99.0
		var raw_edge := minf(tx_edge if tx_edge > 0.0 else 99.0, tz_edge if tz_edge > 0.0 else 99.0)
		if raw_edge < 5.0:
			dist_to_edge = maxf(0.10, raw_edge)

		# Parabolic velocity arc: clear furniture edge and land on floor near player
		var vy := randf_range(2.45, 3.60)
		var y0 := maxf(0.15, prop.global_position.y - prop.y_offset)
		var t_flight := (vy + sqrt(vy * vy + 2.0 * 16.5 * y0)) / 16.5
		var desired_dist := dist_to_edge + randf_range(0.48, 0.90) + prop.collider_radius
		var h_spd := clampf(desired_dist / maxf(0.24, t_flight), 1.55, 4.6)

		prop.set_blocker_enabled(false)
		prop.pop_cooldown = 0.16
		prop.set_meta("shaken_flying", true)

		_shaken_props.append({
			"prop": prop,
			"vel": Vector3(ux * h_spd, vy, uz * h_spd),
			"spin": Vector3(randf_range(-4.5, 4.5), randf_range(-4.5, 4.5), randf_range(-4.5, 4.5)),
			"host_pos": base_pos,
			"host_yaw": yaw,
			"host_half_w": half_w,
			"host_half_d": half_d,
		})

	furniture_shaken.emit(furn_name, launch_count)
	return launch_count


func _restore_furniture_transform(entry: Dictionary) -> void:
	var mesh_root: Node3D = entry.get("mesh_root", null) as Node3D
	if mesh_root != null and is_instance_valid(mesh_root):
		mesh_root.position = Vector3.ZERO
		mesh_root.rotation = Vector3.ZERO
	else:
		var body: StaticBody3D = entry.get("body", null) as StaticBody3D
		if body != null and is_instance_valid(body):
			body.position = entry["base_pos"]
			body.rotation = Vector3(0.0, float(entry["yaw"]), 0.0)


func _update_shaking_furniture(delta: float) -> void:
	var i := _shaking_furniture.size() - 1
	while i >= 0:
		var entry: Dictionary = _shaking_furniture[i]
		var body: StaticBody3D = entry["body"] as StaticBody3D
		if body == null or not is_instance_valid(body):
			_shaking_furniture.remove_at(i)
			i -= 1
			continue

		var timer := maxf(0.0, float(entry["timer"]) - delta)
		entry["timer"] = timer
		if timer > 0.0:
			var t := timer / maxf(0.01, shake_anim_duration)
			var osc := sin(t * PI * 6.0) * t
			var cross_osc := cos(t * PI * 5.0) * t
			var dir2: Vector2 = entry["dir"]
			var yaw := float(entry["yaw"])
			var mesh_root: Node3D = entry["mesh_root"] as Node3D
			var world_off := Vector3(
				dir2.x * osc * 0.055 - dir2.y * cross_osc * 0.025,
				absf(osc) * 0.028,
				dir2.y * osc * 0.055 + dir2.x * cross_osc * 0.025
			)
			if mesh_root != null and is_instance_valid(mesh_root):
				var cos_y := cos(yaw)
				var sin_y := sin(yaw)
				mesh_root.position = Vector3(
					world_off.x * cos_y - world_off.z * sin_y,
					world_off.y,
					world_off.x * sin_y + world_off.z * cos_y
				)
				mesh_root.rotation = Vector3(
					osc * 0.06 * dir2.y,
					osc * 0.032,
					-osc * 0.06 * dir2.x
				)
			else:
				var base_pos: Vector3 = entry["base_pos"]
				body.position = base_pos + world_off
				body.rotation = Vector3(
					osc * 0.06 * dir2.y,
					yaw + osc * 0.032,
					-osc * 0.06 * dir2.x
				)
		else:
			_restore_furniture_transform(entry)
			_shaking_furniture.remove_at(i)
		i -= 1


func _update_shaken_props(delta: float) -> void:
	var wall_lim := room_half_size - 0.65
	var diam := get_diameter()
	var i := _shaken_props.size() - 1
	while i >= 0:
		var item: Dictionary = _shaken_props[i]
		var prop: PickupProp = item["prop"] as PickupProp
		if prop == null or not is_instance_valid(prop) or prop.is_attached:
			_shaken_props.remove_at(i)
			i -= 1
			continue

		var vel: Vector3 = item["vel"]
		var spin: Vector3 = item["spin"]
		vel.y -= 16.5 * delta
		prop.global_position += vel * delta
		prop.rotation += spin * delta
		prop.global_position.x = clampf(prop.global_position.x, -wall_lim, wall_lim)
		prop.global_position.z = clampf(prop.global_position.z, -wall_lim, wall_lim)

		if prop.global_position.y <= prop.y_offset:
			prop.global_position.y = prop.y_offset
			if absf(vel.y) > 1.8:
				vel.y = -vel.y * 0.35
				vel.x *= 0.65
				vel.z *= 0.65
				item["vel"] = vel
			else:
				prop.rotation.x = 0.0
				prop.rotation.z = 0.0
				# Ensure shaken prop never rests trapped underneath its host furniture footprint
				var host_pos: Vector3 = item["host_pos"]
				var host_yaw := float(item["host_yaw"])
				var half_w := float(item["host_half_w"])
				var half_d := float(item["host_half_d"])
				var rad := prop.collider_radius + 0.14
				var cos_y := cos(host_yaw)
				var sin_y := sin(host_yaw)
				var dx := prop.global_position.x - host_pos.x
				var dz := prop.global_position.z - host_pos.z
				var lx := dx * cos_y - dz * sin_y
				var lz := dx * sin_y + dz * cos_y
				if absf(lx) < half_w + rad and absf(lz) < half_d + rad:
					var pen_x := (half_w + rad) - absf(lx)
					var pen_z := (half_d + rad) - absf(lz)
					var nlx := lx
					var nlz := lz
					if pen_x < pen_z:
						nlx = (1.0 if lx >= 0.0 else -1.0) * (half_w + rad)
					else:
						nlz = (1.0 if lz >= 0.0 else -1.0) * (half_d + rad)
					var wx := host_pos.x + nlx * cos_y + nlz * sin_y
					var wz := host_pos.z - nlx * sin_y + nlz * cos_y
					prop.global_position.x = clampf(wx, -wall_lim, wall_lim)
					prop.global_position.z = clampf(wz, -wall_lim, wall_lim)

				prop.set_meta("shaken_flying", false)
				prop.set_blocker_enabled(not prop.can_be_picked_up(diam))
				_shaken_props.remove_at(i)
		else:
			item["vel"] = vel
		i -= 1


func _check_props_interaction() -> void:
	var diam := get_diameter()
	var ball_xz := Vector2(global_position.x, global_position.z)

	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
			continue
		if bool(prop.get_meta("shaken_flying", false)):
			continue

		var can_eat := prop.can_be_picked_up(diam)
		# Keep oversized props solid, make absorbable props pass-through right before pickup
		prop.set_blocker_enabled(not can_eat and prop.pop_cooldown <= 0.0)

		# 3D vertical separation check so props on high desks/tables aren't vacuumed from below
		var dy := absf(global_position.y - prop.global_position.y)
		var max_dy := current_radius + prop.collider_radius + 0.13
		if dy > max_dy:
			continue

		var p_xz := Vector2(prop.global_position.x, prop.global_position.z)
		var reach := current_radius + prop.collider_radius * 0.85
		if ball_xz.distance_squared_to(p_xz) <= reach * reach:
			if can_eat:
				_absorb_prop(prop)
			elif prop.pop_cooldown <= 0.0:
				var away := global_position - prop.global_position
				away.y = 0.0
				if away.length_squared() > 0.001:
					var n := away.normalized()
					var into_speed := -_horiz_vel.dot(n)
					if into_speed > 0.02:
						_handle_smart_impact(n, into_speed)


func _absorb_prop(prop: PickupProp) -> void:
	prop.set_meta("under_host", false)
	prop.stick_to_katamari(_ball_visual, current_radius)
	attached_props.append(prop)

	# Cubic volume growth (authentic Katamari scaling curve!)
	var old_radius := current_radius
	var vol := pow(current_radius, 3.0) + prop.growth_volume
	current_radius = minf(max_radius, pow(vol, 1.0 / 3.0))
	_sphere_shape.radius = current_radius
	# Lift cleanly by radius delta so elevated tabletops are preserved
	global_position.y = maxf(current_radius, global_position.y + (current_radius - old_radius))

	if OS.has_feature("mobile"):
		Input.vibrate_handheld(14)

	item_picked_up.emit(prop, get_diameter())
	size_changed.emit(get_diameter(), attached_props.size())


func _handle_smart_impact(normal: Vector3, into_speed: float, max_scatter: int = 1) -> void:
	if into_speed <= 0.02:
		return

	var tangent_vel := _horiz_vel + normal * into_speed
	tangent_vel.y = 0.0

	# Tier 1: Slow / glancing brush (< 2.2 m/s into surface) -> smooth slide, ZERO items lost
	if into_speed < brush_impact_max:
		_horiz_vel = tangent_vel
		return

	# Tier 2: Medium bump (2.2 .. 4.4 m/s) -> crisp elastic bounce, ZERO items lost
	if into_speed < slam_impact_min:
		if _bump_cooldown > 0.0:
			_horiz_vel = tangent_vel
			return
		_bump_cooldown = 0.26
		var bounce := clampf(into_speed * 0.56, 1.35, 3.3)
		_horiz_vel = normal * bounce + tangent_vel * 0.54
		var strength := clampf(into_speed / maxf(get_max_speed(), 1.0), 0.22, 0.70)
		bumped_obstacle.emit(strength)
		if OS.has_feature("mobile"):
			Input.vibrate_handheld(16)
		return

	# Tier 3: High-speed head-on slam (>= 4.4 m/s) -> 45ms hitstop + bounce + cap scatter to 1 item (2 only for patrol bots)!
	if _bump_cooldown > 0.0:
		_horiz_vel = tangent_vel
		return
	_bump_cooldown = 0.44
	_hitstop_timer = hitstop_duration

	var slam_bounce := clampf(into_speed * 0.64, 2.3, 5.2)
	_horiz_vel = normal * slam_bounce + tangent_vel * 0.28
	var slam_strength := clampf(into_speed / maxf(get_max_speed(), 1.0), 0.45, 1.0)

	if not attached_props.is_empty() and props_container != null:
		var drop_count := 2 if (max_scatter >= 2 and into_speed >= 5.2 and attached_props.size() >= 2) else 1
		var popped := 0
		for _i in range(drop_count):
			if attached_props.is_empty():
				break
			var loose: PickupProp = attached_props.pop_back()
			if not is_instance_valid(loose):
				continue
			var eject_dir := (normal + Vector3(randf_range(-0.6, 0.6), 0.0, randf_range(-0.6, 0.6))).normalized()
			var origin := global_position + eject_dir * (current_radius * 0.9) + Vector3.UP * 0.14
			loose.pop_off_katamari(props_container, origin, eject_dir)

			# Subtract a portion of volume so losing items actually matters
			var vol := maxf(pow(start_radius, 3.0), pow(current_radius, 3.0) - loose.growth_volume * 0.85)
			current_radius = pow(vol, 1.0 / 3.0)
			popped += 1

		if popped > 0:
			_sphere_shape.radius = current_radius
			global_position.y = maxf(current_radius, global_position.y)
			if OS.has_feature("mobile"):
				Input.vibrate_handheld(45)
			items_knocked_loose.emit(popped, slam_strength)
			size_changed.emit(get_diameter(), attached_props.size())
			return

	bumped_obstacle.emit(slam_strength)
	if OS.has_feature("mobile"):
		Input.vibrate_handheld(26)
