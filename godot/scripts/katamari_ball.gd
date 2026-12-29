class_name KatamariBall
extends CharacterBody3D
## Weighted Katamari sphere controller synced with Sprint 6 docs/game.js:
## - 12 cm tiny starting diameter (start_radius = 0.06) with cubic volume growth
##   and unified visually honest PICKUP_RATIO = 1.02 across props, furniture & hazards.
## - Snappy, joyful weighted driving feel (base_max_speed = 5.10, 0.84 + r * 1.10,
##   base_accel = 4.20, mass_accel_drop = 0.90, standstill floor 0.80 + 0.20 * ratio,
##   decel = 2.40, brake_decel = 7.20, pow(mag, 1.20) analog curve, 4.6 - size_t * 0.75
##   carving inertia, 0.95/0.65 bridge/ramp centering assist, and DASH boost).
## - True Over-and-Under Clearance Tracking: roll freely underneath desks, tables,
##   loft beds, mall kiosks & 2F balconies (ignoring tall storefront_arch portals >= 1.8m).
## - Dynamic Furniture Bump-to-Shake & Under-Flush: bump (>= 1.15 m/s) or dash into
##   furniture to drop tabletop/shelf loot AND flush 2-4 trapped under_host stashes out
##   onto the open floor when too big to fit underneath, with ZERO self-scatter.
## - All 8 Sprint 6 pickup & collision fixes: dynamic get_slam_impact_min() floor,
##   soft rubbery nudge (0 scatter) on oversized props, generous sphere/shelf/tabletop
##   pickup reach, tabletop barrier preventing ghost bounces/vacuums from below,
##   dynamic climb_margin = maxf(0.24, r * 0.86), live diam/bounds refresh after growth,
##   furniture roll-up, and storefront_arch open portal handling.

signal size_changed(new_diameter_m: float, item_count: int)
signal item_picked_up(prop: PickupProp, new_diameter_m: float)
signal items_knocked_loose(count: int, impact_strength: float)
signal bumped_obstacle(impact_strength: float)
signal furniture_shaken(furniture_name: String, dropped_count: int)
signal under_furniture_changed(is_under: bool, furniture_name: String, clearance: float)

const PICKUP_RATIO := 1.02
const OPEN_PORTAL_CLEARANCE_MIN := 1.8
const SPAWN_XZ := Vector2(-8.0, 8.6)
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
	"mall_balcony",
	"mall_planter",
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
	"mall_balcony": "2F Mall Balcony",
	"mall_planter": "Mall Planter",
	"storefront_arch": "Storefront Arch",
}

@export var start_radius: float = 0.06       # 12 cm tiny starting diameter
@export var max_radius: float = 1.65         # 330 cm cap
@export var base_max_speed: float = 5.10
@export var base_accel: float = 4.20
@export var mass_accel_drop: float = 0.90
@export var deceleration: float = 2.40
@export var brake_decel: float = 7.20
@export var gravity: float = 18.0
@export var brush_impact_max: float = 2.2
@export var slam_impact_floor: float = 5.8
@export var hitstop_duration: float = 0.045
@export var dash_cooldown_sec: float = 3.0
@export var dash_active_duration: float = 0.38
@export var shake_impact_min: float = 1.15
@export var shake_cooldown_sec: float = 1.05
@export var shake_anim_duration: float = 0.26
@export var checkpoint_overtime_bonus_sec: float = CHECKPOINT_OVERTIME_BONUS_SEC
@export var room_half_size: float = 10.5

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
var _attached_furniture: Array[Dictionary] = []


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
	return base_max_speed * (0.84 + current_radius * 1.10)


func get_slam_impact_min() -> float:
	return maxf(slam_impact_floor, get_max_speed() * 1.18)


func get_climb_margin(ramp_assist: bool = false) -> float:
	return maxf(0.28 if ramp_assist else 0.24, current_radius * 0.86)


func can_roll_up_furniture(rollable_size: float) -> bool:
	return rollable_size > 0.0 and get_diameter() * PICKUP_RATIO >= rollable_size


