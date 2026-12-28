class_name RetroSfx
extends Node
## Zero-asset procedural PS1-era / Katamari-style retro sound synthesizer.
## Pre-bakes tiny 16-bit 22050Hz AudioStreamWAV clips in RAM once at _ready()
## so Android & desktop playback has zero GC spikes and near-zero CPU overhead.
##
## Synced with web `docs/audio.js` (StudioAudio):
## - Multi-tier & material-specific pickup clips (metal, paper, plastic, glass, heavy)
##   with pentatonic combo pitch-climbing
## - 3-level bump feedback ("soft", "medium", "heavy" / knocked_loose)
## - Hollow furniture shake rattle + wooden clatter ticks, under-furniture duck whoosh,
##   high-landmark summit celesta chime, and hidden-stash discovery sparkle
## - Turbo dash whoosh, brake skid puff, grounded landing thump
## - Joyful Katamari zone fanfare, triumphant 90s quota/milestone flourish,
##   and win/loss round-end jingles (victory brass vs. comical wah-wah)

const SAMPLE_RATE := 22050
const PENTATONIC_SEMITONES := [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28]

var _players: Array[AudioStreamPlayer] = []
var _next_player: int = 0
var _sfx_muted: bool = false

# Pickup foley clips
var _wav_pickup_metal: AudioStreamWAV
var _wav_pickup_paper: AudioStreamWAV
var _wav_pickup_plastic: AudioStreamWAV
var _wav_pickup_glass: AudioStreamWAV
var _wav_pickup_heavy: AudioStreamWAV

# Impact, exploration & movement clips
var _wav_bump_soft: AudioStreamWAV
var _wav_bump_medium: AudioStreamWAV
var _wav_bump_heavy: AudioStreamWAV
var _wav_furniture_shake: AudioStreamWAV
var _wav_furniture_shake_big: AudioStreamWAV
var _wav_under_enter: AudioStreamWAV
var _wav_under_exit: AudioStreamWAV
var _wav_summit_chime: AudioStreamWAV
var _wav_discovery: AudioStreamWAV
var _wav_dash: AudioStreamWAV
var _wav_brake_skid: AudioStreamWAV
var _wav_landing: AudioStreamWAV

# Fanfares & round-end jingles
var _wav_zone_fanfare: AudioStreamWAV
var _wav_quota_fanfare: AudioStreamWAV
var _wav_victory: AudioStreamWAV
var _wav_gameover: AudioStreamWAV


func _ready() -> void:
	# 12-voice round-robin pool prevents fast pickup combos + fanfares from clipping each other
	for i in range(12):
		var p := AudioStreamPlayer.new()
		p.volume_db = -6.0
		add_child(p)
		_players.append(p)

	_wav_pickup_metal = _synth_metal_clink(660.0, 0.14)
	_wav_pickup_paper = _synth_paper_snap(520.0, 0.11)
	_wav_pickup_plastic = _synth_bubble_pop(360.0, 690.0, 0.11)
	_wav_pickup_glass = _synth_glass_clink(920.0, 0.17)
	_wav_pickup_heavy = _synth_heavy_pickup(0.24)

	_wav_bump_soft = _synth_chirp(112.0, 52.0, 0.08, "sine")
	_wav_bump_medium = _synth_boing(155.0, 82.0, 128.0, 0.15)
	_wav_bump_heavy = _synth_crash_scatter(0.28)
	_wav_furniture_shake = _synth_furniture_shake(2, 0.28)
	_wav_furniture_shake_big = _synth_furniture_shake(5, 0.40)
	_wav_under_enter = _synth_under_duck(true, 0.18)
	_wav_under_exit = _synth_under_duck(false, 0.18)
	_wav_summit_chime = _synth_summit_chime(0.46)
	_wav_discovery = _synth_discovery(0.42)
	_wav_dash = _synth_dash_whoosh(0.21)
	_wav_brake_skid = _synth_skid_puff(0.13)
	_wav_landing = _synth_chirp(128.0, 42.0, 0.10, "tri")

	_wav_zone_fanfare = _synth_arpeggio([523.25, 659.25, 783.99, 987.77, 1174.66], 0.068, "tri")
	_wav_quota_fanfare = _synth_arpeggio([523.25, 587.33, 659.25, 783.99, 880.0, 1046.5], 0.055, "square")
	_wav_victory = _synth_arpeggio([523.25, 659.25, 783.99, 1046.5, 880.0, 1046.5], 0.095, "square")
	_wav_gameover = _synth_wah_gameover(0.88)


