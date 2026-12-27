class_name PropCatalog
extends RefCounted
## Central catalog of all 90s late-stage-capitalism bedroom props, their GLB
## meshes, Neo-PS1 textures, cubic growth volumes, and satirical pickup quips.

const NEO_PS1_SHADER_PATH := "res://assets/shaders/neo_ps1_prop.gdshader"

const PROPS: Dictionary = {
	# --- TIER 1: Tiny junk (pickable immediately at 48 cm start) ---
	"exposure_buck": {
		"name": "$0 Exposure Buck",
		"tier": 1,
		"model": "res://assets/models/exposure_buck.glb",
		"texture": "res://assets/textures/prop_exposure_buck.png",
		"item_size": 0.24,
		"collider_radius": 0.13,
		"y_offset": 0.025,
		"growth_volume": 0.0011,
		"emission": 0.0,
		"quips": [
			"Great for your portfolio!",
			"Landlord refused to accept exposure.",
			"Paid in 'valuable experience'!"
		],
	},
	"trial_cd": {
		"name": "1000-Hr Free Trial CD",
		"tier": 1,
		"model": "res://assets/models/trial_cd.glb",
		"texture": "res://assets/textures/prop_trial_cd.png",
		"item_size": 0.26,
		"collider_radius": 0.13,
		"y_offset": 0.02,
		"growth_volume": 0.0013,
		"emission": 0.08,
		"quips": [
			"Auto-renews at $49.99/mo!",
			"Cancel by faxing a notarized blood oath.",
			"Free coaster from 1996!"
		],
	},
	"rent_bill": {
		"name": "FINAL NOTICE Bill",
		"tier": 1,
		"model": "res://assets/models/rent_bill.glb",
		"texture": "res://assets/textures/prop_final_notice_90s.png",
		"item_size": 0.34,
		"collider_radius": 0.17,
		"y_offset": 0.03,
		"growth_volume": 0.0018,
		"emission": 0.0,
		"quips": [
			"$50 convenience fee for paying online!",
			"Added a mandatory 'sunlight surcharge'.",
			"If you roll it up, you don't owe it!"
		],
	},

	# --- TIER 2: Small 90s clutter (unlocks around 55-68 cm) ---
	"soda_can": {
		"name": "Hustle Fizz Can",
		"tier": 2,
		"model": "res://assets/models/soda_can.glb",
		"texture": "res://assets/textures/prop_soda_can_90s.png",
		"item_size": 0.46,
		"collider_radius": 0.16,
		"y_offset": 0.13,
		"growth_volume": 0.0042,
		"emission": 0.05,
		"quips": [
			"400% daily recommended cortisol!",
			"Sleep is for people with pensions.",
			"Now with 20% less can, same price!"
		],
	},
	"ramen_cup": {
		"name": "3AM Instant Ramen",
		"tier": 2,
		"model": "res://assets/models/ramen_cup.glb",
		"texture": "res://assets/textures/prop_ramen_cup.png",
		"item_size": 0.49,
		"collider_radius": 0.17,
		"y_offset": 0.12,
		"growth_volume": 0.0048,
		"emission": 0.0,
		"quips": [
			"CEO calls this 'lean living'.",
			"Sodium level: Quarterly Earnings.",
			"Luxury millennial cuisine!"
		],
	},
	"vhs_tape": {
		"name": "Hustle Seminar VHS",
		"tier": 2,
		"model": "res://assets/models/vhs_tape.glb",
		"texture": "res://assets/textures/prop_vhs_sleeve_90s.png",
		"item_size": 0.54,
		"collider_radius": 0.21,
		"y_offset": 0.04,
		"growth_volume": 0.0056,
		"emission": 0.0,
		"quips": [
			"Step 1: Skip coffee. Step 2: Inherit mall.",
			"Be Kind, Subscribe!",
			"$19.99 late fee from Blockbuster."
		],
	},
	"sneaker": {
		"name": "Limited-Drop Sneaker",
		"tier": 2,
		"model": "res://assets/models/sneaker.glb",
		"texture": "res://assets/textures/prop_sneaker_90s.png",
		"item_size": 0.58,
		"collider_radius": 0.22,
		"y_offset": 0.12,
		"growth_volume": 0.0068,
		"emission": 0.0,
		"quips": [
			"Resale value: 3 months of rent.",
			"Left shoe sold via separate raffle.",
			"Made for $2, sold for $420!"
		],
	},

	# --- TIER 3: Medium 90s gear (unlocks around 92-116 cm) ---
	"textbook": {
		"name": "$399 Textbook Ed.14",
		"tier": 3,
		"model": "res://assets/models/textbook.glb",
		"texture": "res://assets/textures/prop_textbook_cover.png",
		"item_size": 0.80,
		"collider_radius": 0.28,
		"y_offset": 0.09,
		"growth_volume": 0.017,
		"emission": 0.0,
		"quips": [
			"Buyback value: $3.50 in store credit.",
			"New edition swapped Chapters 2 & 3!",
			"Required one-time homework code expired."
		],
	},
	"playdebt_console": {
		"name": "PlayDebt 1 Console",
		"tier": 3,
		"model": "res://assets/models/playdebt_console.glb",
		"texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 0.86,
		"collider_radius": 0.30,
		"y_offset": 0.08,
		"growth_volume": 0.022,
		"emission": 0.0,
		"quips": [
			"Save-game memory card sold separately!",
			"Please insert Disc 2 of your mortgage.",
			"32-bit escapism at 60 FPS!"
		],
	},
	"pizza_box": {
		"name": "Corporate Pizza Box",
		"tier": 3,
		"model": "res://assets/models/pizza_box.glb",
		"texture": "res://assets/textures/prop_pizza_box_90s.png",
		"item_size": 0.94,
		"collider_radius": 0.34,
		"y_offset": 0.06,
		"growth_volume": 0.026,
		"emission": 0.0,
		"quips": [
			"Congrats on record profits! Here's 1 slice.",
			"Cost-of-living raise replaced with cheese.",
			"We're a family here (unpaid overtime)."
		],
	},
	"boombox": {
		"name": "90s Ghettoblaster",
		"tier": 3,
		"model": "res://assets/models/boombox.glb",
		"texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 1.00,
		"collider_radius": 0.36,
		"y_offset": 0.21,
		"growth_volume": 0.032,
		"emission": 0.0,
		"quips": [
			"Takes 8 D-cell batteries ($64).",
			"Blasting royalty-free hold music!",
			"Skip ad to hear Track 2."
		],
	},

	# --- TIER 4: Big bedroom furniture (unlocks around 142-182 cm) ---
	"crt_tv": {
		"name": "Infomercial CRT TV",
		"tier": 4,
		"model": "res://assets/models/crt_tv.glb",
		"texture": "res://assets/textures/prop_crt_screen_90s.png",
		"item_size": 1.26,
		"collider_radius": 0.48,
		"y_offset": 0.41,
		"growth_volume": 0.075,
		"emission": 0.22,
		"quips": [
			"19 easy payments of your dignity!",
			"Weighs 95 lbs, radiates pure 1995.",
			"Wait—order now for TWO existential crises!"
		],
	},
	"nightstand": {
		"name": "Particleboard Stand",
		"tier": 4,
		"model": "res://assets/models/nightstand.glb",
		"texture": "res://assets/textures/prop_wood_veneer.png",
		"item_size": 1.36,
		"collider_radius": 0.52,
		"y_offset": 0.46,
		"growth_volume": 0.095,
		"emission": 0.0,
		"quips": [
			"100% authentic compressed sawdust!",
			"Wobbles if you even look at it.",
			"Leftover mystery Allen wrench included."
		],
	},
	"futon_bed": {
		"name": "$2,400/mo Futon",
		"tier": 4,
		"model": "res://assets/models/futon_bed.glb",
		"texture": "res://assets/textures/prop_futon_plaid_90s.png",
		"item_size": 1.62,
		"collider_radius": 0.72,
		"y_offset": 0.40,
		"growth_volume": 0.165,
		"emission": 0.0,
		"quips": [
			"Listed as 'sun-drenched luxury studio'!",
			"Security deposit forfeited for existing.",
			"Peak real estate acquired!"
		],
	},
}