func can_roll_up_hazard(rollable_size: float) -> bool:
	return rollable_size > 0.0 and get_diameter() * PICKUP_RATIO >= rollable_size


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

	# Restore any rolled-up furniture set-pieces back into the room
	for furn_entry in _attached_furniture:
		var body: StaticBody3D = furn_entry.get("body", null) as StaticBody3D
		var orig_parent: Node = furn_entry.get("orig_parent", null) as Node
		if body != null and is_instance_valid(body) and orig_parent != null and is_instance_valid(orig_parent):
			if body.get_parent() != null:
				body.get_parent().remove_child(body)
			orig_parent.add_child(body)
			body.transform = furn_entry["orig_transform"]
			body.collision_layer = int(furn_entry["orig_layer"])
			body.set_meta("attached", false)
			for child in body.get_children():
				if child is CollisionShape3D:
					(child as CollisionShape3D).disabled = false
	_attached_furniture.clear()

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

	# 1. Snappy, joyful weighted Katamari momentum steering (Sprint 6 docs/game.js parity)
	var input_vec := _resolve_steer_input()
	var raw_mag := minf(1.0, input_vec.length())
	var max_spd := get_max_speed()
	var size_t := clampf((current_radius - start_radius) / maxf(0.01, max_radius - start_radius), 0.0, 1.0)
	var cur_spd := _horiz_vel.length()
	var wish_dir := Vector3.ZERO

	if raw_mag > 0.02:
		var curved_mag := pow(raw_mag, 1.20)
		var cam_yaw := camera_rig.global_rotation.y if camera_rig != null else 0.0
		var forward := Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))
		var right := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
		wish_dir = (right * input_vec.x - forward * input_vec.y).normalized()

		var target_spd := max_spd * curved_mag
		var v_along := _horiz_vel.dot(wish_dir)
		var perp_vel := _horiz_vel - wish_dir * v_along

		# Snappy weighted build-up: 4.20 -> 3.30 m/s^2 scaling with mass,
		# crisp launch off the line (0.80 + 0.20 * speed_ratio), ~1.2-1.5s to cruising speed
		var speed_ratio := clampf(v_along / maxf(0.1, max_spd), 0.0, 1.0)
		var mass_accel := base_accel - size_t * mass_accel_drop
		var eff_accel := mass_accel * (0.80 + 0.20 * speed_ratio)

		var next_along := v_along
		if v_along < target_spd:
			var rate := brake_decel if v_along < -0.05 else eff_accel
			next_along = minf(target_spd, v_along + rate * delta)
		elif v_along > target_spd and dash_active_timer <= 0.0:
			next_along = maxf(target_spd, v_along - deceleration * delta)

		# Crisp, playful carving inertia: lateral velocity damping (4.6 - size_t * 0.75)
		var perp_len := perp_vel.length()
		if perp_len > 0.001:
			var carve_decel := (4.6 - size_t * 0.75) * delta
			if perp_len <= carve_decel:
				perp_vel = Vector3.ZERO
			else:
				perp_vel *= (perp_len - carve_decel) / perp_len

		_horiz_vel = perp_vel + wish_dir * next_along
	elif cur_spd > 0.001:
		# Clean, controlled rolling coast when steering is released
		var coast_loss := (deceleration + cur_spd * 0.08) * delta
		if cur_spd <= coast_loss:
			_horiz_vel = Vector3.ZERO
		else:
			_horiz_vel *= (cur_spd - coast_loss) / cur_spd

	# 1b. Gentle Bridge / Escalator / Ramp Centering Assist (0.95 bridge / 0.65 ramp):
	# Keeps portrait thumbstick rolling breezy across wide sky-bridges & ramps without fighting turns!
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
				var guide_spd := 0.95 if is_bridge else 0.65
				var nudge := -norm_off * guide_spd * delta
				var lat_damp := maxf(0.0, 1.0 - 2.4 * delta)
				if along_x:
					global_position.z += nudge
					if off * _horiz_vel.z > 0.0:
						_horiz_vel.z *= lat_damp
				else:
					global_position.x += nudge
					if off * _horiz_vel.x > 0.0:
						_horiz_vel.x *= lat_damp

	# 2. Pre-move sweep: furniture roll-up/step-up & prop sweep (visually honest PICKUP_RATIO = 1.02)
	_check_furniture_interaction()
	_check_props_interaction(delta)

	# 3. Smooth gravity & move_and_slide for multi-level ramps, sky-bridges, tabletops & drops
	if not is_on_floor():
		_vertical_vel -= gravity * delta
	else:
		_vertical_vel = 0.0

	var pre_pos := global_position
	var pre_vert := _vertical_vel
	velocity = Vector3(_horiz_vel.x, _vertical_vel, _horiz_vel.z)
	move_and_slide()

	# Keep ball above base floor as safety guard, while preserving elevation on ramps/tables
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

	# 4. Handle horizontal wall/furniture/oversized-prop collisions + Dynamic Furniture Bump-to-Shake & Under-Flush
	var best_into := 0.0
	var best_normal := Vector3.ZERO
	var best_can_scatter := true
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
			var col_can_scatter := true
			if collider is StaticBody3D:
				var sb := collider as StaticBody3D
				# Oversized props on collision layer 2 -> soft rubbery nudge (ZERO scatter!)
				if (sb.collision_layer & 2) != 0 and (sb.collision_layer & 1) == 0:
					col_can_scatter = false
				var f_type := str(sb.get_meta("furn_type", sb.get_meta("furniture_type", "")))
				var uc := float(sb.get_meta("under_clearance", 0.0))
				var is_shelf_furn := bool(sb.get_meta("shelf_host", false))
				var is_shakable := (
					(sb.has_meta("shakable") and bool(sb.get_meta("shakable")))
					or (f_type != "" and f_type in SHAKABLE_FURNITURE_TYPES)
					or uc > 0.0
					or is_shelf_furn
				)
				if is_shakable and into > best_shakable_into:
					best_shakable_into = into
					best_shakable_normal = n
					best_shakable = sb
			if into > best_into:
				best_into = into
				best_normal = n
				best_can_scatter = col_can_scatter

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
			# Rewarding tactile bounce with ZERO self-scatter penalty when shaking/flushing loot from furniture!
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
			_handle_smart_impact(best_normal, best_into, best_can_scatter)

	# 4b. True Over-and-Under tracking: detect when the Katamari is tucked underneath tables,
	# desks, drafting worktables, conference tables, loft beds, mall kiosks & 2F balconies
	# (ignoring tall open storefront_arch portals with clearance >= 1.8m!)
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
		"mall_balcony":
			return "2F MALL BALCONY"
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
		if bool(sb.get_meta("attached", false)):
			continue
		var f_type := str(sb.get_meta("furn_type", sb.get_meta("furniture_type", "")))
		var uc := float(sb.get_meta("under_clearance", 0.0))
		# Open storefront_arch portals (clearance >= 1.8m) never trigger low-table under-furniture duck!
		if uc <= 0.0 or uc >= OPEN_PORTAL_CLEARANCE_MIN or f_type == "storefront_arch":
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