func set_sfx_muted(muted: bool) -> void:
	_sfx_muted = muted


func toggle_sfx_muted() -> bool:
	_sfx_muted = not _sfx_muted
	return _sfx_muted


func is_sfx_muted() -> bool:
	return _sfx_muted


## Plays a multi-tier, material-flavored pickup tone with optional pentatonic combo climb.
## Backwards-compatible with 1-arg calls: `play_pickup(prop.tier)`.
func play_pickup(tier: int, material_tag: String = "", combo: int = 0) -> void:
	var combo_idx := clampi(combo, 0, PENTATONIC_SEMITONES.size() - 1)
	var semi := float(PENTATONIC_SEMITONES[combo_idx])
	var tier_shift := 2.0 if tier <= 0 else (0.0 if tier == 1 else (-2.0 if tier == 2 else (-4.0 if tier == 3 else -6.0)))
	var combo_pitch := pow(2.0, (semi + tier_shift) / 12.0) * randf_range(0.985, 1.015)

	var mat := material_tag.to_lower()
	if mat.is_empty():
		if tier >= 4:
			mat = "heavy"
		elif tier == 0:
			mat = "metal"
		else:
			mat = "plastic"

	match mat:
		"glass":
			_play_stream(_wav_pickup_glass, clampf(combo_pitch, 0.60, 2.15), -5.0)
		"metal":
			_play_stream(_wav_pickup_metal, clampf(combo_pitch, 0.55, 2.2), -5.5)
		"paper":
			_play_stream(_wav_pickup_paper, clampf(combo_pitch, 0.65, 2.0), -6.0)
		"heavy":
			_play_stream(_wav_pickup_heavy, clampf(0.92 + float(combo_idx) * 0.03, 0.85, 1.45), -3.0)
		_:
			if tier >= 3:
				_play_stream(_wav_pickup_heavy, clampf(combo_pitch * 0.9, 0.75, 1.6), -4.5)
			else:
				_play_stream(_wav_pickup_plastic, clampf(combo_pitch, 0.6, 2.1), -6.0)


## Plays bump feedback. Compatible with `play_bump(true/false)` and optional severity string:
## "soft" | "medium" | "heavy".
func play_bump(knocked_loose: bool = false, severity: String = "") -> void:
	var level := severity.to_lower()
	if level.is_empty():
		level = "heavy" if knocked_loose else "medium"

	match level:
		"soft":
			_play_stream(_wav_bump_soft, randf_range(0.94, 1.06), -7.5)
		"heavy":
			_play_stream(_wav_bump_heavy, randf_range(0.92, 1.08), -2.5)
		_:
			_play_stream(_wav_bump_medium, randf_range(0.93, 1.07), -4.5)


## Plays hollow wood/metal cabinet rattle + rapid descending wooden-clatter ticks.
func play_furniture_shake(dropped_count: int = 1) -> void:
	var clip := _wav_furniture_shake_big if dropped_count >= 3 else _wav_furniture_shake
	var pitch := clampf(1.04 - float(clampi(dropped_count, 1, 6)) * 0.025, 0.88, 1.08) * randf_range(0.97, 1.03)
	_play_stream(clip, pitch, -3.5)


## Plays cozy soft whoosh when ducking under or popping out from under big furniture.
func play_under_duck(entering: bool = true) -> void:
	var clip := _wav_under_enter if entering else _wav_under_exit
	_play_stream(clip, randf_range(0.96, 1.04), -6.5)


## Plays joyful twinkling 3-note celesta chord when reaching high landmarks (>= 0.85m).
func play_summit_chime() -> void:
	_play_stream(_wav_summit_chime, 1.0, -3.5)


## Plays sparkling retro secret-stash chime when picking up hidden under-furniture loot.
func play_discovery() -> void:
	_play_stream(_wav_discovery, 1.0, -3.0)


func play_dash() -> void:
	_play_stream(_wav_dash, randf_range(0.97, 1.04), -4.0)


func play_brake_skid() -> void:
	_play_stream(_wav_brake_skid, randf_range(0.92, 1.08), -6.5)


