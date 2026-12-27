class_name GameHud
extends CanvasLayer
## Retro 90s Win95 / PlayStation 1 portrait mobile HUD:
## - Diameter gauge + quota bar + item count
## - Countdown timer + PS1 CRT filter toggle
## - Late-stage capitalism pickup quip ticker
## - Floating one-thumb VirtualJoystick
## - Start briefing & "Quarterly Performance Review" end screen

signal start_requested
signal restart_requested
signal crt_filter_toggled(enabled: bool)

var joystick: VirtualJoystick

var _size_label: Label
var _quota_bar: ProgressBar
var _items_label: Label
var _timer_label: Label
var _crt_button: Button
var _ticker_panel: PanelContainer
var _ticker_title: Label
var _ticker_quip: Label
var _start_overlay: PanelContainer
var _end_overlay: PanelContainer
var _end_grade_label: Label
var _end_stats_label: Label
var _end_roast_label: Label
var _crt_enabled: bool = true
var _ticker_timer: float = 0.0
var _target_diameter: float = 1.80


func _ready() -> void:
	layer = 10
	_build_ui()


func _process(delta: float) -> void:
	if _ticker_timer > 0.0:
		_ticker_timer -= delta
		if _ticker_timer <= 0.0:
			_ticker_panel.modulate.a = 0.0


func _make_box_style(bg: Color, border: Color, border_w: int = 3) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.border_color = border
	sb.set_border_width_all(border_w)
	sb.set_content_margin_all(12)
	sb.shadow_color = Color(0.0, 0.0, 0.0, 0.55)
	sb.shadow_size = 4
	sb.shadow_offset = Vector2(4, 4)
	return sb