func _check_furniture_interaction() -> void:
	if not is_inside_tree():
		return
	var r := current_radius
	var diam := r * 2.0
	var ball_bottom := global_position.y - r
	var climb_margin := get_climb_margin(_current_climb_body != null)

	for node in get_tree().get_nodes_in_group("rollable_furniture"):
		if not (node is StaticBody3D) or not is_instance_valid(node):
			continue
		var sb := node as StaticBody3D
		if bool(sb.get_meta("attached", false)):
			continue
		var base_pos: Vector3 = sb.get_meta("base_pos", sb.global_position)
		var yaw := float(sb.get_meta("yaw", sb.global_rotation.y))
		var half_w := float(sb.get_meta("half_w", 0.65))
		var half_d := float(sb.get_meta("half_d", 0.42))
		var top_y := float(sb.get_meta("top_y", 0.76))
		var rollable_size := float(sb.get_meta("rollable_size", 0.0))
		var climbable := bool(sb.get_meta("climbable", false))

		var cos_y := cos(yaw)
		var sin_y := sin(yaw)
		var dx := global_position.x - base_pos.x
		var dz := global_position.z - base_pos.z
		var lx := dx * cos_y - dz * sin_y
		var lz := dx * sin_y + dz * cos_y

		var cx := clampf(lx, -half_w, half_w)
		var cz := clampf(lz, -half_d, half_d)
		var ddx := lx - cx
		var ddz := lz - cz
		var dist_sq := ddx * ddx + ddz * ddz

		# 1. Visually honest furniture roll-up (PICKUP_RATIO = 1.02 + generous +0.08 reach!)
		if controls_enabled and rollable_size > 0.0 and diam * PICKUP_RATIO >= rollable_size and ball_bottom < top_y + 0.35:
			var eat_r := r + 0.08
			if dist_sq < eat_r * eat_r:
				_absorb_furniture(sb)
				# Refresh live diam / ball bounds immediately after growth!
				r = current_radius
				diam = r * 2.0
				ball_bottom = global_position.y - r
				climb_margin = get_climb_margin(_current_climb_body != null)
				continue

		# 2. Dynamic climb_margin = maxf(0.24, r * 0.86) step-up so giant balls smoothly roll over ankle-high furniture!
		if climbable and dist_sq < (r + 0.04) * (r + 0.04):
			if ball_bottom >= top_y - climb_margin and ball_bottom < top_y - 0.005:
				global_position.y = maxf(global_position.y, top_y + r)
				ball_bottom = global_position.y - r


