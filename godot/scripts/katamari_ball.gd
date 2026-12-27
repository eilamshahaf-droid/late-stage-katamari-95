class_name KatamariBall
extends CharacterBody3D
## Smooth arcade sphere Katamari controller for one-thumb mobile play.
## - Runs a pre-move pickup sweep so collectable items never snag physics.
## - Scales its single SphereShape3D cleanly via cubic volume growth.
## - Bounces off oversized props and knocks 1-2 stuck items loose at high speed.

signal size_changed(new_diameter_m: float, item_count: int)
signal item_picked_up(prop: PickupProp, new_diameter_m: float)
signal items_knocked_loose(count: int, impact_strength: float)
signal bumped_obstacle(impact_strength: float)

@export var start_radius: float = 0.14 # 28 cm tiny starting diameter
@export var max_radius: float = 1.65   # 330 cm cap
@export var base_max_speed: float = 5.1
@export var acceleration: float = 16.5
@export var deceleration: float = 11.5
@export var bump_knockoff_speed: float = 3.2

var current_radius: float = 0.14
var attached_props: Array[PickupProp] = []
var world_props: Array[PickupProp] = []
var props_container: Node3D = null
var camera_rig: Node3D = null
var steer_input: Vector2 = Vector2.ZERO
var controls_enabled: bool = true

var _bump_cooldown: float = 0.0
var _collision_shape: CollisionShape3D = null
var _sphere_shape: SphereShape3D = null
var _ball_visual: Node3D = null
var _core_mesh: MeshInstance3D = null
var _horiz_vel: Vector3 = Vector3.ZERO


func _ready() -> void:
	collision_layer = 1
	collision_mask = 1 | 2 # Collide with walls/floor (1) and oversized props (2)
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

	global_position = Vector3(-6.2, current_radius, 6.4)


func get_diameter() -> float:
	return current_radius * 2.0


func get_max_speed() -> float:
	return base_max_speed * (0.88 + current_radius * 0.72)


func reset_ball() -> void:
	attached_props.clear()
	for child in _ball_visual.get_children():
		if child != _core_mesh:
			child.queue_free()
	current_radius = start_radius
	_sphere_shape.radius = current_radius
	_horiz_vel = Vector3.ZERO
	velocity = Vector3.ZERO
	_bump_cooldown = 0.0
	global_position = Vector3(-6.2, current_radius, 6.4)
	_ball_visual.rotation = Vector3.ZERO
	size_changed.emit(get_diameter(), 0)


func _physics_process(delta: float) -> void:
	if _bump_cooldown > 0.0:
		_bump_cooldown = maxf(0.0, _bump_cooldown - delta)

	# 1. Resolve combined touch + desktop WASD/Arrow steering
	var input_vec := steer_input
	if controls_enabled and input_vec.length_squared() < 0.01:
		var kb := Input.get_vector("move_left", "move_right", "move_up", "move_down")
		if kb.length_squared() > 0.01:
			input_vec = kb
	elif not controls_enabled:
		input_vec = Vector2.ZERO

	if input_vec.length() > 1.0:
		input_vec = input_vec.normalized()

	# Convert 2D screen-space joystick into world XZ relative to camera yaw
	var move_dir := Vector3.ZERO
	if input_vec.length_squared() > 0.002:
		var cam_yaw := camera_rig.global_rotation.y if camera_rig != null else 0.0
		var forward := Vector3(-sin(cam_yaw), 0.0, -cos(cam_yaw))
		var right := Vector3(cos(cam_yaw), 0.0, -sin(cam_yaw))
		move_dir = (right * input_vec.x - forward * input_vec.y).normalized()

	var max_spd := get_max_speed()
	var target_vel := move_dir * (max_spd * input_vec.length())
	var rate := acceleration if target_vel.length_squared() > 0.01 else deceleration
	_horiz_vel = _horiz_vel.move_toward(target_vel, rate * delta)

	# 2. Pre-move sweep: disable blockers on props we can already absorb so rolling feels buttery
	_check_props_interaction()

	# 3. Move & slide on carpet plane
	velocity = Vector3(_horiz_vel.x, 0.0, _horiz_vel.z)
	var pre_pos := global_position
	var pre_speed := _horiz_vel.length()
	move_and_slide()

	# Pin ball cleanly to floor height as radius grows
	global_position.y = current_radius

	# 4. Handle wall/oversized-prop collisions from move_and_slide
	if get_slide_collision_count() > 0:
		var col := get_slide_collision(0)
		var n := col.get_normal()
		n.y = 0.0
		if n.length_squared() > 0.01:
			n = n.normalized()
			var into_speed := -_horiz_vel.dot(n)
			if into_speed > 1.4 and _bump_cooldown <= 0.0:
				_handle_hard_bump(n, maxf(into_speed, pre_speed))

	# 5. Roll the visual sphere accurately from actual ground displacement
	var moved := global_position - pre_pos
	moved.y = 0.0
	var dist := moved.length()
	if dist > 0.0005 and current_radius > 0.05:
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

		var p_xz := Vector2(prop.global_position.x, prop.global_position.z)
		var reach := current_radius + prop.collider_radius * 0.85
		if ball_xz.distance_squared_to(p_xz) <= reach * reach:
			if can_eat:
				_absorb_prop(prop)
			elif _bump_cooldown <= 0.0 and prop.pop_cooldown <= 0.0:
				var away := global_position - prop.global_position
				away.y = 0.0
				if away.length_squared() > 0.001:
					_handle_hard_bump(away.normalized(), _horiz_vel.length())