static var _material_cache: Dictionary = {}
static var _scene_cache: Dictionary = {}
static var _shader: Shader = null


static func get_ps1_shader() -> Shader:
	if _shader == null:
		_shader = load(NEO_PS1_SHADER_PATH) as Shader
	return _shader


static func get_prop_material(prop_id: String) -> ShaderMaterial:
	if _material_cache.has(prop_id):
		return _material_cache[prop_id]
	var info: Dictionary = PROPS[prop_id]
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	var tex := load(info["texture"]) as Texture2D
	mat.set_shader_parameter("albedo_tex", tex)
	mat.set_shader_parameter("uv_scale", Vector2.ONE)
	mat.set_shader_parameter("emission_boost", float(info.get("emission", 0.0)))
	_material_cache[prop_id] = mat
	return mat


static func get_prop_scene(prop_id: String) -> PackedScene:
	if _scene_cache.has(prop_id):
		return _scene_cache[prop_id]
	var scene := load(PROPS[prop_id]["model"]) as PackedScene
	_scene_cache[prop_id] = scene
	return scene


static func make_env_material(tex_path: String, uv_scale: Vector2, tint: Color = Color.WHITE) -> ShaderMaterial:
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	mat.set_shader_parameter("albedo_tex", load(tex_path) as Texture2D)
	mat.set_shader_parameter("uv_scale", uv_scale)
	mat.set_shader_parameter("tint_color", tint)
	return mat