func _absorb_furniture(body: StaticBody3D) -> void:
	body.set_meta("attached", true)
	var orig_parent := body.get_parent()
	var orig_xform := body.transform
	var orig_layer := body.collision_layer

	# Remove from active shaking list if currently rattling
	var si := _shaking_furniture.size() - 1
	while si >= 0:
		if _shaking_furniture[si].get("body", null) == body:
			_restore_furniture_transform(_shaking_furniture[si])
			_shaking_furniture.remove_at(si)
		si -= 1

	var base_pos: Vector3 = body.get_meta("base_pos", body.global_position)
	var yaw := float(body.get_meta("yaw", body.global_rotation.y))
	var half_w := float(body.get_meta("half_w", 0.65))
	var half_d := float(body.get_meta("half_d", 0.42))
	var growth_vol := float(body.get_meta("growth_volume", 0.12))

	body.collision_layer = 0
	for child in body.get_children():
		if child is CollisionShape3D:
			(child as CollisionShape3D).disabled = true

	var saved_global := body.global_transform
	if orig_parent != null:
		orig_parent.remove_child(body)
	_ball_visual.add_child(body)
	body.global_transform = saved_global

	var local_dir := body.position.normalized()
	if local_dir.length_squared() < 0.001:
		local_dir = Vector3(randf_range(-1.0, 1.0), 0.5, randf_range(-1.0, 1.0)).normalized()
	body.position = local_dir * (current_radius * 0.72)

	_attached_furniture.append({
		"body": body,
		"orig_parent": orig_parent,
		"orig_transform": orig_xform,
		"orig_layer": orig_layer,
	})

	# Release any unattached props resting on top, hosted on shelves, or hidden underneath this furniture!
	var cos_y := cos(yaw)
	var sin_y := sin(yaw)
	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
			continue
		if bool(prop.get_meta("shaken_flying", false)):
			continue
		var is_shelf := prop.shelf_host or bool(prop.get_meta("shelf_host", false))
		var is_under := prop.under_host or bool(prop.get_meta("under_host", false))
		var sy := prop.surface_y if prop.surface_y > 0.0 else maxf(0.0, prop.global_position.y - prop.y_offset)
		var is_top_or_shelf := sy >= 0.05 or is_shelf
		if not is_top_or_shelf and not is_under:
			continue
		var pdx := prop.global_position.x - base_pos.x
		var pdz := prop.global_position.z - base_pos.z
		var plx := pdx * cos_y - pdz * sin_y
		var plz := pdx * sin_y + pdz * cos_y
		if absf(plx) <= half_w + 0.25 and absf(plz) <= half_d + 0.25:
			if is_under:
				prop.under_host = false
				prop.set_meta("under_host", false)
			if is_top_or_shelf:
				prop.shelf_host = false
				prop.surface_y = 0.0
				prop.set_meta("shelf_host", false)
				prop.set_meta("shaken_flying", true)
				prop.set_blocker_enabled(false)
				_shaken_props.append({
					"prop": prop,
					"vel": Vector3(randf_range(-0.6, 0.6), 0.8, randf_range(-0.6, 0.6)),
					"spin": Vector3(randf_range(-2.5, 2.5), randf_range(-2.5, 2.5), randf_range(-2.5, 2.5)),
					"host_pos": base_pos,
					"host_yaw": yaw,
					"host_half_w": 0.0,
					"host_half_d": 0.0,
				})

	var old_radius := current_radius
	var vol := pow(current_radius, 3.0) + growth_vol
	current_radius = minf(max_radius, pow(vol, 1.0 / 3.0))
	_sphere_shape.radius = current_radius
	global_position.y = maxf(current_radius, global_position.y + (current_radius - old_radius))

	if camera_rig != null and camera_rig.has_method("add_shake"):
		camera_rig.add_shake(0.36)
	if OS.has_feature("mobile"):
		Input.vibrate_handheld(28)

	size_changed.emit(get_diameter(), attached_props.size() + _attached_furniture.size())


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
	var uc := float(body.get_meta("under_clearance", 0.0))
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

	var diam := get_diameter()
	var too_big_for_under := uc > 0.0 and diam > uc

	# Gather unattached, non-flying props resting ON TOP / ON SHELVES, plus trapped under_host stashes when too big!
	var cos_y := cos(yaw)
	var sin_y := sin(yaw)
	var top_candidates: Array[Dictionary] = []
	var under_candidates: Array[Dictionary] = []
	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
			continue
		if bool(prop.get_meta("shaken_flying", false)):
			continue
		var is_under := prop.under_host or bool(prop.get_meta("under_host", false))
		var is_shelf := prop.shelf_host or bool(prop.get_meta("shelf_host", false))
		var sy := prop.surface_y if prop.surface_y > 0.0 else maxf(0.0, prop.global_position.y - prop.y_offset)
		var is_top_or_shelf := (sy > 0.1 or is_shelf) and not is_under
		var is_trapped_under := too_big_for_under and is_under
		if not is_top_or_shelf and not is_trapped_under:
			continue

		var pdx := prop.global_position.x - base_pos.x
		var pdz := prop.global_position.z - base_pos.z
		var plx := pdx * cos_y - pdz * sin_y
		var plz := pdx * sin_y + pdz * cos_y
		if absf(plx) <= half_w + 0.25 and absf(plz) <= half_d + 0.25:
			var bdx := prop.global_position.x - global_position.x
			var bdz := prop.global_position.z - global_position.z
			var cand := {
				"prop": prop,
				"plx": plx,
				"plz": plz,
				"dist_sq": bdx * bdx + bdz * bdz,
			}
			if is_top_or_shelf:
				top_candidates.append(cand)
			else:
				under_candidates.append(cand)

	var max_top_launch := 4 if dashing else (3 if impact_into >= 2.5 else (2 if impact_into >= 1.85 else 1))
	var top_launch_count := mini(top_candidates.size(), max_top_launch)
	var max_under_flush := 4 if dashing else (3 if impact_into >= 2.2 else 2)
	var under_flush_count := mini(under_candidates.size(), max_under_flush)
	var total_launched := top_launch_count + under_flush_count

	if total_launched == 0:
		return 0

	# Closest props to the side the player bumped tumble / flush out first!
	top_candidates.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return float(a["dist_sq"]) < float(b["dist_sq"]))
	under_candidates.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return float(a["dist_sq"]) < float(b["dist_sq"]))

	for k in range(top_launch_count):
		_launch_shaken_prop(top_candidates[k], k, top_launch_count, false, normal, base_pos, yaw, half_w, half_d, cos_y, sin_y)
	for k in range(under_flush_count):
		_launch_shaken_prop(under_candidates[k], k, under_flush_count, true, normal, base_pos, yaw, half_w, half_d, cos_y, sin_y)

	furniture_shaken.emit(furn_name, total_launched)
	return total_launched


