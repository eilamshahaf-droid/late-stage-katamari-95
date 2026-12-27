class_name RetroSfx
extends Node
## Zero-asset procedural PS1-era / retro arcade sound synthesizer.
## Pre-bakes tiny 16-bit 22050Hz AudioStreamWAV clips in RAM once at _ready()
## so Android audio playback has zero GC spikes and near-zero CPU overhead.

const SAMPLE_RATE := 22050

var _players: Array[AudioStreamPlayer] = []
var _next_player: int = 0
var _wav_pickup_small: AudioStreamWAV
var _wav_pickup_big: AudioStreamWAV
var _wav_bump: AudioStreamWAV
var _wav_scatter: AudioStreamWAV
var _wav_milestone: AudioStreamWAV
var _wav_gameover: AudioStreamWAV


func _ready() -> void:
	for i in range(6):
		var p := AudioStreamPlayer.new()
		p.volume_db = -6.0
		add_child(p)
		_players.append(p)

	_wav_pickup_small = _synth_chirp(440.0, 880.0, 0.11, "square")
	_wav_pickup_big = _synth_arpeggio([330.0, 440.0, 659.25], 0.07, "square")
	_wav_bump = _synth_chirp(170.0, 68.0, 0.14, "tri")
	_wav_scatter = _synth_noise_crunch(0.24)
	_wav_milestone = _synth_arpeggio([523.25, 659.25, 783.99, 1046.5], 0.085, "square")
	_wav_gameover = _synth_arpeggio([392.0, 349.23, 311.13, 261.63], 0.12, "tri")


func play_pickup(tier: int) -> void:
	var pitch := randf_range(0.95, 1.08) + float(tier - 1) * 0.06
	if tier >= 3:
		_play_stream(_wav_pickup_big, pitch, -4.0)
	else:
		_play_stream(_wav_pickup_small, pitch, -7.0)


func play_bump(knocked_loose: bool) -> void:
	if knocked_loose:
		_play_stream(_wav_scatter, randf_range(0.9, 1.1), -3.0)
	else:
		_play_stream(_wav_bump, randf_range(0.92, 1.08), -5.0)


func play_milestone() -> void:
	_play_stream(_wav_milestone, 1.0, -3.0)


func play_round_end(won: bool) -> void:
	if won:
		_play_stream(_wav_milestone, 1.12, -2.0)
	else:
		_play_stream(_wav_gameover, 1.0, -3.0)


func _play_stream(stream: AudioStreamWAV, pitch: float, vol_db: float) -> void:
	if _players.is_empty() or stream == null:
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
		var env := (1.0 - t) * minf(1.0, t * 22.0)
		var s := 0.0
		if wave == "square":
			s = 0.55 if sin(phase) >= 0.0 else -0.55
		else:
			s = (2.0 / PI) * asin(sin(phase)) * 0.85
		var val := int(clampf(s * env * 24000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)


func _synth_arpeggio(notes: Array, step_sec: float, wave: String) -> AudioStreamWAV:
	var per_note := int(SAMPLE_RATE * step_sec)
	var total := per_note * notes.size()
	var data := PackedByteArray()
	data.resize(total * 2)
	var phase := 0.0
	for n_idx in range(notes.size()):
		var freq := float(notes[n_idx])
		for i in range(per_note):
			var t := float(i) / float(per_note)
			phase += TAU * freq / float(SAMPLE_RATE)
			var env := (1.0 - t * 0.7) * minf(1.0, t * 25.0)
			var s := (0.5 if sin(phase) >= 0.0 else -0.5) if wave == "square" else sin(phase) * 0.8
			var val := int(clampf(s * env * 23000.0, -32767.0, 32767.0))
			data.encode_s16((n_idx * per_note + i) * 2, val)
	return _make_wav(data)


func _synth_noise_crunch(duration: float) -> AudioStreamWAV:
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	var hold := 0.0
	for i in range(count):
		var t := float(i) / float(count)
		if i % 6 == 0:
			hold = randf_range(-1.0, 1.0)
		var thud := sin(TAU * lerpf(150.0, 48.0, t) * (float(i) / float(SAMPLE_RATE)))
		var env := pow(1.0 - t, 1.4)
		var s := (hold * 0.55 + thud * 0.45) * env
		var val := int(clampf(s * 26000.0, -32767.0, 32767.0))
		data.encode_s16(i * 2, val)
	return _make_wav(data)
