class_name CameraRig
extends Node3D
## Dynamic Portrait 9:16 follow camera that smoothly zooms out as the Katamari
## grows, leads slightly in the roll direction, and adds punchy bump shake.

@export var target_path: NodePath
@export var base_distance: float = 2.65
@export var distance_per_radius: float = 4.6
@export var base_height: float = 2.05
@export var height_per_radius: float = 3.1
@export var follow_smooth: float = 8.5
@export var yaw_follow_speed: float = 1.65

var target: KatamariBall = null
var _camera: Camera3D = null
var _current_yaw: float = 0.0
var _shake_trauma: float = 0.0
var _look_ahead: Vector3 = Vector3.ZERO


func _ready() -> void:
	_camera = Camera3D.new()
	_camera.fov = 62.0 # Generous vertical FOV for 9:16 portrait visibility
	_camera.near = 0.1
	_camera.far = 75.0
	add_child(_camera)

	if not target_path.is_empty():
		target = get_node_or_null(target_path) as KatamariBall


func add_shake(amount: float) -> void:
	_shake_trauma = minf(1.0, _shake_trauma + amount)


func reset_camera() -> void:
	_current_yaw = 0.0
	_shake_trauma = 0.0
	_look_ahead = Vector3.ZERO
	if target != null:
		global_position = target.global_position


func _process(delta: float) -> void:
	if target == null:
		return

	var r := target.current_radius
	var desired_dist := base_distance + r * distance_per_radius
	var desired_height := base_height + r * height_per_radius

	# Gentle Hole.io-style camera yaw drift when steering left/right
	var steer := target.steer_input
	if steer.length_squared() < 0.01:
		steer = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	if absf(steer.x) > 0.25 and steer.y < 0.65:
		_current_yaw -= steer.x * yaw_follow_speed * delta

	rotation.y = lerp_angle(rotation.y, _current_yaw, 6.0 * delta)

	# Smooth look-ahead offset in movement direction so portrait view shows upcoming clutter
	var vel := target.velocity
	vel.y = 0.0
	var desired_lead := vel * 0.18
	_look_ahead = _look_ahead.lerp(desired_lead, 4.5 * delta)

	var desired_pivot := target.global_position + _look_ahead
	global_position = global_position.lerp(desired_pivot, follow_smooth * delta)

	# Position camera behind and above pivot
	var cam_local := Vector3(0.0, desired_height, desired_dist)
	if _shake_trauma > 0.001:
		var shake := _shake_trauma * _shake_trauma * 0.22
		cam_local.x += randf_range(-shake, shake)
		cam_local.y += randf_range(-shake, shake)
		_shake_trauma = maxf(0.0, _shake_trauma - delta * 2.4)

	_camera.position = _camera.position.lerp(cam_local, 7.5 * delta)
	_camera.look_at(global_position + Vector3.UP * (r * 0.35), Vector3.UP)