func _launch_shaken_prop(
	c: Dictionary,
	k: int,
	group_count: int,
	is_under_flush: bool,
	normal: Vector3,
	base_pos: Vector3,
	yaw: float,
	half_w: float,
	half_d: float,
	cos_y: float,
	sin_y: float
) -> void:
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

	var fan_ang := (float(k) - float(group_count - 1) * 0.5) * 0.34 + randf_range(-0.07, 0.07)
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

	# Parabolic velocity arc: clear furniture edge and land on open floor near player
	var vy := randf_range(1.70, 2.35) if is_under_flush else randf_range(2.45, 3.60)
	var y0 := 0.04 if is_under_flush else maxf(0.15, prop.global_position.y - prop.y_offset)
	var t_flight := (vy + sqrt(vy * vy + 2.0 * 16.5 * y0)) / 16.5
	var extra_clear := 0.62 if is_under_flush else 0.48
	var desired_dist := dist_to_edge + extra_clear + randf_range(0.0, 0.42) + prop.collider_radius
	var h_spd := clampf(desired_dist / maxf(0.22, t_flight), 1.75, 5.2)

	prop.set_blocker_enabled(false)
	prop.pop_cooldown = 0.12
	prop.surface_y = 0.0
	prop.shelf_host = false
	prop.under_host = false
	prop.set_meta("shelf_host", false)
	prop.set_meta("under_host", false)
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
			prop.surface_y = 0.0
			if absf(vel.y) > 1.8:
				vel.y = -vel.y * 0.35
				vel.x *= 0.65
				vel.z *= 0.65
				item["vel"] = vel
			else:
				prop.rotation.x = 0.0
				prop.rotation.z = 0.0
				# Ensure shaken/flushed prop never rests trapped underneath its host furniture footprint
				var half_w := float(item["host_half_w"])
				var half_d := float(item["host_half_d"])
				if half_w > 0.0 and half_d > 0.0:
					var host_pos: Vector3 = item["host_pos"]
					var host_yaw := float(item["host_yaw"])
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