func _build_ui() -> void:
	var root := Control.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(root)

	# 1. Floating one-thumb joystick sits beneath HUD buttons
	joystick = VirtualJoystick.new()
	root.add_child(joystick)

	# 2. Top-left Size & Quota Card
	var left_panel := PanelContainer.new()
	left_panel.position = Vector2(18, 22)
	left_panel.custom_minimum_size = Vector2(360, 128)
	left_panel.add_theme_stylebox_override("panel", _make_box_style(Color(0.11, 0.08, 0.22, 0.92), Color(0.0, 0.92, 0.86), 4))
	root.add_child(left_panel)

	var left_vb := VBoxContainer.new()
	left_vb.add_theme_constant_override("separation", 4)
	left_panel.add_child(left_vb)

	_size_label = Label.new()
	_size_label.text = "48 cm"
	_size_label.add_theme_font_size_override("font_size", 42)
	_size_label.add_theme_color_override("font_color", Color(1.0, 0.92, 0.25))
	left_vb.add_child(_size_label)

	_quota_bar = ProgressBar.new()
	_quota_bar.custom_minimum_size = Vector2(324, 22)
	_quota_bar.min_value = 0.0
	_quota_bar.max_value = 100.0
	_quota_bar.show_percentage = false
	var bar_bg := StyleBoxFlat.new()
	bar_bg.bg_color = Color(0.05, 0.03, 0.12)
	bar_bg.border_color = Color(0.8, 0.8, 0.9)
	bar_bg.set_border_width_all(2)
	var bar_fill := StyleBoxFlat.new()
	bar_fill.bg_color = Color(1.0, 0.24, 0.58)
	_quota_bar.add_theme_stylebox_override("background", bar_bg)
	_quota_bar.add_theme_stylebox_override("fill", bar_fill)
	left_vb.add_child(_quota_bar)

	_items_label = Label.new()
	_items_label.text = "QUOTA: 180 cm  |  ITEMS: 0"
	_items_label.add_theme_font_size_override("font_size", 18)
	_items_label.add_theme_color_override("font_color", Color(0.85, 0.98, 1.0))
	left_vb.add_child(_items_label)

	# 3. Top-right Timer & CRT Toggle Card
	var right_panel := PanelContainer.new()
	right_panel.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	right_panel.offset_left = -256
	right_panel.offset_top = 22
	right_panel.offset_right = -18
	right_panel.offset_bottom = 152
	right_panel.add_theme_stylebox_override("panel", _make_box_style(Color(0.11, 0.08, 0.22, 0.92), Color(1.0, 0.28, 0.60), 4))
	root.add_child(right_panel)

	var right_vb := VBoxContainer.new()
	right_vb.add_theme_constant_override("separation", 6)
	right_panel.add_child(right_vb)

	_timer_label = Label.new()
	_timer_label.text = "01:30"
	_timer_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_timer_label.add_theme_font_size_override("font_size", 42)
	_timer_label.add_theme_color_override("font_color", Color.WHITE)
	right_vb.add_child(_timer_label)

	_crt_button = Button.new()
	_crt_button.text = "PS1 CRT: ON"
	_crt_button.add_theme_font_size_override("font_size", 17)
	_crt_button.pressed.connect(_on_crt_pressed)
	right_vb.add_child(_crt_button)

	# 4. Satirical Late-Stage Capitalism Quip Ticker
	_ticker_panel = PanelContainer.new()
	_ticker_panel.set_anchors_preset(Control.PRESET_TOP_WIDE)
	_ticker_panel.offset_left = 24
	_ticker_panel.offset_right = -24
	_ticker_panel.offset_top = 168
	_ticker_panel.offset_bottom = 252
	_ticker_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_ticker_panel.add_theme_stylebox_override("panel", _make_box_style(Color(0.08, 0.05, 0.16, 0.88), Color(1.0, 0.92, 0.25), 3))
	_ticker_panel.modulate.a = 0.0
	root.add_child(_ticker_panel)

	var tick_vb := VBoxContainer.new()
	tick_vb.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_ticker_panel.add_child(tick_vb)

	_ticker_title = Label.new()
	_ticker_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_ticker_title.add_theme_font_size_override("font_size", 22)
	_ticker_title.add_theme_color_override("font_color", Color(0.0, 0.95, 0.88))
	tick_vb.add_child(_ticker_title)

	_ticker_quip = Label.new()
	_ticker_quip.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_ticker_quip.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_ticker_quip.add_theme_font_size_override("font_size", 18)
	_ticker_quip.add_theme_color_override("font_color", Color(1.0, 0.96, 0.88))
	tick_vb.add_child(_ticker_quip)

	# 5. Start Briefing Overlay
	_start_overlay = PanelContainer.new()
	_start_overlay.set_anchors_preset(Control.PRESET_CENTER)
	_start_overlay.offset_left = -310
	_start_overlay.offset_right = 310
	_start_overlay.offset_top = -250
	_start_overlay.offset_bottom = 250
	_start_overlay.add_theme_stylebox_override("panel", _make_box_style(Color(0.10, 0.07, 0.20, 0.96), Color(0.0, 0.95, 0.88), 5))
	root.add_child(_start_overlay)

	var start_vb := VBoxContainer.new()
	start_vb.add_theme_constant_override("separation", 16)
	start_vb.alignment = BoxContainer.ALIGNMENT_CENTER
	_start_overlay.add_child(start_vb)

	var title := Label.new()
	title.text = "LATE-STAGE\nKATAMARI '95"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 46)
	title.add_theme_color_override("font_color", Color(1.0, 0.90, 0.24))
	start_vb.add_child(title)

	var subtitle := Label.new()
	subtitle.text = "MEMO FROM MANAGEMENT:\nRoll up 180 cm of 90s bedroom clutter before rent doubles!\n\n- Drag anywhere with ONE THUMB (or WASD)\n- Start small: Exposure Bucks, CDs & Bills\n- Don't slam into giant furniture at full speed!"
	subtitle.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	subtitle.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	subtitle.add_theme_font_size_override("font_size", 21)
	subtitle.add_theme_color_override("font_color", Color(0.92, 0.94, 1.0))
	start_vb.add_child(subtitle)

	var start_btn := Button.new()
	start_btn.text = "CLOCK IN  (START)"
	start_btn.custom_minimum_size = Vector2(0, 74)
	start_btn.add_theme_font_size_override("font_size", 28)
	start_btn.add_theme_stylebox_override("normal", _make_box_style(Color(1.0, 0.22, 0.56), Color(1.0, 0.92, 0.25), 4))
	start_btn.pressed.connect(func():
		_start_overlay.visible = false
		start_requested.emit()
	)
	start_vb.add_child(start_btn)

	# 6. End-of-Round "Quarterly Performance Review" Overlay
	_end_overlay = PanelContainer.new()
	_end_overlay.set_anchors_preset(Control.PRESET_CENTER)
	_end_overlay.offset_left = -310
	_end_overlay.offset_right = 310
	_end_overlay.offset_top = -260
	_end_overlay.offset_bottom = 260
	_end_overlay.visible = false
	_end_overlay.add_theme_stylebox_override("panel", _make_box_style(Color(0.10, 0.07, 0.20, 0.97), Color(1.0, 0.90, 0.24), 5))
	root.add_child(_end_overlay)

	var end_vb := VBoxContainer.new()
	end_vb.add_theme_constant_override("separation", 14)
	end_vb.alignment = BoxContainer.ALIGNMENT_CENTER
	_end_overlay.add_child(end_vb)

	var end_hdr := Label.new()
	end_hdr.text = "QUARTERLY REVIEW"
	end_hdr.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	end_hdr.add_theme_font_size_override("font_size", 36)
	end_hdr.add_theme_color_override("font_color", Color(0.0, 0.95, 0.88))
	end_vb.add_child(end_hdr)

	_end_grade_label = Label.new()
	_end_grade_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_end_grade_label.add_theme_font_size_override("font_size", 42)
	_end_grade_label.add_theme_color_override("font_color", Color(1.0, 0.92, 0.25))
	end_vb.add_child(_end_grade_label)

	_end_stats_label = Label.new()
	_end_stats_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_end_stats_label.add_theme_font_size_override("font_size", 24)
	end_vb.add_child(_end_stats_label)

	_end_roast_label = Label.new()
	_end_roast_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_end_roast_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_end_roast_label.add_theme_font_size_override("font_size", 21)
	_end_roast_label.add_theme_color_override("font_color", Color(1.0, 0.72, 0.84))
	end_vb.add_child(_end_roast_label)

	var retry_btn := Button.new()
	retry_btn.text = "WORK OVERTIME  (RETRY)"
	retry_btn.custom_minimum_size = Vector2(0, 72)
	retry_btn.add_theme_font_size_override("font_size", 26)
	retry_btn.add_theme_stylebox_override("normal", _make_box_style(Color(0.0, 0.68, 0.66), Color(1.0, 0.92, 0.25), 4))
	retry_btn.pressed.connect(func():
		_end_overlay.visible = false
		restart_requested.emit()
	)
	end_vb.add_child(retry_btn)


