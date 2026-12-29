class_name CameraRig
extends Node3D
## Dramatic Katamari-style Portrait 9:16 chase camera with LOW / MID / HIGH POV
## presets tuned for the 12 cm micro-scale starting Katamari, smooth dynamic FOV
## surge, high-altitude panoramic vantage (elevated desk/island/loft bed/balcony/kiosk
## vista boost), smooth Sprint 6 Under-Furniture Camera Duck (ignoring tall open
## storefront portals with clearance >= 1.8m), and full manual 360-degree camera
## orbit (Q/E, J/L, Right-Mouse drag, and add_manual_yaw()).

const OPEN_PORTAL_CLEARANCE_MIN := 1.8

const POV_MODES := [
	{"label": "LOW", "fov": 54.0, "base_dist": 0.56, "dist_per_r": 4.15, "base_h": 0.25, "h_per_r": 2.05, "look_y": 1.05},
	{"label": "MID", "fov": 58.0, "base_dist": 1.05, "dist_per_r": 4.45, "base_h": 0.78, "h_per_r": 2.50, "look_y": 0.60},
	{"label": "HIGH", "fov": 62.0, "base_dist": 1.85, "dist_per_r": 4.85, "base_h": 1.65, "h_per_r": 3.05, "look_y": 0.25},
]

@export var target_path: NodePath
@export var follow_smooth: float = 9.2
@export var yaw_follow_speed: float = 0.55
@export var manual_yaw_speed: float = 2.15
@export var manual_turn_pause: float = 1.2
@export var rmb_orbit_sensitivity: float = 0.0065
@export var default_room_half_size: float = 14.0

var target: KatamariBall = null
var mode_index: int = 0
var _camera: Camera3D = null
var _current_yaw: float = 0.0
var _current_fov: float = 54.0
var _elev_cam_factor: float = 0.0
var _under_duck: float = 0.0
var _last_under_clearance: float = 0.0
var _shake_trauma: float = 0.0
var _look_ahead: Vector3 = Vector3.ZERO
var _manual_turn_pause_timer: float = 0.0
var _rmb_dragging: bool = false


func _ready() -> void:
	_camera = Camera3D.new()
	_current_fov = float(POV_MODES[mode_index]["fov"])
	_camera.fov = _current_fov
	_camera.near = 0.03
	_camera.far = 125.0
	add_child(_camera)

	if not target_path.is_empty():
		target = get_node_or_null(target_path) as KatamariBall


func cycle_pov_mode() -> String:
	mode_index = (mode_index + 1) % POV_MODES.size()
	_current_fov = float(POV_MODES[mode_index]["fov"])
	_camera.fov = _current_fov
	return str(POV_MODES[mode_index]["label"])


func add_manual_yaw(delta_rad: float) -> void:
	if absf(delta_rad) <= 0.00001:
		return
	_current_yaw += delta_rad
	_manual_turn_pause_timer = manual_turn_pause


func add_shake(amount: float) -> void:
	_shake_trauma = minf(1.0, _shake_trauma + amount)


func reset_camera() -> void:
	_current_yaw = 0.0
	_elev_cam_factor = 0.0
	_under_duck = 0.0
	_last_under_clearance = 0.0
	_shake_trauma = 0.0
	_look_ahead = Vector3.ZERO
	_manual_turn_pause_timer = 0.0
	_rmb_dragging = false
	_current_fov = float(POV_MODES[mode_index]["fov"])
	if _camera != null:
		_camera.fov = _current_fov
	if target != null:
		global_position = target.global_position


func _unhandled_input(event: InputEvent) -> void:
	if target == null or not target.controls_enabled:
		_rmb_dragging = false
		return
	if event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_RIGHT:
			_rmb_dragging = mb.pressed
	elif event is InputEventMouseMotion:
		var mm := event as InputEventMouseMotion
		if _rmb_dragging or (mm.button_mask & MOUSE_BUTTON_MASK_RIGHT) != 0:
			add_manual_yaw(-mm.relative.x * rmb_orbit_sensitivity)


