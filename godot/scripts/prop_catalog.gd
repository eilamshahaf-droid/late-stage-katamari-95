class_name PropCatalog
extends RefCounted
## Central catalog of all 48 Neo-PS1 late-stage-capitalism props across 6 scale tiers
## (unified visually honest `0.72 * geomMean + 0.18 * maxDim` item_size + ~1.28x Tier 0-3
## growth_volume), 23 architectural furniture set-pieces (incl. 2F Mall Mezzanine Balcony,
## 90s Mall Palm Planter, and glowing Neon Storefront Portal with under_clearance = 2.35,
## true over-and-under under_clearance tunnels, shelf_host/shelf_heights, and bump-to-shake
## support), 7 sculpted natural climb & sky-bridge assets (incl. 90s Mall Escalator),
## patrolling hazard assets, and all 12 environment textures (79/79 .glb models, 85/85 .png
## textures), synced verbatim with Sprint 7 (v10: Grand Strategic Worlds) docs/maps.js.

const NEO_PS1_SHADER_PATH := "res://assets/shaders/neo_ps1_prop.gdshader"

const ENV_TEXTURES: Dictionary = {
	"carpet": "res://assets/textures/room_carpet_90s.png",
	"wallpaper": "res://assets/textures/room_wallpaper_90s.png",
	"kitchen_floor": "res://assets/textures/floor_kitchen_90s.png",
	"office_floor": "res://assets/textures/floor_office_90s.png",
	"cubicle_wall": "res://assets/textures/wall_cubicle_90s.png",
	"mall_floor": "res://assets/textures/floor_mall_90s.png",
	"mall_wall": "res://assets/textures/wall_mall_90s.png",
	"asphalt_floor": "res://assets/textures/floor_asphalt_lot.png",
	"arcade_floor": "res://assets/textures/floor_arcade_neon.png",
	"hardwood_floor": "res://assets/textures/floor_hardwood_studio.png",
	"rug_accent": "res://assets/textures/rug_90s_accent.png",
	"core": "res://assets/textures/katamari_core.png",
}