func _check_props_interaction(delta: float = 0.016) -> void:
	var diam := get_diameter()
	var ball_x := global_position.x
	var ball_y := global_position.y
	var ball_z := global_position.z
	var ball_bottom := ball_y - current_radius
	var ball_top := ball_y + current_radius
	var support_y := maxf(0.0, ball_bottom)

	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
			continue
		if bool(prop.get_meta("shaken_flying", false)):
			continue

		var pos := prop.global_position
		var rad := prop.collider_radius
		var is_shelf := prop.shelf_host or bool(prop.get_meta("shelf_host", false))
		var sy := prop.surface_y if prop.surface_y > 0.0 else maxf(0.0, pos.y - prop.y_offset)
		var can_eat := prop.pop_cooldown <= 0.0 and prop.item_size <= diam * PICKUP_RATIO

		# Tabletop barrier: NEVER bounce off or vacuum props sitting ON TOP of a solid wood tabletop from underneath!
		var blocked_by_tabletop := (
			(is_under_furniture and sy >= maxf(0.25, under_furniture_clearance - 0.05))
			or (sy > 0.1 and not is_shelf and ball_top <= sy - 0.04)
		)
		# Keep oversized floor/reachable props solid; disable blockers for edible, shelf-hosted, or tabletop-occluded props
		prop.set_blocker_enabled(not can_eat and prop.pop_cooldown <= 0.0 and not is_shelf and not blocked_by_tabletop)
		if blocked_by_tabletop:
			continue

		# Generous edible pickup reach (lumpy visual silhouette + bookshelf/VHS side sweep + low tabletop sweep!)
		var eat_reach := current_radius * 1.12 + maxf(rad, 0.08)
		if is_shelf and ball_top >= pos.y - 0.15:
			eat_reach += 0.28
		elif sy > 0.1 and ball_top >= sy + 0.05 and current_radius >= sy * 0.55:
			eat_reach += 0.16
		var solid_reach := current_radius + rad * 0.85
		var broad_reach := (eat_reach + 0.09) if can_eat else solid_reach

		# Fast AABB broad-phase rejection
		var dx := ball_x - pos.x
		if dx > broad_reach or dx < -broad_reach:
			continue
		var dz := ball_z - pos.z
		if dz > broad_reach or dz < -broad_reach:
			continue

		# True sphere vertical envelope against prop bottom..top
		var prop_bottom := pos.y - prop.y_offset
		var prop_top := pos.y + maxf(rad, prop.y_offset)
		if can_eat:
			if is_shelf:
				if ball_top < pos.y - 0.15 or ball_bottom - 0.14 > prop_top:
					continue
			else:
				if ball_bottom - 0.14 > prop_top or ball_top + 0.14 < prop_bottom:
					continue
		else:
			# Shelf props sit inside shelf OBB (which already handles solid bounce & Bump-to-Shake!)
			if is_shelf:
				continue
			if ball_bottom > prop_top + 0.04 or ball_top < prop_bottom - 0.04:
				continue

		var dist_sq := dx * dx + dz * dz
		if can_eat:
			if dist_sq <= eat_reach * eat_reach:
				_absorb_prop(prop)
				# Refresh live diam / ball bounds immediately after growth!
				diam = get_diameter()
				ball_x = global_position.x
				ball_y = global_position.y
				ball_z = global_position.z
				ball_bottom = ball_y - current_radius
				ball_top = ball_y + current_radius
				support_y = maxf(0.0, ball_bottom)
			elif absf(support_y - sy) < 0.16 and dist_sq <= (eat_reach + 0.09) * (eat_reach + 0.09):
				# Snappy magnetic pull-in when rolling right next to an edible prop on the same surface!
				var pull := minf(0.65, delta * 11.0)
				prop.global_position.x += dx * pull
				prop.global_position.z += dz * pull
		elif prop.pop_cooldown <= 0.0 and dist_sq <= solid_reach * solid_reach:
			# Soft rubbery nudge on too-big props (ZERO scatter!)
			var dist := sqrt(dist_sq) if dist_sq > 0.000001 else 0.001
			var n := Vector3(dx / dist, 0.0, dz / dist)
			var push := solid_reach - dist + 0.015
			global_position.x += n.x * push
			global_position.z += n.z * push
			ball_x = global_position.x
			ball_z = global_position.z
			var into_speed := -_horiz_vel.dot(n)
			if into_speed > 0.02:
				_handle_smart_impact(n, into_speed, false)


