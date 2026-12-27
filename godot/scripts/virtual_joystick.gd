class_name VirtualJoystick
extends Control
## Floating one-thumb portrait joystick for Android & mouse-emulated desktop play.
## Touch anywhere in the play area -> anchors ring under thumb -> drag to roll.

signal steer_changed(direction: Vector2)

@export var max_radius: float = 104.0
@export var deadzone: float = 0.10
@export var base_color: Color = Color(0.0, 0.88, 0.84, 0.42)
@export var rim_color: Color = Color(1.0, 0.92, 0.28, 0.88)
@export var knob_color: Color = Color(1.0, 0.24, 0.58, 0.90)

var output: Vector2 = Vector2.ZERO
var _touch_index: int = -1
var _origin: Vector2 = Vector2.ZERO
var _knob_offset: Vector2 = Vector2.ZERO
var _active: bool = false


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_PASS
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)


func reset_stick() -> void:
	_active = false
	_touch_index = -1
	_knob_offset = Vector2.ZERO
	output = Vector2.ZERO
	steer_changed.emit(Vector2.ZERO)
	queue_redraw()


func _gui_input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var ev := event as InputEventScreenTouch
		if ev.pressed and _touch_index == -1:
			# Ignore top HUD strip (top 18% of portrait screen)
			if ev.position.y < size.y * 0.18:
				return
			_touch_index = ev.index
			_origin = ev.position
			_knob_offset = Vector2.ZERO
			_active = true
			output = Vector2.ZERO
			steer_changed.emit(Vector2.ZERO)
			queue_redraw()
		elif not ev.pressed and ev.index == _touch_index:
			reset_stick()

	elif event is InputEventScreenDrag:
		var ev := event as InputEventScreenDrag
		if _active and ev.index == _touch_index:
			var delta := ev.position - _origin
			var dist := delta.length()
			if dist > max_radius:
				delta = delta.normalized() * max_radius
				dist = max_radius
			_knob_offset = delta
			var norm := dist / max_radius
			if norm < deadzone:
				output = Vector2.ZERO
			else:
				var scaled := (norm - deadzone) / (1.0 - deadzone)
				output = delta.normalized() * scaled
			steer_changed.emit(output)
			queue_redraw()


func _draw() -> void:
	if not _active:
		# Subtle idle hint ring near lower-center thumb zone
		var hint_center := Vector2(size.x * 0.5, size.y * 0.82)
		draw_arc(hint_center, 58.0, 0.0, TAU, 24, Color(1.0, 1.0, 1.0, 0.16), 3.0)
		draw_circle(hint_center, 14.0, Color(1.0, 1.0, 1.0, 0.18))
		return

	# Active floating Neo-PS1 ring + thumb knob
	draw_circle(_origin, max_radius, Color(0.05, 0.04, 0.12, 0.30))
	draw_arc(_origin, max_radius, 0.0, TAU, 24, rim_color, 4.0)
	draw_arc(_origin, max_radius * 0.55, 0.0, TAU, 18, base_color, 2.0)

	var knob_pos := _origin + _knob_offset
	draw_line(_origin, knob_pos, rim_color, 4.0)
	draw_circle(knob_pos, 34.0, knob_color)
	draw_arc(knob_pos, 34.0, 0.0, TAU, 16, Color.WHITE, 3.0)