func play_landing(intensity: float = 0.7) -> void:
	var lvl := clampf(intensity, 0.2, 1.0)
	var vol_db := lerpf(-11.0, -3.5, lvl)
	var pitch := lerpf(1.12, 0.86, lvl)
	_play_stream(_wav_landing, pitch, vol_db)


func play_zone_fanfare() -> void:
	_play_stream(_wav_zone_fanfare, 1.0, -3.5)


func play_quota_fanfare() -> void:
	_play_stream(_wav_quota_fanfare, 1.0, -2.5)


## Backwards-compatible alias called by godot/scripts/main.gd when quota is reached.
func play_milestone() -> void:
	play_quota_fanfare()


func play_round_end(won: bool) -> void:
	if won:
		_play_stream(_wav_victory, 1.0, -2.0)
	else:
		_play_stream(_wav_gameover, 1.0, -2.5)


func _play_stream(stream: AudioStreamWAV, pitch: float, vol_db: float) -> void:
	if _sfx_muted or _players.is_empty() or stream == null:
		return
	var p := _players[_next_player]
	_next_player = (_next_player + 1) % _players.size()
	p.stream = stream
	p.pitch_scale = pitch
	p.volume_db = vol_db
	p.play()


func _make_wav(samples: PackedByteArray) -> AudioStreamWAV:
	var wav := AudioStreamWAV.new()
	wav.format = AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate = SAMPLE_RATE
	wav.stereo = false
	wav.data = samples
	return wav