func _absorb_prop(prop: PickupProp) -> void:
	prop.stick_to_katamari(_ball_visual, current_radius)
	attached_props.append(prop)

	# Cubic volume growth (authentic Katamari scaling curve!)
	var vol := pow(current_radius, 3.0) + prop.growth_volume
	current_radius = minf(max_radius, pow(vol, 1.0 / 3.0))
	_sphere_shape.radius = current_radius
	global_position.y = current_radius

	if OS.has_feature("mobile"):
		Input.vibrate_handheld(16)

	item_picked_up.emit(prop, get_diameter())
	size_changed.emit(get_diameter(), attached_props.size())


func _handle_hard_bump(normal: Vector3, impact_speed: float) -> void:
	_bump_cooldown = 0.42
	# Arcade bounce-back impulse
	var bounce_spd := clampf(impact_speed * 0.72, 2.2, 6.2)
	_horiz_vel = normal * bounce_spd

	var strength := clampf(impact_speed / maxf(get_max_speed(), 1.0), 0.25, 1.0)
	bumped_obstacle.emit(strength)

	# High-speed slam into an oversized obstacle knocks 1-2 stuck items loose!
	if impact_speed >= bump_knockoff_speed and not attached_props.is_empty() and props_container != null:
		var drop_count := 2 if (impact_speed >= bump_knockoff_speed * 1.35 and attached_props.size() >= 2) else 1
		var popped := 0
		for i in range(drop_count):
			if attached_props.is_empty():
				break
			var loose: PickupProp = attached_props.pop_back()
			if not is_instance_valid(loose):
				continue
			var eject_dir := (normal + Vector3(randf_range(-0.6, 0.6), 0.0, randf_range(-0.6, 0.6))).normalized()
			var origin := global_position + eject_dir * (current_radius * 0.9) + Vector3.UP * 0.15
			loose.pop_off_katamari(props_container, origin, eject_dir)

			# Subtract a portion of volume so losing items actually matters
			var vol := maxf(pow(start_radius, 3.0), pow(current_radius, 3.0) - loose.growth_volume * 0.85)
			current_radius = pow(vol, 1.0 / 3.0)
			popped += 1

		if popped > 0:
			_sphere_shape.radius = current_radius
			global_position.y = current_radius
			if OS.has_feature("mobile"):
				Input.vibrate_handheld(50)
			items_knocked_loose.emit(popped, strength)
			size_changed.emit(get_diameter(), attached_props.size())
	elif OS.has_feature("mobile"):
		Input.vibrate_handheld(24)