func _on_crt_pressed() -> void:
	_crt_enabled = not _crt_enabled
	_crt_button.text = "PS1 CRT: ON" if _crt_enabled else "PS1 CRT: OFF"
	crt_filter_toggled.emit(_crt_enabled)


func set_target_diameter(target_m: float) -> void:
	_target_diameter = target_m


func update_size(diameter_m: float, item_count: int) -> void:
	var cm := int(round(diameter_m * 100.0))
	var target_cm := int(round(_target_diameter * 100.0))
	_size_label.text = "%d cm" % cm
	_quota_bar.value = clampf((diameter_m / _target_diameter) * 100.0, 0.0, 100.0)
	_items_label.text = "QUOTA: %d cm  |  ITEMS: %d" % [target_cm, item_count]
	if diameter_m >= _target_diameter:
		_size_label.add_theme_color_override("font_color", Color(0.32, 1.0, 0.56))
	else:
		_size_label.add_theme_color_override("font_color", Color(1.0, 0.92, 0.25))


func update_timer(seconds_left: float) -> void:
	var s := maxi(0, int(ceil(seconds_left)))
	var mins := s / 60
	var secs := s % 60
	_timer_label.text = "%02d:%02d" % [mins, secs]
	if seconds_left <= 15.0:
		_timer_label.add_theme_color_override("font_color", Color(1.0, 0.28, 0.34))
	else:
		_timer_label.add_theme_color_override("font_color", Color.WHITE)


func show_ticker(title_text: String, quip_text: String, accent: Color = Color(0.0, 0.95, 0.88)) -> void:
	_ticker_title.text = title_text
	_ticker_title.add_theme_color_override("font_color", accent)
	_ticker_quip.text = quip_text
	_ticker_panel.modulate.a = 1.0
	_ticker_timer = 2.6


func show_end_screen(diameter_m: float, item_count: int, won: bool) -> void:
	var cm := int(round(diameter_m * 100.0))
	var grade := "F - EVICTED"
	var roast := "Landlord kept your deposit AND billed you for breathing."
	if diameter_m >= 2.25:
		grade = "S - SYNERGY OVERLORD"
		roast = "You liquidated the entire apartment! Management rewards you with 1 cold slice of pizza."
	elif diameter_m >= _target_diameter:
		grade = "A - QUOTA CRUSHER"
		roast = "Rent is paid! (Next month's rent has been adjusted +40% for inflation.)"
	elif diameter_m >= 1.25:
		grade = "B - UNPAID INTERN"
		roast = "Solid hustle, zero equity. Almost big enough to roll up that futon!"

	_end_grade_label.text = grade
	_end_stats_label.text = "FINAL SIZE: %d cm  |  CLUTTER ROLLED: %d" % [cm, item_count]
	_end_roast_label.text = roast
	_end_overlay.visible = true
	joystick.reset_stick()