const PROPS: Dictionary = {
	# --- TIER 0: Micro junk (pickable immediately at 12-14 cm start!) ---
	"penny_coin": {
		"name": "Min-Wage Penny", "tier": 0, "model": "res://assets/models/penny_coin.glb", "texture": "res://assets/textures/prop_penny.png",
		"item_size": 0.040, "collider_radius": 0.042, "y_offset": 0.006, "growth_volume": 0.000019, "emission": 0.05,
		"quips": ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
	},
	"paperclip_pile": {
		"name": "Bent Paperclip Pile", "tier": 0, "model": "res://assets/models/paperclip_pile.glb", "texture": "res://assets/textures/prop_paperclip.png",
		"item_size": 0.060, "collider_radius": 0.048, "y_offset": 0.011, "growth_volume": 0.000020, "emission": 0.04,
		"quips": ["'It looks like you're trying to escape rent!'", "Office supply budget: 3 clips/quarter.", "Bent into a tiny corporate shiv!"],
	},
	"arcade_token": {
		"name": "Non-Refundable Token", "tier": 0, "model": "res://assets/models/arcade_token.glb", "texture": "res://assets/textures/prop_arcade_token.png",
		"item_size": 0.045, "collider_radius": 0.045, "y_offset": 0.007, "growth_volume": 0.000023, "emission": 0.08,
		"quips": ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
	},
	"tamagotchi": {
		"name": "Neglected Cyber-Pet", "tier": 0, "model": "res://assets/models/tamagotchi.glb", "texture": "res://assets/textures/prop_tamagotchi.png",
		"item_size": 0.065, "collider_radius": 0.050, "y_offset": 0.016, "growth_volume": 0.000025, "emission": 0.08,
		"quips": ["Beeped nonstop during the Q3 earnings call!", "Forgot to feed it during unpaid overtime.", "Confiscated by management in 1997!"],
	},
	"battery_pack": {
		"name": "Overpriced AA Battery", "tier": 0, "model": "res://assets/models/battery_pack.glb", "texture": "res://assets/textures/prop_battery.png",
		"item_size": 0.060, "collider_radius": 0.036, "y_offset": 0.048, "growth_volume": 0.000027, "emission": 0.0,
		"quips": ["Batteries NOT included (sold for $14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
	},
	"sticky_note": {
		"name": "Passive-Aggressive Note", "tier": 0, "model": "res://assets/models/sticky_note.glb", "texture": "res://assets/textures/prop_sticky_note.png",
		"item_size": 0.055, "collider_radius": 0.056, "y_offset": 0.006, "growth_volume": 0.000033, "emission": 0.04,
		"quips": ["'Per my last email...' (1997)", "'Please tidy up!' — Management", "Urgent! (Not actually urgent.)"],
	},
	"cassette_tape": {
		"name": "Bootleg Mixtape '95", "tier": 0, "model": "res://assets/models/cassette_tape.glb", "texture": "res://assets/textures/prop_cassette.png",
		"item_size": 0.065, "collider_radius": 0.062, "y_offset": 0.011, "growth_volume": 0.000038, "emission": 0.0,
		"quips": ["Side A: 90s Grunge. Side B: Rent Panic.", "Needs a #2 pencil to rewind!", "Taped off FM radio — DJ talked over the intro!"],
	},
	"floppy_disk": {
		"name": "3.5\" Floppy Disk", "tier": 0, "model": "res://assets/models/floppy_disk.glb", "texture": "res://assets/textures/prop_floppy.png",
		"item_size": 0.060, "collider_radius": 0.065, "y_offset": 0.012, "growth_volume": 0.000044, "emission": 0.0,
		"quips": ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
	},

	# --- TIER 1: Small desktop & snack trinkets (visually honest Sprint 6 sizing) ---
	"game_cartridge": {
		"name": "Blow-To-Boot Cart", "tier": 1, "model": "res://assets/models/game_cartridge.glb", "texture": "res://assets/textures/prop_game_cart.png",
		"item_size": 0.085, "collider_radius": 0.072, "y_offset": 0.014, "growth_volume": 0.000037, "emission": 0.04,
		"quips": ["Blow firmly into pins to void warranty!", "$79.99 in 1996 dollars (basically rent)!", "Save battery died right before the final boss!"],
	},
	"exposure_buck": {
		"name": "$0 Exposure Buck", "tier": 1, "model": "res://assets/models/exposure_buck.glb", "texture": "res://assets/textures/prop_exposure_buck.png",
		"item_size": 0.065, "collider_radius": 0.075, "y_offset": 0.008, "growth_volume": 0.000035, "emission": 0.0,
		"quips": ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
	},
	"trial_cd": {
		"name": "1000-Hr Free Trial CD", "tier": 1, "model": "res://assets/models/trial_cd.glb", "texture": "res://assets/textures/prop_trial_cd.png",
		"item_size": 0.065, "collider_radius": 0.072, "y_offset": 0.008, "growth_volume": 0.000041, "emission": 0.1,
		"quips": ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
	},
	"mouse_ball": {
		"name": "Crusty Ball Mouse", "tier": 1, "model": "res://assets/models/mouse_ball.glb", "texture": "res://assets/textures/prop_mouse_ball.png",
		"item_size": 0.085, "collider_radius": 0.075, "y_offset": 0.023, "growth_volume": 0.000047, "emission": 0.0,
		"quips": ["Rubber ball full of 90s lint!", "IT ticket #4902: 'Still pending.'", "Two buttons, zero ergonomics."],
	},
	"coffee_mug": {
		"name": "#1 Expendable Mug", "tier": 1, "model": "res://assets/models/coffee_mug.glb", "texture": "res://assets/textures/prop_coffee_mug.png",
		"item_size": 0.120, "collider_radius": 0.065, "y_offset": 0.063, "growth_volume": 0.000056, "emission": 0.0,
		"quips": ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
	},
	"stapler": {
		"name": "Red Office Stapler", "tier": 1, "model": "res://assets/models/stapler.glb", "texture": "res://assets/textures/prop_stapler.png",
		"item_size": 0.100, "collider_radius": 0.085, "y_offset": 0.035, "growth_volume": 0.000066, "emission": 0.04,
		"quips": ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
	},
	"soda_can": {
		"name": "Hustle Fizz Can", "tier": 1, "model": "res://assets/models/soda_can.glb", "texture": "res://assets/textures/prop_soda_can_90s.png",
		"item_size": 0.120, "collider_radius": 0.060, "y_offset": 0.083, "growth_volume": 0.000079, "emission": 0.06,
		"quips": ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
	},
	"ramen_cup": {
		"name": "3AM Instant Ramen", "tier": 1, "model": "res://assets/models/ramen_cup.glb", "texture": "res://assets/textures/prop_ramen_cup.png",
		"item_size": 0.140, "collider_radius": 0.080, "y_offset": 0.080, "growth_volume": 0.000091, "emission": 0.0,
		"quips": ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
	},
	"magazine_pile": {
		"name": "90s Cheat-Code Zine", "tier": 1, "model": "res://assets/models/magazine_pile.glb", "texture": "res://assets/textures/prop_magazine.png",
		"item_size": 0.195, "collider_radius": 0.140, "y_offset": 0.040, "growth_volume": 0.000106, "emission": 0.0,
		"quips": ["'100 Secret Codes for Debt!'", "Free demo disc already stolen.", "Pages stuck together with Surge."],
	},
	"desk_phone": {
		"name": "1996 Hold-Music Phone", "tier": 1, "model": "res://assets/models/desk_phone.glb", "texture": "res://assets/textures/prop_desk_phone.png",
		"item_size": 0.185, "collider_radius": 0.110, "y_offset": 0.068, "growth_volume": 0.000116, "emission": 0.0,
		"quips": ["Caller #47 in queue (since Tuesday).", "Coiled cord permanently knotted.", "Press 9 to speak to nobody!"],
	},
	"rent_bill": {
		"name": "FINAL NOTICE Bill", "tier": 1, "model": "res://assets/models/rent_bill.glb", "texture": "res://assets/textures/prop_final_notice_90s.png",
		"item_size": 0.115, "collider_radius": 0.130, "y_offset": 0.010, "growth_volume": 0.000124, "emission": 0.0,
		"quips": ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
	},
	"donut_box": {
		"name": "Mandatory Morale Donuts", "tier": 1, "model": "res://assets/models/donut_box.glb", "texture": "res://assets/textures/prop_donut_box.png",
		"item_size": 0.200, "collider_radius": 0.150, "y_offset": 0.048, "growth_volume": 0.000138, "emission": 0.0,
		"quips": ["Instead of a 3% raise, enjoy half a cruller!", "Only the stale coconut one is left.", "HR calls this 'Culture & Wellness'!"],
	},
	"vhs_tape": {
		"name": "Hustle Seminar VHS", "tier": 1, "model": "res://assets/models/vhs_tape.glb", "texture": "res://assets/textures/prop_vhs_sleeve_90s.png",
		"item_size": 0.120, "collider_radius": 0.120, "y_offset": 0.020, "growth_volume": 0.000137, "emission": 0.0,
		"quips": ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
	},
	"desk_lamp": {
		"name": "Overtime Banker's Lamp", "tier": 1, "model": "res://assets/models/desk_lamp.glb", "texture": "res://assets/textures/prop_desk_lamp.png",
		"item_size": 0.250, "collider_radius": 0.120, "y_offset": 0.180, "growth_volume": 0.000192, "emission": 0.18,
		"quips": ["Emerald glow of 2AM spreadsheet dread!", "Pull-chain clicks louder than your boss.", "Illuminates zero career advancement!"],
	},

	# --- TIER 2: Mid-small clutter & Gate 1/2 barricades ---
	"sneaker": {
		"name": "Limited-Drop Sneaker", "tier": 2, "model": "res://assets/models/sneaker.glb", "texture": "res://assets/textures/prop_sneaker_90s.png",
		"item_size": 0.185, "collider_radius": 0.140, "y_offset": 0.075, "growth_volume": 0.000184, "emission": 0.0,
		"quips": ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
	},
	"trash_bin": {
		"name": "Overflowing Trash Bin", "tier": 2, "model": "res://assets/models/trash_bin.glb", "texture": "res://assets/textures/prop_trash_bin.png",
		"item_size": 0.345, "collider_radius": 0.190, "y_offset": 0.220, "growth_volume": 0.000230, "emission": 0.0,
		"quips": ["Full of rejected resumes!", "Shredded compliance memos inside.", "Empty me? Not in my job description."],
	},
	"textbook": {
		"name": "$399 Textbook Ed.14", "tier": 2, "model": "res://assets/models/textbook.glb", "texture": "res://assets/textures/prop_textbook_cover.png",
		"item_size": 0.200, "collider_radius": 0.170, "y_offset": 0.043, "growth_volume": 0.000277, "emission": 0.0,
		"quips": ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
	},
	"lava_lamp": {
		"name": "1996 Groovy Lava Lamp", "tier": 2, "model": "res://assets/models/lava_lamp.glb", "texture": "res://assets/textures/prop_lava_lamp.png",
		"item_size": 0.240, "collider_radius": 0.100, "y_offset": 0.220, "growth_volume": 0.000353, "emission": 0.35,
		"quips": ["Takes 4 hours to melt, scorches desk in 5.", "Spencer's Gifts luxury interior design!", "Do NOT drink the forbidden neon wax!"],
	},
	"keyboard_90s": {
		"name": "Beige Mech Keyboard", "tier": 2, "model": "res://assets/models/keyboard_90s.glb", "texture": "res://assets/textures/prop_keyboard.png",
		"item_size": 0.190, "collider_radius": 0.180, "y_offset": 0.023, "growth_volume": 0.000392, "emission": 0.0,
		"quips": ["CLACK CLACK CLACK (85 decibels).", "Slightly yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
	},
	"shopping_basket": {
		"name": "Impulse-Buy Basket", "tier": 2, "model": "res://assets/models/shopping_basket.glb", "texture": "res://assets/textures/prop_shopping_basket.png",
		"item_size": 0.315, "collider_radius": 0.200, "y_offset": 0.125, "growth_volume": 0.000476, "emission": 0.0,
		"quips": ["Came in for milk, left with $94 of junk!", "Chrome handle pinched every finger.", "Clearance bin scavenging vessel!"],
	},
	"playdebt_console": {
		"name": "PlayDebt 1 Console", "tier": 2, "model": "res://assets/models/playdebt_console.glb", "texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 0.210, "collider_radius": 0.180, "y_offset": 0.043, "growth_volume": 0.000522, "emission": 0.0,
		"quips": ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
	},
	"printer_inkjet": {
		"name": "Cyan-Low Inkjet '98", "tier": 2, "model": "res://assets/models/printer_inkjet.glb", "texture": "res://assets/textures/prop_printer.png",
		"item_size": 0.330, "collider_radius": 0.210, "y_offset": 0.120, "growth_volume": 0.000730, "emission": 0.04,
		"quips": ["Cannot print black text: OUT OF MAGENTA!", "Ink costs more per ounce than liquid gold.", "Screeches like dial-up for 1 page!"],
	},
	"pizza_box": {
		"name": "Corporate Pizza Box", "tier": 2, "model": "res://assets/models/pizza_box.glb", "texture": "res://assets/textures/prop_pizza_box_90s.png",
		"item_size": 0.265, "collider_radius": 0.240, "y_offset": 0.038, "growth_volume": 0.000745, "emission": 0.0,
		"quips": ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
	},
	"pc_tower": {
		"name": "Pentium 90 Beige Tower", "tier": 2, "model": "res://assets/models/pc_tower.glb", "texture": "res://assets/textures/prop_pc_tower.png",
		"item_size": 0.355, "collider_radius": 0.200, "y_offset": 0.230, "growth_volume": 0.000860, "emission": 0.06,
		"quips": ["TURBO button locked at 90 MHz forever!", "38 lbs of pure 1995 beige steel!", "Whirs like a jet engine running Minesweeper!"],
	},
	"cardboard_box": {
		"name": "Eviction Moving Box", "tier": 2, "model": "res://assets/models/cardboard_box.glb", "texture": "res://assets/textures/prop_cardboard_box.png",
		"item_size": 0.435, "collider_radius": 0.260, "y_offset": 0.220, "growth_volume": 0.000983, "emission": 0.0,
		"quips": ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
	},
	"cash_register": {
		"name": "Beige Retail POS '98", "tier": 2, "model": "res://assets/models/cash_register.glb", "texture": "res://assets/textures/prop_cash_register.png",
		"item_size": 0.375, "collider_radius": 0.210, "y_offset": 0.170, "growth_volume": 0.001136, "emission": 0.04,
		"quips": ["PRICE CHECK ON AISLE 4!", "No cash refunds, store credit only.", "Drawer jammed on $14.37 in dimes!"],
	},

	# --- TIER 3: Appliances, chairs & shopping carts ---
	"crt_monitor": {
		"name": "Beige Office Monitor", "tier": 3, "model": "res://assets/models/crt_monitor.glb", "texture": "res://assets/textures/prop_crt_monitor.png",
		"item_size": 0.420, "collider_radius": 0.250, "y_offset": 0.230, "growth_volume": 0.001913, "emission": 0.12,
		"quips": ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
	},
	"microwave": {
		"name": "Breakroom Microwave", "tier": 3, "model": "res://assets/models/microwave.glb", "texture": "res://assets/textures/prop_microwave.png",
		"item_size": 0.425, "collider_radius": 0.280, "y_offset": 0.180, "growth_volume": 0.002624, "emission": 0.05,
		"quips": ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
	},
	"boombox": {
		"name": "90s Ghettoblaster", "tier": 3, "model": "res://assets/models/boombox.glb", "texture": "res://assets/textures/prop_console_plastic.png",
		"item_size": 0.360, "collider_radius": 0.260, "y_offset": 0.150, "growth_volume": 0.003581, "emission": 0.0,
		"quips": ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
	},
	"office_chair": {
		"name": "Squeaky Swivel Chair", "tier": 3, "model": "res://assets/models/office_chair.glb", "texture": "res://assets/textures/prop_office_chair.png",
		"item_size": 0.695, "collider_radius": 0.320, "y_offset": 0.470, "growth_volume": 0.005114, "emission": 0.0,
		"quips": ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
	},
	"water_cooler": {
		"name": "Gossip Water Cooler", "tier": 3, "model": "res://assets/models/water_cooler.glb", "texture": "res://assets/textures/prop_water_cooler.png",
		"item_size": 0.665, "collider_radius": 0.250, "y_offset": 0.590, "growth_volume": 0.006915, "emission": 0.04,
		"quips": ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
	},
	"shopping_cart": {
		"name": "Squeaky Strip-Mall Cart", "tier": 3, "model": "res://assets/models/shopping_cart.glb", "texture": "res://assets/textures/prop_shopping_cart.png",
		"item_size": 0.780, "collider_radius": 0.420, "y_offset": 0.480, "growth_volume": 0.010893, "emission": 0.0,
		"quips": ["One front wheel aggressively pulls left.", "Quarter deposit confiscated!", "Abandoned diagonally across two stalls."],
	},
	"crt_tv": {
		"name": "Infomercial CRT TV", "tier": 3, "model": "res://assets/models/crt_tv.glb", "texture": "res://assets/textures/prop_crt_screen_90s.png",
		"item_size": 0.705, "collider_radius": 0.420, "y_offset": 0.360, "growth_volume": 0.010893, "emission": 0.28,
		"quips": ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
	},
	"nightstand": {
		"name": "Particleboard Stand", "tier": 3, "model": "res://assets/models/nightstand.glb", "texture": "res://assets/textures/prop_wood_veneer.png",
		"item_size": 0.695, "collider_radius": 0.400, "y_offset": 0.390, "growth_volume": 0.013072, "emission": 0.0,
		"quips": ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
	},

	# --- TIER 4: Big furniture, copiers & commercial units ---
	"copy_machine": {
		"name": "PC LOAD LETTER Copier", "tier": 4, "model": "res://assets/models/copy_machine.glb", "texture": "res://assets/textures/prop_copy_machine.png",
		"item_size": 0.930, "collider_radius": 0.500, "y_offset": 0.590, "growth_volume": 0.015470, "emission": 0.06,
		"quips": ["Toner low (still prints 400 memos).", "Jam in Tray 3 — please call IT.", "Warm photocopy of someone's hand!"],
	},
	"futon_bed": {
		"name": "$2,400/mo Futon", "tier": 4, "model": "res://assets/models/futon_bed.glb", "texture": "res://assets/textures/prop_futon_plaid_90s.png",
		"item_size": 1.340, "collider_radius": 0.720, "y_offset": 0.480, "growth_volume": 0.022355, "emission": 0.0,
		"quips": ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
	},
	"vending_machine": {
		"name": "$4.50 Vending Machine", "tier": 4, "model": "res://assets/models/vending_machine.glb", "texture": "res://assets/textures/prop_vending_machine.png",
		"item_size": 1.270, "collider_radius": 0.540, "y_offset": 1.010, "growth_volume": 0.028730, "emission": 0.12,
		"quips": ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
	},
	"arcade_cabinet": {
		"name": "Quarter-Eater Cabinet", "tier": 4, "model": "res://assets/models/arcade_cabinet.glb", "texture": "res://assets/textures/prop_arcade_cabinet.png",
		"item_size": 1.120, "collider_radius": 0.460, "y_offset": 0.910, "growth_volume": 0.064260, "emission": 0.22,
		"quips": ["INSERT 4 MORE QUARTERS TO CONTINUE!", "Sticky joystick included free.", "High score owned by 'ASS'."],
	},

	# --- TIER 5: Macro climax landmarks ---
	"executive_desk": {
		"name": "CEO Mahogany Desk", "tier": 5, "model": "res://assets/models/executive_desk.glb", "texture": "res://assets/textures/prop_executive_desk.png",
		"item_size": 1.350, "collider_radius": 0.800, "y_offset": 0.440, "growth_volume": 0.025600, "emission": 0.0,
		"quips": ["Golden parachute sold separately!", "Signed 400 layoffs on this leather.", "YOU ARE THE BOARD NOW!"],
	},
	"retro_sedan": {
		"name": "1994 Lease Sedan", "tier": 5, "model": "res://assets/models/retro_sedan.glb", "texture": "res://assets/textures/prop_retro_sedan.png",
		"item_size": 2.135, "collider_radius": 1.150, "y_offset": 0.650, "growth_volume": 0.192000, "emission": 0.05,
		"quips": ["18.9% APR over 84 easy months!", "Check Engine light is a lifestyle.", "YOU JUST ROLLED UP A WHOLE CAR!"],
	},
}

const CLIMBS: Dictionary = {
	"skateboard": {
		"name": "90s Skateboard Deck",
		"model": "res://assets/models/skateboard_ramp.glb",
		"texture": "res://assets/textures/prop_skateboard_90s.png",
		"base_w": 0.72, "base_h": 0.42, "base_d": 1.40,
	},
	"book_steps": {
		"name": "Textbook & Binder Steps",
		"model": "res://assets/models/book_steps.glb",
		"texture": "res://assets/textures/prop_book_steps.png",
		"base_w": 0.96, "base_h": 0.42, "base_d": 1.26,
	},
	"binder": {
		"name": "3-Ring Office Binder Ramp",
		"model": "res://assets/models/binder_ramp.glb",
		"texture": "res://assets/textures/prop_binder_office.png",
		"base_w": 0.92, "base_h": 0.34, "base_d": 1.16,
	},
	"ruler": {
		"name": "Wooden Yardstick Bridge",
		"model": "res://assets/models/ruler_bridge.glb",
		"texture": "res://assets/textures/prop_ruler_wood.png",
		"base_w": 1.30, "base_h": 0.06, "base_d": 0.68,
	},
	"ironing_board": {
		"name": "Leaning Ironing Board",
		"model": "res://assets/models/ironing_board.glb",
		"texture": "res://assets/textures/prop_ironing_board.png",
		"base_w": 0.84, "base_h": 0.86, "base_d": 1.95,
	},
	"pallet": {
		"name": "Loading Dock Wood Pallet",
		"model": "res://assets/models/pallet_ramp.glb",
		"texture": "res://assets/textures/prop_pallet_wood.png",
		"base_w": 1.15, "base_h": 0.46, "base_d": 1.45,
	},
	"escalator": {
		"name": "90s Mall Escalator",
		"model": "res://assets/models/escalator_ramp.glb",
		"texture": "res://assets/textures/prop_escalator.png",
		"base_w": 1.25, "base_h": 0.86, "base_d": 2.50,
	},
}

const FURNITURE: Dictionary = {
	"study_desk": {
		"name": "Particleboard Study Desk",
		"model": "res://assets/models/study_desk.glb",
		"texture": "res://assets/textures/prop_furniture_wood.png",
		"w": 1.60, "h": 0.76, "d": 0.84,
		"climbable": true,
		"under_clearance": 0.66,
		"rollable_size": 1.02,
		"growth_volume": 0.10920,
		"quips": ["Home office tax deduction absorbed!", "Stained by 400 late-night mugs."],
	},
	"coffee_table": {
		"name": "90s Laminate Coffee Table",
		"model": "res://assets/models/coffee_table.glb",
		"texture": "res://assets/textures/prop_furniture_wood.png",
		"w": 1.40, "h": 0.42, "d": 0.82,
		"climbable": true,
		"under_clearance": 0.34,
		"rollable_size": 0.82,
		"growth_volume": 0.07020,
		"quips": ["Shin-bruiser neutralized!", "Ring-stained thrift-store classic."],
	},
	"kitchen_counter": {
		"name": "Formica Kitchen Counter",
		"model": "res://assets/models/kitchen_counter.glb",
		"texture": "res://assets/textures/prop_counter_top.png",
		"w": 2.40, "h": 0.86, "d": 0.86,
		"climbable": true,
		"rollable_size": 1.30,
		"growth_volume": 0.18720,
		"quips": ["Landlord deducted $8,000 for this!", "Entire kitchenette liquidated!"],
	},
	"kitchen_island": {
		"name": "Butcher-Block Island",
		"model": "res://assets/models/kitchen_island.glb",
		"texture": "res://assets/textures/prop_counter_top.png",
		"w": 1.70, "h": 0.86, "d": 1.35,
		"climbable": true,
		"rollable_size": 1.20,
		"growth_volume": 0.12480,
		"quips": ["Rolling chef's island — wheels rusted shut!"],
	},
	"loft_bed": {
		"name": "90s College Loft Bed",
		"model": "res://assets/models/loft_bed.glb",
		"texture": "res://assets/textures/prop_loft_bed.png",
		"w": 2.20, "h": 1.38, "d": 1.30,
		"climbable": true,
		"under_clearance": 0.96,
		"rollable_size": 1.54,
		"growth_volume": 0.24960,
		"quips": ["Rent is $2,100/mo — ladder extra!"],
	},
	"conference_table": {
		"name": "Boardroom Table",
		"model": "res://assets/models/conference_table.glb",
		"texture": "res://assets/textures/prop_conference_table.png",
		"w": 2.80, "h": 0.76, "d": 1.36,
		"climbable": true,
		"under_clearance": 0.64,
		"rollable_size": 1.54,
		"growth_volume": 0.26520,
		"quips": ["Where 3-hour meetings could've been emails!"],
	},
	"mall_arch_kiosk": {
		"name": "Atrium Canopy Kiosk",
		"model": "res://assets/models/mall_arch_kiosk.glb",
		"texture": "res://assets/textures/prop_mall_kiosk.png",
		"w": 2.50, "h": 1.48, "d": 1.80,
		"climbable": true,
		"under_clearance": 0.92,
		"rollable_size": 1.80,
		"growth_volume": 0.31200,
		"emission": 0.14,
		"quips": ["Walk-under 1999 mall skyline conquered!"],
	},
	"mall_balcony": {
		"name": "2F Mall Mezzanine Balcony",
		"model": "res://assets/models/mall_balcony.glb",
		"texture": "res://assets/textures/prop_mall_balcony.png",
		"w": 3.20, "h": 1.36, "d": 2.00,
		"climbable": true,
		"under_clearance": 0.94,
		"rollable_size": 2.06,
		"growth_volume": 0.35100,
		"emission": 0.10,
		"quips": ["Entire 2nd-floor concourse liquidated!", "Food court overlook absorbed!"],
	},
	"mall_planter": {
		"name": "90s Mall Palm Planter",
		"model": "res://assets/models/mall_planter.glb",
		"texture": "res://assets/textures/prop_mall_planter.png",
		"w": 2.10, "h": 0.56, "d": 1.20,
		"climbable": true,
		"rollable_size": 1.18,
		"growth_volume": 0.11700,
		"quips": ["100% authentic indoor atrium palm!", "Terrazzo seating rim conquered!"],
	},
	"storefront_arch": {
		"name": "Neon Storefront Portal",
		"model": "res://assets/models/storefront_arch.glb",
		"texture": "res://assets/textures/prop_storefront_neon.png",
		"w": 3.40, "h": 3.20, "d": 0.45,
		"climbable": false,
		"under_clearance": 2.35,
		"emissive": 0.35,
		"emission": 0.35,
		"rollable_size": 1.84,
		"growth_volume": 0.28080,
		"quips": ["ENTIRE STOREFRONT MARQUEE LIQUIDATED!", "Neon sign buzzing inside the Katamari!"],
	},
	"drafting_table": {
		"name": "Architect Worktable",
		"model": "res://assets/models/drafting_table.glb",
		"texture": "res://assets/textures/prop_furniture_wood.png",
		"w": 1.85, "h": 0.88, "d": 1.05,
		"climbable": true,
		"under_clearance": 0.74,
		"rollable_size": 1.20,
		"growth_volume": 0.17160,
		"quips": ["Unpaid internship blueprints still taped on!"],
	},
	"display_pyramid": {
		"name": "New Releases Pyramid",
		"model": "res://assets/models/display_pyramid.glb",
		"texture": "res://assets/textures/prop_display_pyramid.png",
		"w": 2.10, "h": 1.14, "d": 2.10,
		"climbable": true,
		"stepped_tiers": [
			{"half_w": 1.05, "half_d": 1.05, "h": 0.38},
			{"half_w": 0.72, "half_d": 0.72, "h": 0.76},
			{"half_w": 0.41, "half_d": 0.41, "h": 1.14},
		],
		"rollable_size": 1.62,
		"growth_volume": 0.21840,
		"emission": 0.14,
		"quips": ["3-tier Blockbuster shrine conquered!"],
	},
	"vhs_shelf": {
		"name": "Blockbuster VHS Rack",
		"model": "res://assets/models/vhs_shelf.glb",
		"texture": "res://assets/textures/prop_vhs_rack.png",
		"w": 2.60, "h": 1.52, "d": 0.52,
		"climbable": false,
		"shelf_host": true,
		"shelf_heights": [0.65, 1.05],
		"rollable_size": 1.38,
		"growth_volume": 0.17160,
		"quips": ["Entire New Releases aisle acquired!", "Late fees forgiven by force!"],
	},
	"dining_table": {
		"name": "Food Court Pedestal Table",
		"model": "res://assets/models/dining_table.glb",
		"texture": "res://assets/textures/prop_counter_top.png",
		"w": 1.26, "h": 0.72, "d": 1.26,
		"climbable": true,
		"under_clearance": 0.64,
		"rollable_size": 0.98,
		"growth_volume": 0.09360,
		"quips": ["Sticky with 1998 Orange Julius!", "Food court seating eliminated!"],
	},
	"ramp_wedge": {
		"name": "Cardboard Ramp Wedge",
		"model": "res://assets/models/ramp_wedge.glb",
		"texture": "res://assets/textures/prop_ramp_cardboard.png",
		"w": 1.10, "h": 0.42, "d": 1.40,
		"climbable": false,
	},
	"bookshelf": {
		"name": "Stuffed Bookshelf",
		"model": "res://assets/models/bookshelf.glb",
		"texture": "res://assets/textures/prop_bookshelf.png",
		"w": 1.30, "h": 1.72, "d": 0.42,
		"climbable": false,
		"shelf_host": true,
		"shelf_heights": [0.65, 1.05],
		"rollable_size": 1.02,
		"growth_volume": 0.09360,
		"quips": ["300 unread self-help paperbacks!", "Encyclopedia Britannica '94 absorbed!"],
	},
	"file_cabinet": {
		"name": "3-Drawer File Cabinet",
		"model": "res://assets/models/file_cabinet.glb",
		"texture": "res://assets/textures/prop_file_cabinet.png",
		"w": 0.54, "h": 1.24, "d": 0.62,
		"climbable": false,
		"rollable_size": 0.76,
		"growth_volume": 0.06240,
		"quips": ["Tax audits from 1991-1996!", "Middle drawer permanently jammed!"],
	},
	"potted_plant": {
		"name": "Dusty Plastic Ficus",
		"model": "res://assets/models/potted_plant.glb",
		"texture": "res://assets/textures/prop_plant_ficus.png",
		"w": 0.52, "h": 1.15, "d": 0.52,
		"climbable": false,
		"rollable_size": 0.70,
		"growth_volume": 0.04290,
		"quips": ["Last watered during the Bush admin!", "100% authentic polyethylene foliage!"],
	},
	"floor_lamp": {
		"name": "Wobbly Floor Lamp",
		"model": "res://assets/models/floor_lamp.glb",
		"texture": "res://assets/textures/prop_floor_lamp.png",
		"w": 0.42, "h": 1.62, "d": 0.42,
		"climbable": false,
		"rollable_size": 0.76,
		"growth_volume": 0.03900,
		"emission": 0.24,
		"quips": ["Flickers whenever the fridge kicks on!", "Warm 40-watt incandescent gloom!"],
	},
	"couch_sofa": {
		"name": "Thrift-Store Sofa",
		"model": "res://assets/models/couch_sofa.glb",
		"texture": "res://assets/textures/prop_sofa_teal.png",
		"w": 2.10, "h": 0.92, "d": 0.98,
		"climbable": false,
		"rollable_size": 1.26,
		"growth_volume": 0.12480,
		"quips": ["Smells like 1994 and lost change!", "37 cents trapped deep in the cushions!"],
	},
	"tv_stand": {
		"name": "90s TV Console",
		"model": "res://assets/models/tv_stand.glb",
		"texture": "res://assets/textures/prop_furniture_wood.png",
		"w": 1.30, "h": 0.56, "d": 0.60,
		"climbable": true,
		"rollable_size": 0.78,
		"growth_volume": 0.07020,
		"quips": ["VCR still blinking 12:00!", "Magnetic glass doors rattling!"],
	},
	"mall_bench": {
		"name": "90s Mall Atrium Bench",
		"model": "res://assets/models/mall_bench.glb",
		"texture": "res://assets/textures/prop_mall_bench.png",
		"w": 1.80, "h": 0.78, "d": 0.66,
		"climbable": false,
		"rollable_size": 1.02,
		"growth_volume": 0.07020,
		"quips": ["Dedicated to shoppers waiting on Sears.", "Gum fossilized underneath since '94."],
	},
	"mall_fountain": {
		"name": "Wishing-Well Mall Fountain",
		"model": "res://assets/models/mall_fountain.glb",
		"texture": "res://assets/textures/prop_mall_fountain.png",
		"w": 2.50, "h": 1.35, "d": 2.50,
		"climbable": false,
		"rollable_size": 1.92,
		"growth_volume": 0.21840,
		"emission": 0.06,
		"quips": ["Contains $4.12 in corroded pennies!", "Smells strongly of chlorine & Auntie Anne's."],
	},
}

const HAZARDS: Dictionary = {
	"patrol_hazard": {
		"name": "Landlord Robo-Vac",
		"model": "res://assets/models/patrol_hazard.glb",
		"texture": "res://assets/textures/prop_patrol_bot.png",
		"speed": 1.38,
		"collider_radius": 0.34,
		"rollable_size": 0.74,
		"growth_volume": 0.016,
		"emission": 0.12,
		"quip": "SECURITY DEPOSIT VIOLATION DETECTED!",
	},
}

static var _material_cache: Dictionary = {}
static var _scene_cache: Dictionary = {}
static var _climb_material_cache: Dictionary = {}
static var _climb_scene_cache: Dictionary = {}
static var _furniture_material_cache: Dictionary = {}
static var _furniture_scene_cache: Dictionary = {}
static var _hazard_material_cache: Dictionary = {}
static var _hazard_scene_cache: Dictionary = {}
static var _shader: Shader = null


static func get_ps1_shader() -> Shader:
	if _shader == null:
		_shader = load(NEO_PS1_SHADER_PATH) as Shader
	return _shader


static func get_env_texture_path(env_key: String) -> String:
	return str(ENV_TEXTURES.get(env_key, ENV_TEXTURES["carpet"]))


static func get_prop_material(prop_id: String) -> ShaderMaterial:
	if _material_cache.has(prop_id):
		return _material_cache[prop_id]
	var info: Dictionary = PROPS[prop_id]
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	var tex := load(info["texture"]) as Texture2D
	mat.set_shader_parameter("albedo_tex", tex)
	mat.set_shader_parameter("uv_scale", Vector2.ONE)
	var emissive_val := float(info.get("emission", info.get("emissive", 0.0)))
	if emissive_val <= 0.0:
		if prop_id == "lava_lamp":
			emissive_val = 0.35
		elif prop_id == "desk_lamp":
			emissive_val = 0.18
	mat.set_shader_parameter("emission_boost", emissive_val)
	_material_cache[prop_id] = mat
	return mat


static func get_prop_scene(prop_id: String) -> PackedScene:
	if _scene_cache.has(prop_id):
		return _scene_cache[prop_id]
	var scene := load(PROPS[prop_id]["model"]) as PackedScene
	_scene_cache[prop_id] = scene
	return scene


static func get_climb_material(climb_id: String) -> ShaderMaterial:
	if _climb_material_cache.has(climb_id):
		return _climb_material_cache[climb_id]
	var info: Dictionary = CLIMBS[climb_id]
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	var tex := load(info["texture"]) as Texture2D
	mat.set_shader_parameter("albedo_tex", tex)
	mat.set_shader_parameter("uv_scale", Vector2.ONE)
	mat.set_shader_parameter("emission_boost", float(info.get("emission", info.get("emissive", 0.0))))
	_climb_material_cache[climb_id] = mat
	return mat


static func get_climb_scene(climb_id: String) -> PackedScene:
	if _climb_scene_cache.has(climb_id):
		return _climb_scene_cache[climb_id]
	var scene := load(CLIMBS[climb_id]["model"]) as PackedScene
	_climb_scene_cache[climb_id] = scene
	return scene


static func get_furniture_material(furniture_id: String) -> ShaderMaterial:
	if _furniture_material_cache.has(furniture_id):
		return _furniture_material_cache[furniture_id]
	var info: Dictionary = FURNITURE[furniture_id]
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	var tex := load(info["texture"]) as Texture2D
	mat.set_shader_parameter("albedo_tex", tex)
	mat.set_shader_parameter("uv_scale", Vector2.ONE)
	var emissive_val := float(info.get("emission", info.get("emissive", 0.0)))
	if emissive_val <= 0.0:
		if furniture_id == "storefront_arch":
			emissive_val = 0.35
		elif furniture_id == "floor_lamp":
			emissive_val = 0.24
		elif furniture_id == "display_pyramid" or furniture_id == "mall_arch_kiosk":
			emissive_val = 0.14
		elif furniture_id == "mall_balcony":
			emissive_val = 0.10
	mat.set_shader_parameter("emission_boost", emissive_val)
	_furniture_material_cache[furniture_id] = mat
	return mat


static func get_furniture_scene(furniture_id: String) -> PackedScene:
	if _furniture_scene_cache.has(furniture_id):
		return _furniture_scene_cache[furniture_id]
	var scene := load(FURNITURE[furniture_id]["model"]) as PackedScene
	_furniture_scene_cache[furniture_id] = scene
	return scene


static func get_hazard_material(hazard_id: String = "patrol_hazard") -> ShaderMaterial:
	if _hazard_material_cache.has(hazard_id):
		return _hazard_material_cache[hazard_id]
	var info: Dictionary = HAZARDS[hazard_id]
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	var tex := load(info["texture"]) as Texture2D
	mat.set_shader_parameter("albedo_tex", tex)
	mat.set_shader_parameter("uv_scale", Vector2.ONE)
	mat.set_shader_parameter("emission_boost", float(info.get("emission", 0.12)))
	_hazard_material_cache[hazard_id] = mat
	return mat


static func get_hazard_scene(hazard_id: String = "patrol_hazard") -> PackedScene:
	if _hazard_scene_cache.has(hazard_id):
		return _hazard_scene_cache[hazard_id]
	var scene := load(HAZARDS[hazard_id]["model"]) as PackedScene
	_hazard_scene_cache[hazard_id] = scene
	return scene


static func make_env_material(tex_path: String, uv_scale: Vector2, tint: Color = Color.WHITE) -> ShaderMaterial:
	var mat := ShaderMaterial.new()
	mat.shader = get_ps1_shader()
	mat.set_shader_parameter("albedo_tex", load(tex_path) as Texture2D)
	mat.set_shader_parameter("uv_scale", uv_scale)
	mat.set_shader_parameter("tint_color", tint)
	return mat


static func make_named_env_material(env_key: String, uv_scale: Vector2, tint: Color = Color.WHITE) -> ShaderMaterial:
	return make_env_material(get_env_texture_path(env_key), uv_scale, tint)
