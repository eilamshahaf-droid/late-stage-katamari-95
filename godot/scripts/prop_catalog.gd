class_name PropCatalog
extends RefCounted
## Central catalog of all 32 Neo-PS1 late-stage-capitalism props across 5 tiers
## (from 14 cm pennies to 202 cm 1994 sedans), synced with docs/maps.js.

const NEO_PS1_SHADER_PATH := "res://assets/shaders/neo_ps1_prop.gdshader"

const PROPS: Dictionary = {
	# --- TIER 0: Micro starter junk (pickable at 28 cm tiny start!) ---
	"penny_coin": {
		"name": "Min-Wage Penny", "tier": 0, "model": "res://assets/models/penny_coin.glb", "texture": "res://assets/textures/prop_penny.png",
		"item_size": 0.14, "collider_radius": 0.08, "y_offset": 0.015, "growth_volume": 0.00055, "emission": 0.05,
		"quips": ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
	},
	"arcade_token": {
		"name": "Non-Refundable Token", "tier": 0, "model": "res://assets/models/arcade_token.glb", "texture": "res://assets/textures/prop_arcade_token.png",
		"item_size": 0.15, "collider_radius": 0.085, "y_offset": 0.016, "growth_volume": 0.0006, "emission": 0.08,
		"quips": ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
	},
	"sticky_note": {
		"name": "Passive-Aggressive Note", "tier": 0, "model": "res://assets/models/sticky_note.glb", "texture": "res://assets/textures/prop_sticky_note.png",
		"item_size": 0.16, "collider_radius": 0.09, "y_offset": 0.014, "growth_volume": 0.00065, "emission": 0.04,
		"quips": ["'Per my last email...' (1997)", "'Please tidy up!' - Management", "Urgent! (Not actually urgent.)"],
	},
	"battery_pack": {
		"name": "Overpriced AA Battery", "tier": 0, "model": "res://assets/models/battery_pack.glb", "texture": "res://assets/textures/prop_battery.png",
		"item_size": 0.17, "collider_radius": 0.08, "y_offset": 0.075, "growth_volume": 0.00072, "emission": 0.0,
		"quips": ["Batteries NOT included ($14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
	},
	"floppy_disk": {
		"name": "3.5\" Floppy Disk", "tier": 0, "model": "res://assets/models/floppy_disk.glb", "texture": "res://assets/textures/prop_floppy.png",
		"item_size": 0.21, "collider_radius": 0.11, "y_offset": 0.02, "growth_volume": 0.00095, "emission": 0.0,
		"quips": ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
	},

	# --- TIER 1: Small trinkets ---
	"exposure_buck": {
		"name": "$0 Exposure Buck", "tier": 1, "model": "res://assets/models/exposure_buck.glb", "texture": "res://assets/textures/prop_exposure_buck.png",
		"item_size": 0.23, "collider_radius": 0.12, "y_offset": 0.022, "growth_volume": 0.0012, "emission": 0.0,
		"quips": ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
	},
	"trial_cd": {
		"name": "1000-Hr Free Trial CD", "tier": 1, "model": "res://assets/models/trial_cd.glb", "texture": "res://assets/textures/prop_trial_cd.png",
		"item_size": 0.25, "collider_radius": 0.125, "y_offset": 0.02, "growth_volume": 0.0014, "emission": 0.08,
		"quips": ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
	},
	"mouse_ball": {
		"name": "Crusty Ball Mouse", "tier": 1, "model": "res://assets/models/mouse_ball.glb", "texture": "res://assets/textures/prop_mouse_ball.png",
		"item_size": 0.27, "collider_radius": 0.13, "y_offset": 0.045, "growth_volume": 0.0017, "emission": 0.0,
		"quips": ["Rubber ball full of 90s lint!", "IT ticket #4902: Still pending.", "Two buttons, zero ergonomics."],
	},
	"coffee_mug": {
		"name": "#1 Expendable Mug", "tier": 1, "model": "res://assets/models/coffee_mug.glb", "texture": "res://assets/textures/prop_coffee_mug.png",
		"item_size": 0.29, "collider_radius": 0.13, "y_offset": 0.10, "growth_volume": 0.0020, "emission": 0.0,
		"quips": ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
	},
	"stapler": {
		"name": "Red Office Stapler", "tier": 1, "model": "res://assets/models/stapler.glb", "texture": "res://assets/textures/prop_stapler.png",
		"item_size": 0.31, "collider_radius": 0.14, "y_offset": 0.06, "growth_volume": 0.0023, "emission": 0.04,
		"quips": ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
	},
	"rent_bill": {
		"name": "FINAL NOTICE Bill", "tier": 1, "model": "res://assets/models/rent_bill.glb", "texture": "res://assets/textures/prop_final_notice_90s.png",
		"item_size": 0.34, "collider_radius": 0.17, "y_offset": 0.028, "growth_volume": 0.0028, "emission": 0.0,
		"quips": ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
	},

	# --- TIER 2: Mid-small clutter & Gate 1 boxes ---
	"soda_can": {
		"name": "Hustle Fizz Can", "tier": 2, "model": "res://assets/models/soda_can.glb", "texture": "res://assets/textures/prop_soda_can_90s.png",
		"item_size": 0.42, "collider_radius": 0.15, "y_offset": 0.125, "growth_volume": 0.0046, "emission": 0.05,
		"quips": ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
	},
	"ramen_cup": {
		"name": "3AM Instant Ramen", "tier": 2, "model": "res://assets/models/ramen_cup.glb", "texture": "res://assets/textures/prop_ramen_cup.png",
		"item_size": 0.45, "collider_radius": 0.16, "y_offset": 0.12, "growth_volume": 0.0052, "emission": 0.0,
		"quips": ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
	},
	"keyboard_90s": {
		"name": "Beige Mech Keyboard", "tier": 2, "model": "res://assets/models/keyboard_90s.glb", "texture": "res://assets/textures/prop_keyboard.png",
		"item_size": 0.48, "collider_radius": 0.20, "y_offset": 0.04, "growth_volume": 0.0062, "emission": 0.0,
		"quips": ["CLACK CLACK CLACK (85 dB).", "Yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
	},
	"vhs_tape": {
		"name": "Hustle Seminar VHS", "tier": 2, "model": "res://assets/models/vhs_tape.glb", "texture": "res://assets/textures/prop_vhs_sleeve_90s.png",
		"item_size": 0.50, "collider_radius": 0.20, "y_offset": 0.04, "growth_volume": 0.0068, "emission": 0.0,
		"quips": ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
	},
	"sneaker": {
		"name": "Limited-Drop Sneaker", "tier": 2, "model": "res://assets/models/sneaker.glb", "texture": "res://assets/textures/prop_sneaker_90s.png",
		"item_size": 0.54, "collider_radius": 0.22, "y_offset": 0.12, "growth_volume": 0.0078, "emission": 0.0,
		"quips": ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
	},
	"cardboard_box": {
		"name": "Eviction Moving Box", "tier": 2, "model": "res://assets/models/cardboard_box.glb", "texture": "res://assets/textures/prop_cardboard_box.png",
		"item_size": 0.62, "collider_radius": 0.30, "y_offset": 0.26, "growth_volume": 0.013, "emission": 0.0,
		"quips": ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
	},

	# --- TIER 3: Medium gear & Gate 2 blockers ---
	"textbook": {
		"name": "$399 Textbook Ed.14", "tier": 3, "model": "res://assets/models/textbook.glb", "texture": "res://assets/textures/prop_textbook_cover.png",
		"item_size": 0.74, "collider_radius": 0.26, "y_offset": 0.09, "growth_volume": 0.018, "emission": 0.0,
		"quips": ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
	},
	"crt_monitor": {
		"name": "Beige Office Monitor", "tier": 3, "model": "res://assets/models/crt_monitor.glb", "texture": "res://assets/textures/prop_crt_monitor.png",
		"item_size": 0.80, "collider_radius": 0.32, "y_offset": 0.30, "growth_volume": 0.025, "emission": 0.12,
		"quips": ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
	},
	"playdebt_console": {
		"name": "PlayDebt 1 Console", "tier": 3, "model": "res://assets/models/playdebt_console.glb", "texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 0.84, "collider_radius": 0.29, "y_offset": 0.08, "growth_volume": 0.026, "emission": 0.0,
		"quips": ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
	},
	"microwave": {
		"name": "Breakroom Microwave", "tier": 3, "model": "res://assets/models/microwave.glb", "texture": "res://assets/textures/prop_microwave.png",
		"item_size": 0.88, "collider_radius": 0.34, "y_offset": 0.22, "growth_volume": 0.032, "emission": 0.05,
		"quips": ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
	},
	"pizza_box": {
		"name": "Corporate Pizza Box", "tier": 3, "model": "res://assets/models/pizza_box.glb", "texture": "res://assets/textures/prop_pizza_box_90s.png",
		"item_size": 0.90, "collider_radius": 0.33, "y_offset": 0.06, "growth_volume": 0.030, "emission": 0.0,
		"quips": ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
	},
	"office_chair": {
		"name": "Squeaky Swivel Chair", "tier": 3, "model": "res://assets/models/office_chair.glb", "texture": "res://assets/textures/prop_office_chair.png",
		"item_size": 0.94, "collider_radius": 0.36, "y_offset": 0.46, "growth_volume": 0.038, "emission": 0.0,
		"quips": ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
	},
	"boombox": {
		"name": "90s Ghettoblaster", "tier": 3, "model": "res://assets/models/boombox.glb", "texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 0.98, "collider_radius": 0.36, "y_offset": 0.21, "growth_volume": 0.040, "emission": 0.0,
		"quips": ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
	},
	"water_cooler": {
		"name": "Gossip Water Cooler", "tier": 3, "model": "res://assets/models/water_cooler.glb", "texture": "res://assets/textures/prop_water_cooler.png",
		"item_size": 1.04, "collider_radius": 0.36, "y_offset": 0.60, "growth_volume": 0.048, "emission": 0.04,
		"quips": ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
	},

	# --- TIER 4: Big furniture & commercial units ---
	"crt_tv": {
		"name": "Infomercial CRT TV", "tier": 4, "model": "res://assets/models/crt_tv.glb", "texture": "res://assets/textures/prop_crt_screen_90s.png",
		"item_size": 1.24, "collider_radius": 0.48, "y_offset": 0.41, "growth_volume": 0.088, "emission": 0.22,
		"quips": ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
	},
	"nightstand": {
		"name": "Particleboard Stand", "tier": 4, "model": "res://assets/models/nightstand.glb", "texture": "res://assets/textures/prop_wood_veneer.png",
		"item_size": 1.32, "collider_radius": 0.50, "y_offset": 0.46, "growth_volume": 0.105, "emission": 0.0,
		"quips": ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
	},
	"arcade_cabinet": {
		"name": "Quarter-Eater Cabinet", "tier": 4, "model": "res://assets/models/arcade_cabinet.glb", "texture": "res://assets/textures/prop_arcade_cabinet.png",
		"item_size": 1.46, "collider_radius": 0.54, "y_offset": 0.84, "growth_volume": 0.145, "emission": 0.18,
		"quips": ["INSERT 4 MORE QUARTERS TO CONTINUE!", "Sticky joystick included free.", "High score owned by 'ASS'."],
	},
	"futon_bed": {
		"name": "$2,400/mo Futon", "tier": 4, "model": "res://assets/models/futon_bed.glb", "texture": "res://assets/textures/prop_futon_plaid_90s.png",
		"item_size": 1.56, "collider_radius": 0.68, "y_offset": 0.40, "growth_volume": 0.19, "emission": 0.0,
		"quips": ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
	},
	"vending_machine": {
		"name": "$4.50 Vending Machine", "tier": 4, "model": "res://assets/models/vending_machine.glb", "texture": "res://assets/textures/prop_vending_machine.png",
		"item_size": 1.62, "collider_radius": 0.60, "y_offset": 0.92, "growth_volume": 0.21, "emission": 0.10,
		"quips": ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
	},

	# --- TIER 5: Macro climax landmarks ---
	"executive_desk": {
		"name": "CEO Mahogany Desk", "tier": 5, "model": "res://assets/models/executive_desk.glb", "texture": "res://assets/textures/prop_executive_desk.png",
		"item_size": 1.76, "collider_radius": 0.78, "y_offset": 0.44, "growth_volume": 0.28, "emission": 0.0,
		"quips": ["Golden parachute sold separately!", "Signed 400 layoffs on this leather.", "YOU ARE THE BOARD NOW!"],
	},
	"retro_sedan": {
		"name": "1994 Lease Sedan", "tier": 5, "model": "res://assets/models/retro_sedan.glb", "texture": "res://assets/textures/prop_retro_sedan.png",
		"item_size": 2.02, "collider_radius": 0.96, "y_offset": 0.54, "growth_volume": 0.42, "emission": 0.05,
		"quips": ["18.9% APR over 84 easy months!", "Check Engine light is a lifestyle.", "YOU JUST ROLLED UP A WHOLE CAR!"],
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
