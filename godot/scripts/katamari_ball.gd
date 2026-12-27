class_name KatamariBall
extends CharacterBody3D
## Weighted Katamari sphere controller synced with docs/game.js:
## - 18 cm tiny starting diameter (start_radius = 0.09) with cubic volume growth.
## - Slower, weightier mass-scaled acceleration ramp (2.05 -> 1.48 m/s^2),
##   progressive build-up from standstill, silky rolling coast (decel = 1.45),
##   crisp counter-steer braking (brake_decel = 4.6), pow(mag, 1.55) analog curve,
##   and DASH boost (Space/Shift/ui_accept).
## - Smart normal-velocity impact tiers: slow brush slides (0 loss), medium bump
##   bounces cleanly (0 loss), high-speed head-on slam triggers 45ms hitstop + scatter!
## - Smooth gravity (-18 m/s^2) for rolling up ramps onto climbable furniture tops.

signal size_changed(new_diameter_m: float, item_count: int)
signal item_picked_up(prop: PickupProp, new_diameter_m: float)
signal items_knocked_loose(count: int, impact_strength: float)
signal bumped_obstacle(impact_strength: float)

const SPAWN_XZ := Vector2(-6.0, 8.8)

@export var start_radius: float = 0.09       # 18 cm tiny starting diameter
@export var max_radius: float = 1.65         # 330 cm cap
@export var base_max_speed: float = 4.65
@export var base_accel: float = 2.05
@export var deceleration: float = 1.45
@export var brake_decel: float = 4.6
@export var gravity: float = 18.0
@export var brush_impact_max: float = 2.2
@export var slam_impact_min: float = 3.8
@export var hitstop_duration: float = 0.045
@export var dash_cooldown_sec: float = 3.0
@export var dash_active_duration: float = 0.38

var current_radius: float = 0.09
var attached_props: Array[PickupProp] = []
var world_props: Array[PickupProp] = []
var props_container: Node3D = null
var camera_rig: Node3D = null
var steer_input: Vector2 = Vector2.ZERO
var controls_enabled: bool = true
var dash_cooldown: float = 0.0
var dash_active_timer: float = 0.0

var _bump_cooldown: float = 0.0
var _hitstop_timer: float = 0.0
var _shift_was_down: bool = false
var _was_on_floor: bool = true
var _collision_shape: CollisionShape3D = null
var _sphere_shape: SphereShape3D = null
var _ball_visual: Node3D = null
var _core_mesh: MeshInstance3D = null
var _horiz_vel: Vector3 = Vector3.ZERO
var _vertical_vel: float = 0.0


func _ready() -> void:
	collision_layer = 1
	collision_mask = 1 | 2 # Collide with walls/floor/furniture/ramps (1) and oversized props (2)
	up_direction = Vector3.UP
	floor_max_angle = deg_to_rad(50.0)
	floor_snap_length = 0.12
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
	return base_max_speed * (0.94 + current_radius * 0.68)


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

	if raw_mag > 0.02:
		var curved_mag := pow(raw_mag, 1.55)
		var cam_yaw := camera_rig.global_rotation.y if camera_rig != null else 0.0
		var forward := Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))
		var right := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
		var wish_dir := (right * input_vec.x - forward * input_vec.y).normalized()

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

		# Carving inertia: lateral velocity damping (4.5 - size_t * 0.70)
		var perp_len := perp_vel.length()
		if perp_len > 0.001:
			var carve_decel := (4.5 - size_t * 0.70) * delta
			if perp_len <= carve_decel:
				perp_vel = Vector3.ZERO
			else:
				perp_vel *= (perp_len - carve_decel) / perp_len

		_horiz_vel = perp_vel + wish_dir * next_along
	elif cur_spd > 0.001:
		# Silky natural rolling coast when steering is released
		var coast_loss := (deceleration + cur_spd * 0.09) * delta
		if cur_spd <= coast_loss:
			_horiz_vel = Vector3.ZERO
		else:
			_horiz_vel *= (cur_spd - coast_loss) / cur_spd

	# 2. Pre-move sweep: disable blockers on props we can already absorb so rolling feels buttery
	_check_props_interaction()

	# 3. Smooth gravity & move_and_slide for ramps, climbable tabletops & drops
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

	# 4. Handle horizontal wall/furniture/oversized-prop collisions using normal-velocity tiers
	var best_into := 0.0
	var best_normal := Vector3.ZERO
	for i in range(get_slide_collision_count()):
		var col := get_slide_collision(i)
		var raw_n := col.get_normal()
		# Ignore floors and climbable ramps (ramp slope ~16.7 deg -> ny ~ 0.96)
		if raw_n.y > 0.55:
			continue
		var n := Vector3(raw_n.x, 0.0, raw_n.z)
		if n.length_squared() > 0.01:
			n = n.normalized()
			var into := -_horiz_vel.dot(n)
			if into > best_into:
				best_into = into
				best_normal = n
	if best_into > 0.02:
		_handle_smart_impact(best_normal, best_into)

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


func _check_props_interaction() -> void:
	var diam := get_diameter()
	var ball_xz := Vector2(global_position.x, global_position.z)

	for prop in world_props:
		if not is_instance_valid(prop) or prop.is_attached:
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


func _handle_smart_impact(normal: Vector3, into_speed: float) -> void:
	if into_speed <= 0.02:
		return

	var tangent_vel := _horiz_vel + normal * into_speed
	tangent_vel.y = 0.0

	# Tier 1: Slow / glancing brush (< 2.2 m/s into surface) -> smooth slide, ZERO items lost
	if into_speed < brush_impact_max:
		_horiz_vel = tangent_vel
		return

	# Tier 2: Medium bump (2.2 .. 3.8 m/s) -> crisp elastic bounce, ZERO items lost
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

	# Tier 3: High-speed head-on slam (>= 3.8 m/s) -> 45ms hitstop + bounce + knock 1-2 items loose!
	if _bump_cooldown > 0.0:
		_horiz_vel = tangent_vel
		return
	_bump_cooldown = 0.44
	_hitstop_timer = hitstop_duration

	var slam_bounce := clampf(into_speed * 0.64, 2.3, 5.2)
	_horiz_vel = normal * slam_bounce + tangent_vel * 0.28
	var slam_strength := clampf(into_speed / maxf(get_max_speed(), 1.0), 0.45, 1.0)

	if not attached_props.is_empty() and props_container != null:
		var drop_count := 2 if (into_speed >= 5.2 and attached_props.size() >= 2) else 1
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