func _synth_chirp(f0: float, f1: float, duration: float, wave: String) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var phase := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var freq := lerpf(f0, f1, t)
		phase += TAU * freq / float(SAMPLE_RATE)
		var env := (1.0 - t) * minf(1.0, t * 24.0)
		var s := 0.0
		if wave == "square":
			s = 0.55 if sin(phase) >= 0.0 else -0.55
		elif wave == "sine":
			s = sin(phase) * 0.9
		else:
			s = (2.0 / PI) * asin(sin(phase)) * 0.85
		var val := int(clampf(s * env * 24000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_bubble_pop(f0: float, f1: float, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var phase := 0.0
	var phase2 := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var freq := lerpf(f0, f1, pow(t, 0.7))
		phase += TAU * freq / float(SAMPLE_RATE)
		phase2 += TAU * (freq * 1.5) / float(SAMPLE_RATE)
		var env := pow(1.0 - t, 1.2) * minf(1.0, t * 32.0)
		var s := sin(phase) * 0.72 + (2.0 / PI) * asin(sin(phase2)) * 0.28
		var val := int(clampf(s * env * 25000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_metal_clink(base_freq: float, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p1 := 0.0
	var p2 := 0.0
	var p3 := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		p1 += TAU * base_freq / float(SAMPLE_RATE)
		p2 += TAU * (base_freq * 2.756) / float(SAMPLE_RATE)
		p3 += TAU * (base_freq * 4.18) / float(SAMPLE_RATE)
		var env1 := pow(1.0 - t, 1.5) * minf(1.0, t * 50.0)
		var env2 := pow(maxf(0.0, 1.0 - t * 1.5), 1.8)
		var s := sin(p1) * 0.55 * env1 + sin(p2) * 0.30 * env2 + sin(p3) * 0.18 * env2
		var val := int(clampf(s * 26000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_glass_clink(base_freq: float, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p1 := 0.0
	var p2 := 0.0
	var p3 := 0.0
	var p4 := 0.0
	var prev_n := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		p1 += TAU * base_freq / float(SAMPLE_RATE)
		p2 += TAU * (base_freq * 2.32) / float(SAMPLE_RATE)
		p3 += TAU * (base_freq * 3.86) / float(SAMPLE_RATE)
		p4 += TAU * (base_freq * 5.42) / float(SAMPLE_RATE)
		var env1 := pow(1.0 - t, 1.6) * minf(1.0, t * 70.0)
		var env2 := pow(maxf(0.0, 1.0 - t * 1.35), 2.0)
		var env3 := pow(maxf(0.0, 1.0 - t * 2.2), 2.2)
		var raw_n := randf_range(-1.0, 1.0)
		var tink_n := (raw_n - prev_n * 0.82) * pow(maxf(0.0, 1.0 - t * 9.0), 2.0)
		prev_n = raw_n
		var s := sin(p1) * 0.48 * env1 + sin(p2) * 0.28 * env2 + sin(p3) * 0.15 * env3 + sin(p4) * 0.09 * env3 + tink_n * 0.22
		var val := int(clampf(s * 26000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_paper_snap(base_freq: float, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var phase := 0.0
	var prev_noise := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		phase += TAU * lerpf(base_freq * 0.9, base_freq * 1.15, t) / float(SAMPLE_RATE)
		var raw_noise := randf_range(-1.0, 1.0)
		var hp_noise := raw_noise - prev_noise * 0.72
		prev_noise = raw_noise
		var crinkle_env := pow(maxf(0.0, 1.0 - t * 2.1), 1.6)
		var body_env := pow(1.0 - t, 1.4) * minf(1.0, t * 35.0)
		var s := hp_noise * 0.42 * crinkle_env + sin(phase) * 0.58 * body_env
		var val := int(clampf(s * 24000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_heavy_pickup(duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p_sub := 0.0
	var p1 := 0.0
	var p2 := 0.0
	var p3 := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var sub_f := lerpf(128.0, 44.0, minf(1.0, t * 1.6))
		p_sub += TAU * sub_f / float(SAMPLE_RATE)
		p1 += TAU * 261.63 / float(SAMPLE_RATE)
		p2 += TAU * 329.63 / float(SAMPLE_RATE)
		p3 += TAU * 392.00 / float(SAMPLE_RATE)
		var sub_env := pow(1.0 - t, 1.8)
		var chord_env := pow(1.0 - t, 1.2) * minf(1.0, t * 25.0)
		var chord := (sin(p1) + sin(p2) * 0.8 + sin(p3) * 0.7) * 0.28
		var s := sin(p_sub) * 0.52 * sub_env + chord * chord_env
		var val := int(clampf(s * 26500.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_boing(f0: float, f_dip: float, f_rebound: float, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var phase := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var freq := lerpf(f0, f_dip, t / 0.4) if t < 0.4 else lerpf(f_dip, f_rebound, (t - 0.4) / 0.6)
		phase += TAU * freq / float(SAMPLE_RATE)
		var env := pow(1.0 - t, 1.25) * minf(1.0, t * 30.0)
		var s := (2.0 / PI) * asin(sin(phase)) * 0.9
		var val := int(clampf(s * env * 25000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_crash_scatter(duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var hold := 0.0
	var p_thud := 0.0
	var p_clatter := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		if i % 6 == 0:
			hold = randf_range(-1.0, 1.0)
		var thud_f := lerpf(185.0, 36.0, minf(1.0, t * 1.4))
		p_thud += TAU * thud_f / float(SAMPLE_RATE)
		var clatter := 0.0
		if t > 0.22:
			var step_t := fmod((t - 0.22) * 14.0, 1.0)
			var cf := 640.0 if int((t - 0.22) * 14.0) % 2 == 0 else 480.0
			p_clatter += TAU * cf / float(SAMPLE_RATE)
			clatter = sin(p_clatter) * (1.0 - step_t) * 0.28 * (1.0 - t)
		var env := pow(1.0 - t, 1.35)
		var s := (hold * 0.48 + sin(p_thud) * 0.52) * env + clatter
		var val := int(clampf(s * 26500.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_furniture_shake(tick_count: int, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p_body1 := 0.0
	var p_body2 := 0.0
	var lp := 0.0
	var prev_lp := 0.0
	var tick_phases := PackedFloat64Array()
	tick_phases.resize(tick_count)
	for i in range(count):
		var sec := float(i) / float(SAMPLE_RATE)
		# Hollow cabinet double-thump
		var b1_env := pow(maxf(0.0, 1.0 - sec / 0.13), 1.6)
		var b1_f := lerpf(142.0, 58.0, minf(1.0, sec / 0.11))
		p_body1 += TAU * b1_f / float(SAMPLE_RATE)
		var body := (2.0 / PI) * asin(sin(p_body1)) * 0.45 * b1_env
		if sec >= 0.052:
			var s2 := sec - 0.052
			var b2_env := pow(maxf(0.0, 1.0 - s2 / 0.12), 1.6)
			var b2_f := lerpf(178.0, 62.0, minf(1.0, s2 / 0.10))
			p_body2 += TAU * b2_f / float(SAMPLE_RATE)
			body += (2.0 / PI) * asin(sin(p_body2)) * 0.30 * b2_env
		# Cabinet rattle filtered noise
		var n := randf_range(-1.0, 1.0)
		lp = lp + 0.24 * (n - lp)
		var bp := lp - prev_lp * 0.65
		prev_lp = lp
		var rattle_env := pow(maxf(0.0, 1.0 - sec / 0.18), 1.5)
		# Rapid descending wooden-clatter ticks
		var ticks := 0.0
		for k in range(tick_count):
			var start_k := 0.065 + float(k) * 0.044
			if sec >= start_k and sec < start_k + 0.046:
				var lt := (sec - start_k) / 0.046
				var f0 := maxf(260.0, 920.0 - float(k) * 82.0)
				var fk := lerpf(f0, f0 * 0.58, lt)
				tick_phases[k] += TAU * fk / float(SAMPLE_RATE)
				var t_env := pow(1.0 - lt, 1.4) * minf(1.0, lt * 30.0)
				ticks += (2.0 / PI) * asin(sin(tick_phases[k])) * t_env * (0.28 - float(k) * 0.025)
		var s := body + bp * 0.34 * rattle_env + ticks
		var val := int(clampf(s * 26000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_under_duck(entering: bool, duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var lp := 0.0
	var prev_lp := 0.0
	var p := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var n := randf_range(-1.0, 1.0)
		var alpha := lerpf(0.24, 0.07, t) if entering else lerpf(0.09, 0.32, t)
		lp = lp + alpha * (n - lp)
		var bp := lp - prev_lp * 0.58
		prev_lp = lp
		var f := lerpf(340.0, 190.0, t) if entering else lerpf(280.0, 520.0, t)
		p += TAU * f / float(SAMPLE_RATE)
		var env := pow(1.0 - t, 1.25) * minf(1.0, t * 18.0)
		var s := (bp * 0.65 + sin(p) * 0.28) * env
		var val := int(clampf(s * 23000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_summit_chime(duration: float) -> AudioStreamWAV:
	# Joyful twinkling 3-note celesta chord (F5 -> A5 -> C6)
	var notes := [698.46, 880.00, 1046.50]
	var offsets := [0.0, 0.068, 0.136]
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p1 := [0.0, 0.0, 0.0]
	var p2 := [0.0, 0.0, 0.0]
	for i in range(count):
		var sec := float(i) / float(SAMPLE_RATE)
		var s := 0.0
		for n_idx in range(notes.size()):
			if sec >= float(offsets[n_idx]):
				var lt := sec - float(offsets[n_idx])
				var dur_n := 0.32 if n_idx == 2 else 0.24
				if lt < dur_n:
					var u := lt / dur_n
					var f := float(notes[n_idx])
					p1[n_idx] += TAU * f / float(SAMPLE_RATE)
					p2[n_idx] += TAU * (f * 2.0) / float(SAMPLE_RATE)
					var env := pow(1.0 - u, 1.55) * minf(1.0, u * 45.0)
					var over_env := pow(maxf(0.0, 1.0 - u * 2.4), 1.8)
					s += (sin(p1[n_idx]) * 0.42 * env + (2.0 / PI) * asin(sin(p2[n_idx])) * 0.18 * over_env)
		var val := int(clampf(s * 25000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_discovery(duration: float) -> AudioStreamWAV:
	# Sparkling retro secret-stash chime (C5 -> E5 -> G5 -> C6 with 3x sparkle shimmer)
	var notes := [523.25, 659.25, 783.99, 1046.50]
	var offsets := [0.0, 0.052, 0.104, 0.156]
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p1 := [0.0, 0.0, 0.0, 0.0]
	var p3 := [0.0, 0.0, 0.0, 0.0]
	for i in range(count):
		var sec := float(i) / float(SAMPLE_RATE)
		var s := 0.0
		for n_idx in range(notes.size()):
			if sec >= float(offsets[n_idx]):
				var lt := sec - float(offsets[n_idx])
				var dur_n := 0.26 if n_idx == 3 else 0.14
				if lt < dur_n:
					var u := lt / dur_n
					var f := float(notes[n_idx])
					p1[n_idx] += TAU * f / float(SAMPLE_RATE)
					p3[n_idx] += TAU * (f * 3.0) / float(SAMPLE_RATE)
					var env := pow(1.0 - u, 1.45) * minf(1.0, u * 50.0)
					var sp_env := pow(maxf(0.0, 1.0 - u * 2.2), 1.9)
					s += ((2.0 / PI) * asin(sin(p1[n_idx])) * 0.36 * env + sin(p3[n_idx]) * 0.16 * sp_env)
		var val := int(clampf(s * 25000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_dash_whoosh(duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var p1 := 0.0
	var p2 := 0.0
	var lp := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var f := lerpf(175.0, 580.0, pow(t, 0.85))
		p1 += TAU * f / float(SAMPLE_RATE)
		p2 += TAU * (f * 1.5) / float(SAMPLE_RATE)
		var n := randf_range(-1.0, 1.0)
		var alpha := lerpf(0.08, 0.42, t)
		lp = lp + alpha * (n - lp)
		var env := pow(1.0 - t, 1.1) * minf(1.0, t * 18.0)
		var tone := ((2.0 / PI) * asin(sin(p1)) * 0.45 + sin(p2) * 0.22)
		var s := (tone + lp * 0.55) * env
		var val := int(clampf(s * 25000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_skid_puff(duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var lp := 0.0
	var prev_lp := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		var n := randf_range(-1.0, 1.0)
		var alpha := lerpf(0.35, 0.10, t)
		lp = lp + alpha * (n - lp)
		var bp := lp - prev_lp * 0.55
		prev_lp = lp
		var env := pow(1.0 - t, 1.3) * minf(1.0, t * 22.0)
		var val := int(clampf(bp * env * 24000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_arpeggio(notes: Array, step_sec: float, wave: String) -> AudioStreamWAV:
	var per_note := int(SAMPLE_RATE * step_sec)
	var total := per_note * notes.size()
	var data := PackedByteArray()
	data.resize(total * 2)
	var phase := 0.0
	var over_phase := 0.0
	for n_idx in range(notes.size()):
		var freq := float(notes[n_idx])
		for i in range(per_note):
			var t := float(i) / float(per_note)
			phase += TAU * freq / float(SAMPLE_RATE)
			over_phase += TAU * (freq * 2.0) / float(SAMPLE_RATE)
			var env := (1.0 - t * 0.65) * minf(1.0, t * 28.0)
			var s := 0.0
			if wave == "square":
				s = (0.45 if sin(phase) >= 0.0 else -0.45) + sin(over_phase) * 0.16
			else:
				s = (2.0 / PI) * asin(sin(phase)) * 0.72 + sin(over_phase) * 0.22
			var val := int(clampf(s * env * 23500.0, -32767.0, 32767.0))
			data.encode_s16((n_idx * per_note + i) * 2, val)
	return _make_wav(data)


func _synth_wah_gameover(duration: float) -> AudioStreamWAV:
	# Comical descending corporate wah-wah: G4 -> Gb4 -> F4 -> E4 with sad vibrato
	var notes := [392.00, 369.99, 349.23, 329.63]
	var weights := [0.22, 0.22, 0.22, 0.34]
	var total := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(total * 2)
	var phase := 0.0
	var write_idx := 0
	for n_idx in range(notes.size()):
		var note_len := int(float(total) * float(weights[n_idx]))
		if n_idx == notes.size() - 1:
			note_len = total - write_idx
		var base_f := float(notes[n_idx])
		for i in range(note_len):
			var t := float(i) / float(maxi(1, note_len))
			var freq := base_f
			if n_idx == notes.size() - 1:
				freq = base_f * lerpf(1.0, 0.94, t) + sin(TAU * 6.2 * (float(i) / float(SAMPLE_RATE))) * 7.5
			phase += TAU * freq / float(SAMPLE_RATE)
			var env := pow(1.0 - t * 0.82, 1.1) * minf(1.0, t * 22.0)
			var brass := sin(phase) * 0.60 + sin(phase * 2.0) * 0.26 * (1.0 - t * 0.5) + sin(phase * 3.0) * 0.12 * (1.0 - t * 0.7)
			var val := int(clampf(brass * env * 24000.0, -32767.0, 32767.0))
			data.encode_s16(write_idx * 2, val)
			write_idx += 1
	return _make_wav(data)