func _process(delta: float) -> void:
	if target == null:
		return

	if _manual_turn_pause_timer > 0.0:
		_manual_turn_pause_timer = maxf(0.0, _manual_turn_pause_timer - delta)

	var r := target.current_radius
	var m: Dictionary = POV_MODES[mode_index]

	# High-altitude panoramic vantage: when up on a 0.76-1.48m desk, loft bed, island, 2F balcony,
	# or kiosk roof, subtly raise & pitch CAM: LOW (and MID) down so overlooking the room feels breathtaking!
	var support_y := maxf(0.0, target.global_position.y - r)
	var target_elev_t := clampf((support_y - 0.30) / 0.85, 0.0, 1.0)
	_elev_cam_factor = lerpf(_elev_cam_factor, target_elev_t, minf(1.0, 4.5 * delta))
	var elev_height_boost := _elev_cam_factor * 0.44 if mode_index == 0 else (_elev_cam_factor * 0.22 if mode_index == 1 else 0.0)
	var elev_dist_boost := _elev_cam_factor * 0.26 if mode_index == 0 else (_elev_cam_factor * 0.12 if mode_index == 1 else 0.0)
	var elev_look_drop := _elev_cam_factor * 0.20 if mode_index == 0 else (_elev_cam_factor * 0.10 if mode_index == 1 else 0.0)

	# Smooth Under-Furniture Camera Duck: gently dip & pull closer underneath low tables/desks/loft beds
	# while IGNORING tall open portals (storefront_arch, clearance >= 1.8m)!
	var clearance := float(target.under_furniture_clearance)
	var under_now := (
		target.controls_enabled
		and bool(target.is_under_furniture)
		and (clearance <= 0.0 or clearance < OPEN_PORTAL_CLEARANCE_MIN)
	)
	if under_now and clearance > 0.0:
		_last_under_clearance = clearance
	var target_under_duck := 1.0 if under_now else 0.0
	var duck_lerp_rate := 6.5 if target_under_duck > _under_duck else 5.0
	_under_duck = lerpf(_under_duck, target_under_duck, minf(1.0, duck_lerp_rate * delta))

	var base_dist := float(m["base_dist"]) + r * float(m["dist_per_r"]) + elev_dist_boost
	var base_height := float(m["base_h"]) + r * float(m["h_per_r"]) + elev_height_boost
	var duck_dist_scale := 0.42 if mode_index == 2 else (0.32 if mode_index == 1 else 0.22)
	var desired_dist := base_dist * (1.0 - _under_duck * duck_dist_scale)
	var duck_clearance_h := (_last_under_clearance - 0.10 - r) if (_last_under_clearance > 0.0 and _last_under_clearance < OPEN_PORTAL_CLEARANCE_MIN) else 0.22
	var duck_target_h := minf(base_height, maxf(0.13 + r * 0.72, duck_clearance_h))
	var desired_height := lerpf(base_height, duck_target_h, _under_duck)
	var look_y_mult := float(m["look_y"]) * (1.0 - _under_duck * 0.35)

	# Manual keyboard orbit (Q/E and J/L)
	var manual_dir := 0.0
	if target.controls_enabled:
		if Input.is_key_pressed(KEY_Q) or Input.is_key_pressed(KEY_J):
			manual_dir += 1.0
		if Input.is_key_pressed(KEY_E) or Input.is_key_pressed(KEY_L):
			manual_dir -= 1.0
		if absf(manual_dir) > 0.01:
			add_manual_yaw(manual_dir * manual_yaw_speed * delta)

		# Gentle passive auto-follow (paused for manual_turn_pause after any manual orbit)
		if _manual_turn_pause_timer <= 0.0 and not _rmb_dragging:
			var steer := target.steer_input
			if steer.length_squared() < 0.01:
				steer = Input.get_vector("move_left", "move_right", "move_up", "move_down")
			if absf(steer.x) > 0.28 and steer.y < 0.65:
				_current_yaw -= steer.x * yaw_follow_speed * delta

	rotation.y = lerp_angle(rotation.y, _current_yaw, minf(1.0, 10.0 * delta))

	var vel := target.velocity
	vel.y = 0.0
	_look_ahead = _look_ahead.lerp(vel * 0.16, minf(1.0, 5.0 * delta))

	var desired_pivot := target.global_position + _look_ahead
	global_position = global_position.lerp(desired_pivot, minf(1.0, follow_smooth * delta))

	# Dynamic FOV kick (up to +5.5 deg at full momentum / dash)
	var speed_ratio := target.get_speed_ratio()
	var dash_bonus := 2.5 if target.is_dashing() else 0.0
	var fov_bonus := minf(5.5, maxf(0.0, speed_ratio - 0.55) * 6.5 + dash_bonus)
	var target_fov := float(m["fov"]) + fov_bonus
	_current_fov = lerpf(_current_fov, target_fov, minf(1.0, 8.0 * delta))
	_camera.fov = _current_fov

	var sx := 0.0
	var sy := 0.0
	if _shake_trauma > 0.001:
		var shake := _shake_trauma * _shake_trauma * 0.18
		sx = randf_range(-shake, shake)
		sy = randf_range(-shake, shake)
		_shake_trauma = maxf(0.0, _shake_trauma - delta * 2.6)

	# Keep camera cleanly inside room perimeter walls while preserving crisp orbit responsiveness
	var room_half := target.room_half_size if target.room_half_size > 0.0 else default_room_half_size
	var cam_bound := maxf(4.0, room_half - 0.50)
	var desired_world := Vector3(
		clampf(global_position.x + sin(rotation.y) * desired_dist + sx, -cam_bound, cam_bound),
		global_position.y + desired_height + sy,
		clampf(global_position.z + cos(rotation.y) * desired_dist, -cam_bound, cam_bound)
	)
	var cam_local := to_local(desired_world)
	var cam_lerp_speed := 14.5 if (_rmb_dragging or absf(manual_dir) > 0.01) else 8.5
	_camera.position = _camera.position.lerp(cam_local, minf(1.0, cam_lerp_speed * delta))
	_camera.look_at(global_position + Vector3.UP * (r * look_y_mult - elev_look_drop), Vector3.UP)
