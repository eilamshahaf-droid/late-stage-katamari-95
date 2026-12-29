extends Node3D
## Root game coordinator for Late-Stage Katamari '95.
## Connects the 90s Bedroom RoomBuilder, KatamariBall, Portrait CameraRig,
## Neo-PS1 post-process CRT overlay, RetroSfx, and GameHud.

@export var round_duration_sec: float = 155.0
@export var target_diameter_m: float = 0.78 # 78 cm Studio '95 quota
@export var s_rank_diameter_m: float = 1.18 # 118 cm Studio '95 S-Rank

var _room: RoomBuilder
var _ball: KatamariBall
var _cam_rig: CameraRig
var _hud: GameHud
var _sfx: RetroSfx
var _post_rect: ColorRect

var _time_left: float = 155.0
var _round_active: bool = false
var _quota_reached: bool = false
var _run_seed: int = 1995


func _ready() -> void:
	# 1. Room shell & lighting
	_room = RoomBuilder.new()
	_room.name = "RoomBuilder"
	add_child(_room)
	_room.build_room_shell()

	# 2. Player Katamari ball
	_ball = KatamariBall.new()
	_ball.name = "KatamariBall"
	_ball.props_container = _room.props_root
	add_child(_ball)

	# 3. Portrait dynamic zoom camera rig
	_cam_rig = CameraRig.new()
	_cam_rig.name = "CameraRig"
	_cam_rig.target = _ball
	add_child(_cam_rig)
	_ball.camera_rig = _cam_rig

	# 4. Procedural retro audio
	_sfx = RetroSfx.new()
	_sfx.name = "RetroSfx"
	add_child(_sfx)

	# 5. Neo-PS1 subtle Bayer dither & CRT scanline post-process layer (under HUD)
	var post_layer := CanvasLayer.new()
	post_layer.name = "NeoPs1PostLayer"
	post_layer.layer = 5
	add_child(post_layer)

	_post_rect = ColorRect.new()
	_post_rect.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_post_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var post_mat := ShaderMaterial.new()
	post_mat.shader = load("res://assets/shaders/neo_ps1_post.gdshader") as Shader
	_post_rect.material = post_mat
	post_layer.add_child(_post_rect)

	# 6. Retro 90s Mobile HUD + Floating One-Thumb Joystick
	_hud = GameHud.new()
	_hud.name = "GameHud"
	add_child(_hud)
	_hud.set_target_diameter(target_diameter_m)

	# Wire signals
	_hud.joystick.steer_changed.connect(func(v: Vector2): _ball.steer_input = v)
	_hud.start_requested.connect(_start_round)
	_hud.restart_requested.connect(_restart_round)
	_hud.crt_filter_toggled.connect(func(on: bool): _post_rect.visible = on)

	_ball.size_changed.connect(_on_ball_size_changed)
	_ball.item_picked_up.connect(_on_item_picked_up)
	_ball.items_knocked_loose.connect(_on_items_knocked_loose)
	_ball.bumped_obstacle.connect(_on_bumped_obstacle)

	# Populate initial bedroom props behind start screen so the room looks alive
	_ball.controls_enabled = false
	_ball.world_props = _room.populate_props(_run_seed)
	_hud.update_size(_ball.get_diameter(), 0)
	_hud.update_timer(round_duration_sec)


func _start_round() -> void:
	_time_left = round_duration_sec
	_quota_reached = false
	_round_active = true
	_ball.controls_enabled = true
	_hud.show_ticker("SHIFT STARTED!", "Roll up tiny 90s junk first to grow!", Color(1.0, 0.92, 0.25))


func _restart_round() -> void:
	_run_seed += 1
	_ball.reset_ball()
	_cam_rig.reset_camera()
	_ball.world_props = _room.populate_props(_run_seed)
	_hud.update_size(_ball.get_diameter(), 0)
	_hud.update_timer(round_duration_sec)
	_start_round()


func _process(delta: float) -> void:
	if Input.is_action_just_pressed("restart") and not _round_active:
		_restart_round()
		return

	if not _round_active:
		return

	_time_left -= delta
	_hud.update_timer(_time_left)
	if _time_left <= 0.0:
		_finish_round()


func _finish_round() -> void:
	_round_active = false
	_ball.controls_enabled = false
	_ball.steer_input = Vector2.ZERO
	var won := _ball.get_diameter() >= target_diameter_m
	_sfx.play_round_end(won)
	_hud.show_end_screen(_ball.get_diameter(), _ball.attached_props.size(), won)


func _on_ball_size_changed(new_diameter_m: float, item_count: int) -> void:
	_hud.update_size(new_diameter_m, item_count)
	if not _quota_reached and new_diameter_m >= target_diameter_m:
		_quota_reached = true
		_sfx.play_milestone()
		_cam_rig.add_shake(0.35)
		_hud.show_ticker(
			"QUOTA CRUSHED! (%d cm)" % int(round(target_diameter_m * 100.0)),
			"Keep rolling past %d cm for an S-Rank Synergy Bonus!" % int(round(s_rank_diameter_m * 100.0)),
			Color(0.32, 1.0, 0.56)
		)


func _on_item_picked_up(prop: PickupProp, _new_diameter_m: float) -> void:
	_sfx.play_pickup(prop.tier)
	if prop.tier >= 4:
		_cam_rig.add_shake(0.32)
	_hud.show_ticker("+ " + prop.display_name, prop.pick_random_quip(), Color(0.0, 0.95, 0.88))


func _on_items_knocked_loose(count: int, impact_strength: float) -> void:
	_sfx.play_bump(true)
	_cam_rig.add_shake(clampf(impact_strength * 0.75, 0.35, 0.85))
	var plural := "ITEMS" if count > 1 else "ITEM"
	_hud.show_ticker(
		"OUCH! -%d %s KNOCKED LOOSE!" % [count, plural],
		"Too big for your current paycheck—slow down or grow bigger!",
		Color(1.0, 0.28, 0.42)
	)


func _on_bumped_obstacle(impact_strength: float) -> void:
	_sfx.play_bump(false)
	_cam_rig.add_shake(impact_strength * 0.35)
