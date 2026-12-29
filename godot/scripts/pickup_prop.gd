class_name PickupProp
extends Node3D
## A rollable Neo-PS1 bedroom prop.
## - When small enough: sticks cleanly to the Katamari visual sphere & disables
##   its physics collider so 100+ stuck items keep 60 FPS on Android.
## - When too big: acts as a solid obstacle that bounces the Katamari back and
##   can knock loose previously stuck items.

const PICKUP_RATIO := 1.02

var prop_id: String = ""
var display_name: String = ""
var tier: int = 1
var item_size: float = 0.25
var collider_radius: float = 0.15
var y_offset: float = 0.1
var growth_volume: float = 0.002
var quips: Array = []

var surface_y: float = 0.0
var shelf_host: bool = false
var under_host: bool = false
var wall_limit: float = 13.35

var is_attached: bool = false
var pop_cooldown: float = 0.0

var _mesh_root: Node3D = null
var _blocker_body: StaticBody3D = null
var _blocker_shape: CollisionShape3D = null

# Lightweight ballistic arc when knocked off the Katamari
var _is_flying: bool = false
var _fly_velocity: Vector3 = Vector3.ZERO
var _fly_spin: Vector3 = Vector3.ZERO


func setup(id: String) -> void:
	prop_id = id
	var info: Dictionary = PropCatalog.PROPS[id]
	display_name = info["name"]
	tier = int(info["tier"])
	item_size = float(info["item_size"])
	collider_radius = float(info["collider_radius"])
	y_offset = float(info["y_offset"])
	growth_volume = float(info["growth_volume"])
	quips = info["quips"]

	# Instantiate UV-mapped low-poly GLB mesh and apply shared Neo-PS1 shader
	var scene := PropCatalog.get_prop_scene(id)
	if scene != null:
		_mesh_root = scene.instantiate() as Node3D
		add_child(_mesh_root)
		var mat := PropCatalog.get_prop_material(id)
		_apply_material_recursive(_mesh_root, mat)

	# Lightweight blocker collider (active while uncollected & too large)
	_blocker_body = StaticBody3D.new()
	_blocker_body.collision_layer = 2
	_blocker_body.collision_mask = 0
	_blocker_shape = CollisionShape3D.new()
	var sphere := SphereShape3D.new()
	sphere.radius = collider_radius * 0.85
	_blocker_shape.shape = sphere
	_blocker_body.add_child(_blocker_shape)
	add_child(_blocker_body)


func _apply_material_recursive(node: Node, mat: Material) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		mi.material_override = mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	for child in node.get_children():
		_apply_material_recursive(child, mat)


func _process(delta: float) -> void:
	if pop_cooldown > 0.0:
		pop_cooldown = maxf(0.0, pop_cooldown - delta)

	if _is_flying:
		_fly_velocity.y -= 16.5 * delta
		global_position += _fly_velocity * delta
		rotation += _fly_spin * delta

		# Keep inside Studio '95 loft perimeter walls (-13.35 .. 13.35)
		global_position.x = clampf(global_position.x, -wall_limit, wall_limit)
		global_position.z = clampf(global_position.z, -wall_limit, wall_limit)

		if global_position.y <= y_offset:
			global_position.y = y_offset
			surface_y = 0.0
			if absf(_fly_velocity.y) > 1.8:
				_fly_velocity.y = -_fly_velocity.y * 0.35
				_fly_velocity.x *= 0.65
				_fly_velocity.z *= 0.65
			else:
				_is_flying = false
				_fly_velocity = Vector3.ZERO
				shelf_host = false
				under_host = false
				set_meta("shelf_host", false)
				set_meta("under_host", false)
				set_blocker_enabled(true)


func can_be_picked_up(katamari_diameter: float) -> bool:
	if is_attached or _is_flying or pop_cooldown > 0.0:
		return false
	return item_size <= katamari_diameter * PICKUP_RATIO


func set_blocker_enabled(enabled: bool) -> void:
	if _blocker_shape != null:
		_blocker_shape.disabled = not enabled


func pick_random_quip() -> String:
	if quips.is_empty():
		return display_name
	return str(quips[randi() % quips.size()])


func stick_to_katamari(ball_visual: Node3D, ball_radius: float) -> void:
	is_attached = true
	_is_flying = false
	shelf_host = false
	under_host = false
	set_meta("shelf_host", false)
	set_meta("under_host", false)
	set_blocker_enabled(false)

	var saved_xform := global_transform
	if get_parent() != null:
		get_parent().remove_child(self)
	ball_visual.add_child(self)
	global_transform = saved_xform

	# Pull slightly onto the Katamari shell so stuck items nestle into the ball
	var local_dir := position.normalized()
	if local_dir.length_squared() < 0.001:
		local_dir = Vector3(randf_range(-1.0, 1.0), randf_range(0.1, 1.0), randf_range(-1.0, 1.0)).normalized()
	var embed_dist := maxf(ball_radius * 0.86, ball_radius - collider_radius * 0.25)
	position = local_dir * embed_dist

	# Tactile Neo-PS1 squash-and-pop tween
	if _mesh_root != null:
		_mesh_root.scale = Vector3.ONE * 1.28
		var tw := create_tween()
		tw.tween_property(_mesh_root, "scale", Vector3.ONE, 0.16).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func pop_off_katamari(world_parent: Node3D, eject_origin: Vector3, eject_dir: Vector3) -> void:
	is_attached = false
	pop_cooldown = 1.45
	surface_y = 0.0
	shelf_host = false
	under_host = false
	set_meta("shelf_host", false)
	set_meta("under_host", false)
	set_blocker_enabled(false)

	var saved_rot := global_rotation
	if get_parent() != null:
		get_parent().remove_child(self)
	world_parent.add_child(self)

	global_position = eject_origin
	global_rotation = saved_rot
	_is_flying = true
	var horiz := Vector3(eject_dir.x, 0.0, eject_dir.z).normalized()
	if horiz.length_squared() < 0.01:
		horiz = Vector3(randf_range(-1.0, 1.0), 0.0, randf_range(-1.0, 1.0)).normalized()
	_fly_velocity = horiz * randf_range(2.8, 4.6) + Vector3.UP * randf_range(3.4, 5.0)
	_fly_spin = Vector3(randf_range(-5.0, 5.0), randf_range(-5.0, 5.0), randf_range(-5.0, 5.0))
