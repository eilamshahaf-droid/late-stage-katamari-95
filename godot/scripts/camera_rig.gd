class_name CameraRig
extends Node3D
## Dramatic Katamari-style Portrait 9:16 chase camera with LOW / MID / HIGH POV
## presets so tiny starter props feel eye-level and furniture looms like towers.

const POV_MODES := [
	{"label": "LOW", "fov": 54.0, "base_dist": 0.95, "dist_per_r": 4.15, "base_h": 0.44, "h_per_r": 2.10, "look_y": 1.05},
	{"label": "MID", "fov": 58.0, "base_dist": 1.55, "dist_per_r": 4.45, "base_h": 1.08, "h_per_r": 2.55, "look_y": 0.60},
	{"label": "HIGH", "fov": 62.0, "base_dist": 2.35, "dist_per_r": 4.85, "base_h": 2.05, "h_per_r": 3.10, "look_y": 0.25},
]

@export var target_path: NodePath
@export var follow_smooth: float = 9.0
@export var yaw_follow_speed: float = 1.75

var target: KatamariBall = null
var mode_index: int = 0
var _camera: Camera3D = null
var _current_yaw: float = 0.0
var _shake_trauma: float = 0.0
var _look_ahead: Vector3 = Vector3.ZERO


func _ready() -> void:
	_camera = Camera3D.new()
	_camera.fov = float(POV_MODES[mode_index]["fov"])
	_camera.near = 0.08
	_camera.far = 90.0
	add_child(_camera)

	if not target_path.is_empty():
		target = get_node_or_null(target_path) as KatamariBall


func cycle_pov_mode() -> String:
	mode_index = (mode_index + 1) % POV_MODES.size()
	_camera.fov = float(POV_MODES[mode_index]["fov"])
	return str(POV_MODES[mode_index]["label"])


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
	var m: Dictionary = POV_MODES[mode_index]
	var desired_dist := float(m["base_dist"]) + r * float(m["dist_per_r"])
	var desired_height := float(m["base_h"]) + r * float(m["h_per_r"])

	var steer := target.steer_input
	if steer.length_squared() < 0.01:
		steer = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	if absf(steer.x) > 0.24 and steer.y < 0.65:
		_current_yaw -= steer.x * yaw_follow_speed * delta

	rotation.y = lerp_angle(rotation.y, _current_yaw, 6.5 * delta)

	var vel := target.velocity
	vel.y = 0.0
	_look_ahead = _look_ahead.lerp(vel * 0.16, 5.0 * delta)

	var desired_pivot := target.global_position + _look_ahead
	global_position = global_position.lerp(desired_pivot, follow_smooth * delta)

	var cam_local := Vector3(0.0, desired_height, desired_dist)
	if _shake_trauma > 0.001:
		var shake := _shake_trauma * _shake_trauma * 0.18
		cam_local.x += randf_range(-shake, shake)
		cam_local.y += randf_range(-shake, shake)
		_shake_trauma = maxf(0.0, _shake_trauma - delta * 2.5)

	_camera.position = _camera.position.lerp(cam_local, 8.0 * delta)
	_camera.look_at(global_position + Vector3.UP * (r * float(m["look_y"])), Vector3.UP)