func _absorb_prop(prop: PickupProp) -> void:
	prop.under_host = false
	prop.shelf_host = false
	prop.set_meta("under_host", false)
	prop.set_meta("shelf_host", false)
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
	size_changed.emit(get_diameter(), attached_props.size() + _attached_furniture.size())


func _handle_smart_impact(normal: Vector3, into_speed: float, can_scatter: bool = true, max_scatter: int = 1) -> void:
	if into_speed <= 0.02:
		return

	var tangent_vel := _horiz_vel + normal * into_speed
	tangent_vel.y = 0.0
	var slam_min := get_slam_impact_min()

	# Tier 1: Slow / glancing brush (< 2.2 m/s into surface) -> buttery slide, ZERO items lost
	if into_speed < brush_impact_max:
		_horiz_vel = tangent_vel
		return

	# Tier 2: Cruising bump (< slam_min) OR soft rubbery nudge (not can_scatter on oversized props) -> ZERO items lost!
	if not can_scatter or into_speed < slam_min:
		if _bump_cooldown > 0.0:
			_horiz_vel = tangent_vel
			return
		_bump_cooldown = 0.24
		var bounce := clampf(into_speed * 0.52, 1.35, 3.4)
		_horiz_vel = normal * bounce + tangent_vel * 0.58
		var strength := clampf(into_speed / maxf(get_max_speed(), 1.0), 0.22, 0.70)
		bumped_obstacle.emit(strength)
		if OS.has_feature("mobile"):
			Input.vibrate_handheld(14)
		return

	# Tier 3: Full-speed Dash slam (>= slam_min) or Patrol Bot hit -> 45ms hitstop + bounce + 1 item scatter (1-2 for bots)!
	if _bump_cooldown > 0.0:
		_horiz_vel = tangent_vel
		return
	_bump_cooldown = 0.44
	_hitstop_timer = hitstop_duration

	var slam_bounce := clampf(into_speed * 0.64, 2.3, 5.2)
	_horiz_vel = normal * slam_bounce + tangent_vel * 0.28
	var slam_strength := clampf(into_speed / maxf(get_max_speed(), 1.0), 0.45, 1.0)

	if can_scatter and not attached_props.is_empty() and props_container != null:
		var drop_count := 2 if (max_scatter >= 2 and into_speed >= slam_min + 0.7 and attached_props.size() >= 2) else 1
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
			size_changed.emit(get_diameter(), attached_props.size() + _attached_furniture.size())
			return

	bumped_obstacle.emit(slam_strength)
	if OS.has_feature("mobile"):
		Input.vibrate_handheld(26)
