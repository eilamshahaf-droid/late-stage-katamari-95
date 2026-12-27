/**
 * Shared Prop Catalog (38 low-poly .glb props across 6 scale tiers),
 * Architectural Furniture & Landmark Catalog (14 set-piece .glb models), and
 * 3 natural-floorplan, multi-zone, lived-in 1990s Maps grounded in
 * docs/STUDIO_RESEARCH_BIBLE.md:
 *   1. Studio Apartment '95 (12->78cm: Entryway Foyer, Ramped Study Desk, L-Galley Kitchen & Living Suite)
 *   2. Cubicle Farm Hell '97 (14->88cm: Multi-Level Desk & Shelf Playground w/ Elevated Sky-Bridges!)
 *   3. Dead Strip Mall '99 (18->165cm: Anchor Video Store, Octagonal Fountain Atrium, Food Court, Arcade & Parking Lot)
 */

export const PROP_CATALOG = {
  // --- TIER 0: Micro junk (pickable immediately at 12–14 cm start!) ---
  penny_coin: {
    name: "Min-Wage Penny", tier: 0, model: "./assets/models/penny_coin.glb", texture: "./assets/textures/prop_penny.png",
    itemSize: 0.070, colliderRadius: 0.045, yOffset: 0.008, growthVolume: 0.000018, emissive: 0.05,
    quips: ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
  },
  arcade_token: {
    name: "Non-Refundable Token", tier: 0, model: "./assets/models/arcade_token.glb", texture: "./assets/textures/prop_arcade_token.png",
    itemSize: 0.075, colliderRadius: 0.05, yOffset: 0.009, growthVolume: 0.000022, emissive: 0.08,
    quips: ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
  },
  battery_pack: {
    name: "Overpriced AA Battery", tier: 0, model: "./assets/models/battery_pack.glb", texture: "./assets/textures/prop_battery.png",
    itemSize: 0.085, colliderRadius: 0.045, yOffset: 0.045, growthVolume: 0.000026, emissive: 0.0,
    quips: ["Batteries NOT included (sold for $14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
  },
  sticky_note: {
    name: "Passive-Aggressive Note", tier: 0, model: "./assets/models/sticky_note.glb", texture: "./assets/textures/prop_sticky_note.png",
    itemSize: 0.092, colliderRadius: 0.06, yOffset: 0.008, growthVolume: 0.000032, emissive: 0.04,
    quips: ["'Per my last email...' (1997)", "'Please tidy up!' — Management", "Urgent! (Not actually urgent.)"],
  },
  floppy_disk: {
    name: "3.5\" Floppy Disk", tier: 0, model: "./assets/models/floppy_disk.glb", texture: "./assets/textures/prop_floppy.png",
    itemSize: 0.110, colliderRadius: 0.065, yOffset: 0.012, growthVolume: 0.000042, emissive: 0.0,
    quips: ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
  },

  // --- TIER 1: Small desktop & snack trinkets (unlocks ~14.5–29.5 cm) ---
  exposure_buck: {
    name: "$0 Exposure Buck", tier: 1, model: "./assets/models/exposure_buck.glb", texture: "./assets/textures/prop_exposure_buck.png",
    itemSize: 0.128, colliderRadius: 0.075, yOffset: 0.008, growthVolume: 0.000034, emissive: 0.0,
    quips: ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
  },
  trial_cd: {
    name: "1000-Hr Free Trial CD", tier: 1, model: "./assets/models/trial_cd.glb", texture: "./assets/textures/prop_trial_cd.png",
    itemSize: 0.140, colliderRadius: 0.072, yOffset: 0.008, growthVolume: 0.000040, emissive: 0.1,
    quips: ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
  },
  mouse_ball: {
    name: "Crusty Ball Mouse", tier: 1, model: "./assets/models/mouse_ball.glb", texture: "./assets/textures/prop_mouse_ball.png",
    itemSize: 0.152, colliderRadius: 0.075, yOffset: 0.023, growthVolume: 0.000046, emissive: 0.0,
    quips: ["Rubber ball full of 90s lint!", "IT ticket #4902: 'Still pending.'", "Two buttons, zero ergonomics."],
  },
  coffee_mug: {
    name: "#1 Expendable Mug", tier: 1, model: "./assets/models/coffee_mug.glb", texture: "./assets/textures/prop_coffee_mug.png",
    itemSize: 0.165, colliderRadius: 0.065, yOffset: 0.063, growthVolume: 0.000054, emissive: 0.0,
    quips: ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
  },
  stapler: {
    name: "Red Office Stapler", tier: 1, model: "./assets/models/stapler.glb", texture: "./assets/textures/prop_stapler.png",
    itemSize: 0.180, colliderRadius: 0.085, yOffset: 0.035, growthVolume: 0.000064, emissive: 0.04,
    quips: ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
  },
  soda_can: {
    name: "Hustle Fizz Can", tier: 1, model: "./assets/models/soda_can.glb", texture: "./assets/textures/prop_soda_can_90s.png",
    itemSize: 0.198, colliderRadius: 0.06, yOffset: 0.083, growthVolume: 0.000076, emissive: 0.06,
    quips: ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
  },
  ramen_cup: {
    name: "3AM Instant Ramen", tier: 1, model: "./assets/models/ramen_cup.glb", texture: "./assets/textures/prop_ramen_cup.png",
    itemSize: 0.212, colliderRadius: 0.08, yOffset: 0.08, growthVolume: 0.000088, emissive: 0.0,
    quips: ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
  },
  magazine_pile: {
    name: "90s Cheat-Code Zine", tier: 1, model: "./assets/models/magazine_pile.glb", texture: "./assets/textures/prop_magazine.png",
    itemSize: 0.228, colliderRadius: 0.14, yOffset: 0.04, growthVolume: 0.000102, emissive: 0.0,
    quips: ["'100 Secret Codes for Debt!'", "Free demo disc already stolen.", "Pages stuck together with Surge."],
  },
  desk_phone: {
    name: "1996 Hold-Music Phone", tier: 1, model: "./assets/models/desk_phone.glb", texture: "./assets/textures/prop_desk_phone.png",
    itemSize: 0.240, colliderRadius: 0.11, yOffset: 0.068, growthVolume: 0.000112, emissive: 0.0,
    quips: ["Caller #47 in queue (since Tuesday).", "Coiled cord permanently knotted.", "Press 9 to speak to nobody!"],
  },
  rent_bill: {
    name: "FINAL NOTICE Bill", tier: 1, model: "./assets/models/rent_bill.glb", texture: "./assets/textures/prop_final_notice_90s.png",
    itemSize: 0.250, colliderRadius: 0.13, yOffset: 0.010, growthVolume: 0.000120, emissive: 0.0,
    quips: ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
  },
  vhs_tape: {
    name: "Hustle Seminar VHS", tier: 1, model: "./assets/models/vhs_tape.glb", texture: "./assets/textures/prop_vhs_sleeve_90s.png",
    itemSize: 0.260, colliderRadius: 0.12, yOffset: 0.020, growthVolume: 0.000132, emissive: 0.0,
    quips: ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
  },

  // --- TIER 2: Mid-small clutter & Gate 1/2 barricades (unlocks ~31–57 cm) ---
  sneaker: {
    name: "Limited-Drop Sneaker", tier: 2, model: "./assets/models/sneaker.glb", texture: "./assets/textures/prop_sneaker_90s.png",
    itemSize: 0.275, colliderRadius: 0.14, yOffset: 0.075, growthVolume: 0.00018, emissive: 0.0,
    quips: ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
  },
  trash_bin: {
    name: "Overflowing Trash Bin", tier: 2, model: "./assets/models/trash_bin.glb", texture: "./assets/textures/prop_trash_bin.png",
    itemSize: 0.285, colliderRadius: 0.19, yOffset: 0.22, growthVolume: 0.00022, emissive: 0.0,
    quips: ["Full of rejected resumes!", "Shredded compliance memos inside.", "Empty me? Not in my job description."],
  },
  textbook: {
    name: "$399 Textbook Ed.14", tier: 2, model: "./assets/models/textbook.glb", texture: "./assets/textures/prop_textbook_cover.png",
    itemSize: 0.310, colliderRadius: 0.17, yOffset: 0.043, growthVolume: 0.00027, emissive: 0.0,
    quips: ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
  },
  keyboard_90s: {
    name: "Beige Mech Keyboard", tier: 2, model: "./assets/models/keyboard_90s.glb", texture: "./assets/textures/prop_keyboard.png",
    itemSize: 0.355, colliderRadius: 0.18, yOffset: 0.023, growthVolume: 0.00038, emissive: 0.0,
    quips: ["CLACK CLACK CLACK (85 decibels).", "Slightly yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
  },
  playdebt_console: {
    name: "PlayDebt 1 Console", tier: 2, model: "./assets/models/playdebt_console.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.395, colliderRadius: 0.18, yOffset: 0.043, growthVolume: 0.00050, emissive: 0.0,
    quips: ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
  },
  pizza_box: {
    name: "Corporate Pizza Box", tier: 2, model: "./assets/models/pizza_box.glb", texture: "./assets/textures/prop_pizza_box_90s.png",
    itemSize: 0.445, colliderRadius: 0.24, yOffset: 0.038, growthVolume: 0.00072, emissive: 0.0,
    quips: ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
  },
  cardboard_box: {
    name: "Eviction Moving Box", tier: 2, model: "./assets/models/cardboard_box.glb", texture: "./assets/textures/prop_cardboard_box.png",
    itemSize: 0.480, colliderRadius: 0.26, yOffset: 0.22, growthVolume: 0.00095, emissive: 0.0,
    quips: ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
  },
  cash_register: {
    name: "Beige Retail POS '98", tier: 2, model: "./assets/models/cash_register.glb", texture: "./assets/textures/prop_cash_register.png",
    itemSize: 0.500, colliderRadius: 0.21, yOffset: 0.17, growthVolume: 0.00110, emissive: 0.04,
    quips: ["PRICE CHECK ON AISLE 4!", "No cash refunds, store credit only.", "Drawer jammed on $14.37 in dimes!"],
  },

  // --- TIER 3: Appliances, chairs & shopping carts (unlocks ~61–106 cm) ---
  crt_monitor: {
    name: "Beige Office Monitor", tier: 3, model: "./assets/models/crt_monitor.glb", texture: "./assets/textures/prop_crt_monitor.png",
    itemSize: 0.540, colliderRadius: 0.25, yOffset: 0.23, growthVolume: 0.00150, emissive: 0.12,
    quips: ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
  },
  microwave: {
    name: "Breakroom Microwave", tier: 3, model: "./assets/models/microwave.glb", texture: "./assets/textures/prop_microwave.png",
    itemSize: 0.600, colliderRadius: 0.28, yOffset: 0.18, growthVolume: 0.00205, emissive: 0.05,
    quips: ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
  },
  boombox: {
    name: "90s Ghettoblaster", tier: 3, model: "./assets/models/boombox.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.660, colliderRadius: 0.26, yOffset: 0.15, growthVolume: 0.00280, emissive: 0.0,
    quips: ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
  },
  office_chair: {
    name: "Squeaky Swivel Chair", tier: 3, model: "./assets/models/office_chair.glb", texture: "./assets/textures/prop_office_chair.png",
    itemSize: 0.740, colliderRadius: 0.32, yOffset: 0.47, growthVolume: 0.00400, emissive: 0.0,
    quips: ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
  },
  water_cooler: {
    name: "Gossip Water Cooler", tier: 3, model: "./assets/models/water_cooler.glb", texture: "./assets/textures/prop_water_cooler.png",
    itemSize: 0.800, colliderRadius: 0.25, yOffset: 0.59, growthVolume: 0.00540, emissive: 0.04,
    quips: ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
  },
  shopping_cart: {
    name: "Squeaky Strip-Mall Cart", tier: 3, model: "./assets/models/shopping_cart.glb", texture: "./assets/textures/prop_shopping_cart.png",
    itemSize: 0.860, colliderRadius: 0.42, yOffset: 0.48, growthVolume: 0.00850, emissive: 0.0,
    quips: ["One front wheel aggressively pulls left.", "Quarter deposit confiscated!", "Abandoned diagonally across two stalls."],
  },
  crt_tv: {
    name: "Infomercial CRT TV", tier: 3, model: "./assets/models/crt_tv.glb", texture: "./assets/textures/prop_crt_screen_90s.png",
    itemSize: 0.890, colliderRadius: 0.42, yOffset: 0.36, growthVolume: 0.00850, emissive: 0.28,
    quips: ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
  },
  nightstand: {
    name: "Particleboard Stand", tier: 3, model: "./assets/models/nightstand.glb", texture: "./assets/textures/prop_wood_veneer.png",
    itemSize: 0.930, colliderRadius: 0.40, yOffset: 0.39, growthVolume: 0.01020, emissive: 0.0,
    quips: ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
  },

  // --- TIER 4: Big furniture, copiers & commercial units (unlocks ~111–141 cm) ---
  copy_machine: {
    name: "PC LOAD LETTER Copier", tier: 4, model: "./assets/models/copy_machine.glb", texture: "./assets/textures/prop_copy_machine.png",
    itemSize: 0.980, colliderRadius: 0.50, yOffset: 0.59, growthVolume: 0.01350, emissive: 0.06,
    quips: ["Toner low (still prints 400 memos).", "Jam in Tray 3 — please call IT.", "Warm photocopy of someone's hand!"],
  },
  futon_bed: {
    name: "$2,400/mo Futon", tier: 4, model: "./assets/models/futon_bed.glb", texture: "./assets/textures/prop_futon_plaid_90s.png",
    itemSize: 1.020, colliderRadius: 0.72, yOffset: 0.48, growthVolume: 0.01950, emissive: 0.0,
    quips: ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
  },
  vending_machine: {
    name: "$4.50 Vending Machine", tier: 4, model: "./assets/models/vending_machine.glb", texture: "./assets/textures/prop_vending_machine.png",
    itemSize: 1.080, colliderRadius: 0.54, yOffset: 1.01, growthVolume: 0.02500, emissive: 0.12,
    quips: ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
  },
  arcade_cabinet: {
    name: "Quarter-Eater Cabinet", tier: 4, model: "./assets/models/arcade_cabinet.glb", texture: "./assets/textures/prop_arcade_cabinet.png",
    itemSize: 1.240, colliderRadius: 0.46, yOffset: 0.91, growthVolume: 0.05600, emissive: 0.22,
    quips: ["INSERT 4 MORE QUARTERS TO CONTINUE!", "Sticky joystick included free.", "High score owned by 'ASS'."],
  },

  // --- TIER 5: Macro climax landmarks ---
  executive_desk: {
    name: "CEO Mahogany Desk", tier: 5, model: "./assets/models/executive_desk.glb", texture: "./assets/textures/prop_executive_desk.png",
    itemSize: 1.160, colliderRadius: 0.80, yOffset: 0.44, growthVolume: 0.03200, emissive: 0.0,
    quips: ["Golden parachute sold separately!", "Signed 400 layoffs on this leather.", "YOU ARE THE BOARD NOW!"],
  },
  retro_sedan: {
    name: "1994 Lease Sedan", tier: 5, model: "./assets/models/retro_sedan.glb", texture: "./assets/textures/prop_retro_sedan.png",
    itemSize: 1.820, colliderRadius: 1.15, yOffset: 0.65, growthVolume: 0.24000, emissive: 0.05,
    quips: ["18.9% APR over 84 easy months!", "Check Engine light is a lifestyle.", "YOU JUST ROLLED UP A WHOLE CAR!"],
  },
};

/**
 * Architectural Furniture & Landmark Set-Pieces (14 solid room fixtures that
 * support tabletop/shelf clutter, bump-to-shake loot tumbling, and late-game roll-up).
 */
export const FURNITURE_CATALOG = {
  study_desk: {
    name: "Particleboard Study Desk",
    model: "./assets/models/study_desk.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.60, h: 0.76, d: 0.84,
    climbable: true,
    rollableSize: 1.75,
    growthVolume: 0.14,
    quips: ["Home office tax deduction absorbed!", "Stained by 400 late-night mugs."],
  },
  coffee_table: {
    name: "90s Laminate Coffee Table",
    model: "./assets/models/coffee_table.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.40, h: 0.42, d: 0.82,
    climbable: true,
    rollableSize: 1.45,
    growthVolume: 0.09,
    quips: ["Shin-bruiser neutralized!", "Ring-stained thrift-store classic."],
  },
  kitchen_counter: {
    name: "Formica Kitchen Counter",
    model: "./assets/models/kitchen_counter.glb",
    texture: "./assets/textures/prop_counter_top.png",
    w: 2.40, h: 0.86, d: 0.86,
    climbable: true,
    rollableSize: 2.20,
    growthVolume: 0.24,
    quips: ["Landlord deducted $8,000 for this!", "Entire kitchenette liquidated!"],
  },
  vhs_shelf: {
    name: "Blockbuster VHS Rack",
    model: "./assets/models/vhs_shelf.glb",
    texture: "./assets/textures/prop_vhs_rack.png",
    w: 2.60, h: 1.52, d: 0.52,
    climbable: false,
    shelfHost: true,
    shelfHeights: [0.65, 1.05],
    rollableSize: 2.05,
    growthVolume: 0.22,
    quips: ["Entire New Releases aisle acquired!", "Late fees forgiven by force!"],
  },
  dining_table: {
    name: "Food Court Pedestal Table",
    model: "./assets/models/dining_table.glb",
    texture: "./assets/textures/prop_counter_top.png",
    w: 1.26, h: 0.72, d: 1.26,
    climbable: true,
    rollableSize: 1.65,
    growthVolume: 0.12,
    quips: ["Sticky with 1998 Orange Julius!", "Food court seating eliminated!"],
  },
  ramp_wedge: {
    name: "Cardboard Ramp Wedge",
    model: "./assets/models/ramp_wedge.glb",
    texture: "./assets/textures/prop_ramp_cardboard.png",
    w: 1.10, h: 0.42, d: 1.40,
    climbable: false,
  },
  bookshelf: {
    name: "Stuffed Bookshelf",
    model: "./assets/models/bookshelf.glb",
    texture: "./assets/textures/prop_bookshelf.png",
    w: 1.30, h: 1.72, d: 0.42,
    climbable: false,
    shelfHost: true,
    shelfHeights: [0.65, 1.05],
    rollableSize: 1.75,
    growthVolume: 0.12,
    quips: ["300 unread self-help paperbacks!", "Encyclopedia Britannica '94 absorbed!"],
  },
  file_cabinet: {
    name: "3-Drawer File Cabinet",
    model: "./assets/models/file_cabinet.glb",
    texture: "./assets/textures/prop_file_cabinet.png",
    w: 0.54, h: 1.24, d: 0.62,
    climbable: false,
    rollableSize: 1.35,
    growthVolume: 0.08,
    quips: ["Tax audits from 1991-1996!", "Middle drawer permanently jammed!"],
  },
  potted_plant: {
    name: "Dusty Plastic Ficus",
    model: "./assets/models/potted_plant.glb",
    texture: "./assets/textures/prop_plant_ficus.png",
    w: 0.52, h: 1.15, d: 0.52,
    climbable: false,
    rollableSize: 1.15,
    growthVolume: 0.055,
    quips: ["Last watered during the Bush admin!", "100% authentic polyethylene foliage!"],
  },
  floor_lamp: {
    name: "Wobbly Floor Lamp",
    model: "./assets/models/floor_lamp.glb",
    texture: "./assets/textures/prop_floor_lamp.png",
    w: 0.42, h: 1.62, d: 0.42,
    climbable: false,
    rollableSize: 1.20,
    growthVolume: 0.050,
    quips: ["Flickers whenever the fridge kicks on!", "Warm 40-watt incandescent gloom!"],
  },
  couch_sofa: {
    name: "Thrift-Store Sofa",
    model: "./assets/models/couch_sofa.glb",
    texture: "./assets/textures/prop_sofa_teal.png",
    w: 2.10, h: 0.92, d: 0.98,
    climbable: false,
    rollableSize: 1.85,
    growthVolume: 0.16,
    quips: ["Smells like 1994 and lost change!", "37 cents trapped deep in the cushions!"],
  },
  tv_stand: {
    name: "90s TV Console",
    model: "./assets/models/tv_stand.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.30, h: 0.56, d: 0.60,
    climbable: true,
    rollableSize: 1.50,
    growthVolume: 0.09,
    quips: ["VCR still blinking 12:00!", "Magnetic glass doors rattling!"],
  },
  mall_bench: {
    name: "90s Mall Atrium Bench",
    model: "./assets/models/mall_bench.glb",
    texture: "./assets/textures/prop_mall_bench.png",
    w: 1.80, h: 0.78, d: 0.66,
    climbable: false,
    rollableSize: 1.35,
    growthVolume: 0.09,
    quips: ["Dedicated to shoppers waiting on Sears.", "Gum fossilized underneath since '94."],
  },
  mall_fountain: {
    name: "Wishing-Well Mall Fountain",
    model: "./assets/models/mall_fountain.glb",
    texture: "./assets/textures/prop_mall_fountain.png",
    w: 2.50, h: 1.35, d: 2.50,
    climbable: false,
    rollableSize: 1.72,
    growthVolume: 0.28,
    quips: ["Contains $4.12 in corroded pennies!", "Smells strongly of chlorine & Auntie Anne's."],
  },
};

/**
 * 3 natural-floorplan, multi-zone 1990s maps with multi-level desk ramps,
 * horizontal desk-to-desk sky-bridges, bump-to-shake shelves & counters,
 * patrolling hazards, and dynamic earned progression curves.
 */
export const MAPS = [
  // =========================================================================
  // MAP 1: STUDIO APARTMENT '95
  // Nimble Apartment Scale (12cm -> 78cm Quota, 108cm S-Rank!)
  // =========================================================================
  {
    id: "studio",
    title: "1. STUDIO APARTMENT '95",
    shortTitle: "STUDIO 12→78cm",
    subtitle: "Start at 12cm! Climb ramps onto tables & your Study Desk or bump bookshelves to shake loot down -> bust Trash Bins into the Kitchenette -> raid the Living Lounge!",
    halfSize: 12.0,
    wallHeight: 4.8,
    startRadius: 0.06, // 12 cm micro start!
    targetDiameter: 0.78,
    sRankDiameter: 1.08,
    durationSec: 120,
    skyColor: 0x221d2e,
    fogColor: 0x262234,
    fogNear: 12,
    fogFar: 36,
    baseFloorTex: "carpet",
    outerWallTex: "wallpaper",
    spawn: { x: -6.0, z: 8.8 },
    floorPatches: [
      { x: 6.75, z: 6.0, w: 10.4, d: 11.9, tex: "kitchen_floor", rx: 4, ry: 4 },
    ],
    rugs: [
      { x: -6.0, z: 10.2, w: 3.8, d: 2.6, tex: "rug_accent" },
      { x: -6.0, z: 4.8, w: 6.2, d: 5.0, tex: "rug_accent" },
      { x: -8.0, z: -8.2, w: 5.4, d: 5.0, tex: "rug_accent" },
      { x: 4.2, z: -8.8, w: 6.0, d: 5.2, tex: "rug_accent" },
    ],
    windows: [
      { x: 0.0, y: 2.55, z: -11.92, ry: 0, w: 3.4, h: 2.1, tint: 0xffd9a0 },
      { x: -11.92, y: 2.45, z: 1.8, ry: Math.PI / 2, w: 2.4, h: 1.9, tint: 0xffd9a0 },
      { x: -11.92, y: 2.45, z: -6.0, ry: Math.PI / 2, w: 2.8, h: 2.0, tint: 0xffd9a0 },
      { x: 11.92, y: 2.45, z: 2.4, ry: -Math.PI / 2, w: 2.4, h: 1.9, tint: 0xffd9a0 },
      { x: 11.92, y: 2.45, z: -6.0, ry: -Math.PI / 2, w: 2.8, h: 2.0, tint: 0xffd9a0 },
      { x: -6.0, y: 2.45, z: 11.92, ry: Math.PI, w: 3.0, h: 1.9, tint: 0xffd9a0 },
      { x: 6.0, y: 2.45, z: 11.92, ry: Math.PI, w: 2.6, h: 1.9, tint: 0xffd9a0 },
    ],
    interiorWalls: [
      // Galley Kitchen partition at x = 1.5 with 3.4m kitchen doorway at z = 4.3..7.7
      { x: 1.5, z: 2.2625, w: 0.45, h: 3.4, d: 4.075, tex: "wallpaper" },
      { x: 1.5, z: 9.85, w: 0.45, h: 3.4, d: 4.3, tex: "wallpaper" },
      // Open-plan Archway between South Entry/Study (z > 0) & North Living Suite (z < 0), arch x = -3.4..1.0
      { x: -7.7, z: 0.0, w: 8.6, h: 3.6, d: 0.45, tex: "wallpaper" },
      { x: 6.5, z: 0.0, w: 11.0, h: 3.6, d: 0.45, tex: "wallpaper" },
      // Architectural bedroom stub-wall
      { x: -2.2, z: -10.5, w: 0.40, h: 3.2, d: 3.0, tex: "wallpaper" },
    ],
    furniture: [
      // Zone 1: Entryway Foyer & West Study Corner (9)
      { type: "coffee_table", x: -6.0, z: 4.8, yaw: 0 },
      { type: "study_desk", x: -11.40, z: 5.8, yaw: Math.PI / 2 },
      { type: "couch_sofa", x: -2.8, z: 11.20, yaw: Math.PI },
      { type: "tv_stand", x: -6.0, z: 0.75, yaw: 0 },
      { type: "bookshelf", x: -11.58, z: 2.8, yaw: Math.PI / 2 },
      { type: "file_cabinet", x: -11.45, z: 7.25, yaw: Math.PI / 2 },
      { type: "floor_lamp", x: -11.35, z: 11.35, yaw: 0 },
      { type: "potted_plant", x: 0.75, z: 3.85, yaw: 0 },
      { type: "potted_plant", x: 0.75, z: 8.15, yaw: 0 },

      // Zone 2: L-Shaped Galley Kitchenette & Breakfast Nook (7)
      { type: "kitchen_counter", x: 11.40, z: 4.2, yaw: -Math.PI / 2 },
      { type: "kitchen_counter", x: 11.40, z: 7.4, yaw: -Math.PI / 2 },
      { type: "kitchen_counter", x: 9.20, z: 11.40, yaw: Math.PI },
      { type: "dining_table", x: 5.6, z: 9.2, yaw: 0 },
      { type: "coffee_table", x: 5.8, z: 3.2, yaw: 0 },
      { type: "bookshelf", x: 3.6, z: 0.65, yaw: 0 },
      { type: "floor_lamp", x: 11.35, z: 0.90, yaw: 0 },

      // Zone 3: NW Sleeping Alcove & NE TV Entertainment Lounge (10 — total 26)
      { type: "coffee_table", x: 4.2, z: -9.2, yaw: 0 },
      { type: "couch_sofa", x: 4.2, z: -7.4, yaw: Math.PI },
      { type: "tv_stand", x: 4.2, z: -11.35, yaw: 0 },
      { type: "study_desk", x: -9.4, z: -1.2, yaw: 0 },
      { type: "bookshelf", x: -11.58, z: -5.2, yaw: Math.PI / 2 },
      { type: "bookshelf", x: 11.58, z: -5.6, yaw: -Math.PI / 2 },
      { type: "floor_lamp", x: -11.35, z: -11.35, yaw: 0 },
      { type: "floor_lamp", x: 6.4, z: -7.4, yaw: 0 },
      { type: "potted_plant", x: -3.8, z: -0.75, yaw: 0 },
      { type: "potted_plant", x: 1.6, z: -0.75, yaw: 0 },
    ],
    ramps: [
      // Ramp 1: Entryway rug -> Study Coffee Table (0 -> 0.42)
      { x: -6.0, z: 5.91, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // Ramp 2: Study floor -> West Study Desk (0 -> 0.76, climb straight onto your desktop!)
      { x: -10.08, z: 5.80, w: 1.80, d: 0.84, lowY: 0.0, highY: 0.76, dir: "-x" },
      // Ramp 3: Galley Kitchen floor -> Breakfast Low Island Coffee Table (0 -> 0.42)
      { x: 5.8, z: 4.31, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // Ramp 4: Galley Kitchen floor -> Breakfast Dining Table (0 -> 0.72)
      { x: 5.6, z: 7.67, w: 0.90, d: 1.80, lowY: 0.0, highY: 0.72, dir: "+z" },
      // Ramp 5: TV Lounge floor -> Living Room Coffee Table (0 -> 0.42)
      { x: 2.80, z: -9.2, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x" },
      // Ramp 6: Sleeping Alcove floor -> NW Writing Desk (0 -> 0.76)
      { x: -9.40, z: -2.52, w: 0.90, d: 1.80, lowY: 0.0, highY: 0.76, dir: "+z" },
    ],
    hazards: [
      {
        name: "Landlord Robo-Vac",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -4.2, z: -3.2 },
          { x: 6.2, z: -3.2 },
          { x: 6.2, z: -5.4 },
          { x: -4.2, z: -5.4 },
        ],
        speed: 2.3,
        colliderRadius: 0.34,
        rollableSize: 0.85,
        growthVolume: 0.015,
        quip: "SECURITY DEPOSIT VIOLATION DETECTED!",
      },
    ],
    posters: [
      { x: -6.0, y: 2.4, z: -11.92, ry: 0, tex: "poster_vhs", w: 2.3, h: 2.6 },
      { x: 6.0, y: 2.4, z: -11.92, ry: 0, tex: "poster_rent", w: 2.3, h: 2.5 },
      { x: -11.92, y: 2.3, z: 6.0, ry: Math.PI / 2, tex: "poster_soda", w: 2.4, h: 2.2 },
      { x: 11.92, y: 2.3, z: 6.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.3, h: 2.3 },
    ],
    checkpoints: [
      { name: "GALLEY KITCHENETTE", x: 5.8, z: 6.0, radius: 2.4, hint: "Climb ramps onto the Coffee Table & Study Desk (or bump shelves!) to hit ~33 cm and bust the Trash Bins!" },
      { name: "LIVING & SLEEP SUITE", x: -1.2, z: -3.2, radius: 2.6, hint: "Climb the Breakfast Table & bump Kitchen Counters to reach ~55 cm and smash the Archway Boxes!" },
      { name: "LOUNGE & FUTON RAID", x: -8.4, z: -8.8, radius: 2.8, hint: "Sweep the Lounge & Writing Desk past 78 cm Quota (108 cm S-Rank) — devour the Futons at 116 cm!" },
    ],
    fixedProps: [
      // --- Gate 1: Trash Bin Barricade across Galley Kitchenette doorway (x = 1.5, z = 4.3..7.7; unlocks ~32.4cm!) ---
      { id: "trash_bin", x: 1.5, z: 4.75, yaw: 0.08 },
      { id: "trash_bin", x: 1.5, z: 5.58, yaw: -0.06 },
      { id: "trash_bin", x: 1.5, z: 6.42, yaw: 0.11 },
      { id: "trash_bin", x: 1.5, z: 7.25, yaw: -0.09 },

      // --- Gate 2: Living Suite Archway Barricade (z = 0, x = -3.4..1.0; unlocks ~51-55cm!) ---
      { id: "pizza_box", x: -2.85, z: 0.0, yaw: 0.05 },
      { id: "cardboard_box", x: -1.75, z: 0.0, yaw: -0.08 },
      { id: "cardboard_box", x: -0.65, z: 0.0, yaw: 0.12 },
      { id: "pizza_box", x: 0.45, z: 0.0, yaw: -0.06 },

      // --- Zone 1 Vignette A: Study Coffee Table TOP (surfaceY: 0.42, via Ramp 1!) ---
      { id: "penny_coin", x: -6.38, z: 5.04, yaw: 0.2, surfaceY: 0.42 },
      { id: "sticky_note", x: -6.10, z: 5.02, yaw: -0.15, surfaceY: 0.42 },
      { id: "floppy_disk", x: -5.82, z: 5.02, yaw: 0.3, surfaceY: 0.42 },
      { id: "exposure_buck", x: -5.54, z: 5.00, yaw: -0.2, surfaceY: 0.42 },
      { id: "soda_can", x: -6.42, z: 4.62, yaw: 0.1, surfaceY: 0.42 },
      { id: "coffee_mug", x: -5.56, z: 4.62, yaw: -0.4, surfaceY: 0.42 },
      { id: "magazine_pile", x: -6.00, z: 4.64, yaw: 0.04, surfaceY: 0.42 },

      // --- Zone 1 Vignette B: West Study Desk Workstation TOP (surfaceY: 0.76, via Ramp 2!) ---
      { id: "penny_coin", x: -11.58, z: 5.20, yaw: 0.2, surfaceY: 0.76 },
      { id: "sticky_note", x: -11.20, z: 5.22, yaw: -0.2, surfaceY: 0.76 },
      { id: "floppy_disk", x: -11.58, z: 5.60, yaw: 0.1, surfaceY: 0.76 },
      { id: "mouse_ball", x: -11.18, z: 5.58, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -11.58, z: 5.98, yaw: 0.4, surfaceY: 0.76 },
      { id: "stapler", x: -11.18, z: 5.96, yaw: 0.1, surfaceY: 0.76 },
      { id: "desk_phone", x: -11.52, z: 6.38, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "trial_cd", x: -11.16, z: 6.36, yaw: 0.3, surfaceY: 0.76 },
      { id: "trash_bin", x: -10.55, z: 4.55, yaw: 0.2 },

      // --- Zone 1 Vignette C: West Study Bookshelf SHELVES (bump-to-shake! surfaceY: 0.65 & 1.05) ---
      { id: "penny_coin", x: -11.58, z: 2.36, yaw: 0.1, surfaceY: 0.65 },
      { id: "floppy_disk", x: -11.58, z: 2.80, yaw: -0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -11.58, z: 3.24, yaw: 0.15, surfaceY: 1.05 },
      { id: "battery_pack", x: -11.58, z: 2.58, yaw: 0.2, surfaceY: 1.05 },

      // --- Zone 1 Vignette D: Study TV Console TOP (surfaceY: 0.56 — bump-to-shake!) ---
      { id: "vhs_tape", x: -6.42, z: 0.75, yaw: 0.2, surfaceY: 0.56 },
      { id: "ramen_cup", x: -6.00, z: 0.75, yaw: 0.0, surfaceY: 0.56 },
      { id: "soda_can", x: -5.58, z: 0.75, yaw: 0.1, surfaceY: 0.56 },

      // --- Zone 1 Vignette E: Entryway Shoe & Mail Drop + Breadcrumb Trails ---
      { id: "sneaker", x: -7.15, z: 10.65, yaw: 0.28 },
      { id: "sneaker", x: -6.55, z: 10.75, yaw: -0.18 },
      { id: "rent_bill", x: -5.85, z: 10.55, yaw: 0.15 },
      { id: "rent_bill", x: -5.35, z: 10.72, yaw: -0.22 },
      { id: "magazine_pile", x: -6.00, z: 10.05, yaw: 0.12 },
      { id: "penny_coin", x: -5.45, z: 10.15, yaw: 0.0 },
      { id: "textbook", x: -8.40, z: 10.85, yaw: 0.08 },
      // Penny trail straight from spawn (-6.0, 8.8) up Ramp 1
      { id: "penny_coin", x: -6.00, z: 8.20, yaw: 0.0 },
      { id: "sticky_note", x: -6.18, z: 7.82, yaw: -0.25 },
      { id: "penny_coin", x: -5.82, z: 7.82, yaw: 0.2 },
      { id: "battery_pack", x: -6.00, z: 7.46, yaw: 0.4 },
      { id: "floppy_disk", x: -6.22, z: 7.12, yaw: 0.15 },
      { id: "exposure_buck", x: -5.78, z: 7.12, yaw: -0.3 },
      { id: "trial_cd", x: -6.00, z: 6.78, yaw: 0.1 },
      // Trail west toward Ramp 2 (Study Desk climb!)
      { id: "penny_coin", x: -7.65, z: 5.80, yaw: 0.1 },
      { id: "sticky_note", x: -8.15, z: 5.80, yaw: -0.2 },
      { id: "floppy_disk", x: -8.65, z: 5.80, yaw: 0.15 },
      // Trail east from Study Coffee Table -> Galley Kitchen Gate 1 (x = 1.5)
      { id: "penny_coin", x: -4.85, z: 6.00, yaw: 0.1 },
      { id: "sticky_note", x: -3.55, z: 6.00, yaw: -0.2 },
      { id: "floppy_disk", x: -2.85, z: 6.00, yaw: 0.3 },
      { id: "trial_cd", x: -2.15, z: 6.00, yaw: -0.1 },
      { id: "magazine_pile", x: -1.40, z: 6.00, yaw: 0.15 },
      { id: "soda_can", x: -0.60, z: 6.00, yaw: 0.0 },
      { id: "ramen_cup", x: 0.25, z: 6.00, yaw: 0.2 },
      // Messy living/study floor clutter ring (kept desk-scale!)
      { id: "magazine_pile", x: -3.30, z: 10.15, yaw: 0.2 },
      { id: "vhs_tape", x: -2.65, z: 10.15, yaw: -0.15 },
      { id: "soda_can", x: -2.05, z: 10.22, yaw: 0.0 },
      { id: "textbook", x: -0.95, z: 10.55, yaw: 0.18 },
      { id: "sneaker", x: -7.55, z: 4.55, yaw: -0.15 },
      { id: "textbook", x: -7.60, z: 3.45, yaw: 0.1 },
      { id: "textbook", x: -7.05, z: 3.30, yaw: -0.3 },
      { id: "vhs_tape", x: -4.75, z: 3.70, yaw: 0.1 },
      { id: "vhs_tape", x: -4.40, z: 3.75, yaw: -0.12 },
      { id: "vhs_tape", x: -4.05, z: 3.70, yaw: 0.2 },
      { id: "ramen_cup", x: -4.65, z: 6.60, yaw: 0.0 },
      { id: "soda_can", x: -4.35, z: 6.82, yaw: 0.5 },
      { id: "vhs_tape", x: -8.40, z: 8.35, yaw: -0.1 },
      { id: "textbook", x: -3.40, z: 8.60, yaw: 0.4 },
      { id: "magazine_pile", x: -2.40, z: 3.60, yaw: 0.15 },
      { id: "magazine_pile", x: -6.00, z: 1.75, yaw: 0.12 },
      { id: "vhs_tape", x: -5.45, z: 1.75, yaw: -0.15 },
      { id: "soda_can", x: -6.55, z: 1.75, yaw: 0.2 },
      { id: "trash_bin", x: -0.40, z: 2.10, yaw: -0.15 },
      { id: "sneaker", x: -9.45, z: 7.55, yaw: 0.3 },

      // --- Zone 2 Vignette A: L-Shaped Galley Kitchen Counters TOP (surfaceY: 0.86, bump-to-shake!) ---
      { id: "microwave", x: 11.40, z: 3.65, yaw: -Math.PI / 2, surfaceY: 0.86 },
      { id: "ramen_cup", x: 11.35, z: 4.45, yaw: 0.2, surfaceY: 0.86 },
      { id: "coffee_mug", x: 11.35, z: 4.95, yaw: -0.3, surfaceY: 0.86 },
      { id: "pizza_box", x: 11.40, z: 6.95, yaw: 0.1, surfaceY: 0.86 },
      { id: "soda_can", x: 11.35, z: 7.70, yaw: 0.0, surfaceY: 0.86 },
      { id: "soda_can", x: 11.35, z: 8.15, yaw: 0.4, surfaceY: 0.86 },
      { id: "playdebt_console", x: 9.65, z: 11.40, yaw: Math.PI, surfaceY: 0.86 },
      { id: "desk_phone", x: 8.55, z: 11.40, yaw: Math.PI, surfaceY: 0.86 },
      { id: "ramen_cup", x: 9.05, z: 11.20, yaw: 0.2, surfaceY: 0.86 },
      { id: "trash_bin", x: 10.45, z: 5.80, yaw: 0.15 },
      { id: "trash_bin", x: 7.55, z: 11.20, yaw: -0.2 },

      // --- Zone 2 Vignette B: Kitchen Bookshelf SHELVES (bump-to-shake! surfaceY: 0.65 & 1.05) ---
      { id: "ramen_cup", x: 3.20, z: 0.65, yaw: 0.1, surfaceY: 0.65 },
      { id: "coffee_mug", x: 3.60, z: 0.65, yaw: -0.2, surfaceY: 0.65 },
      { id: "soda_can", x: 4.00, z: 0.65, yaw: 0.2, surfaceY: 1.05 },
      { id: "rent_bill", x: 3.40, z: 0.65, yaw: 0.0, surfaceY: 1.05 },

      // --- Zone 2 Vignette C: Kitchenette Low Island TOP (surfaceY: 0.42, via Ramp 3!) + Trail ---
      { id: "pizza_box", x: 5.50, z: 3.16, yaw: 0.12, surfaceY: 0.42 },
      { id: "ramen_cup", x: 6.06, z: 3.36, yaw: 0.0, surfaceY: 0.42 },
      { id: "soda_can", x: 6.28, z: 3.04, yaw: 0.2, surfaceY: 0.42 },
      { id: "rent_bill", x: 5.88, z: 2.94, yaw: -0.25, surfaceY: 0.42 },
      { id: "penny_coin", x: 2.65, z: 5.95, yaw: 0.0 },
      { id: "soda_can", x: 3.45, z: 5.75, yaw: 0.2 },
      { id: "magazine_pile", x: 4.30, z: 5.50, yaw: -0.15 },
      { id: "ramen_cup", x: 5.15, z: 5.30, yaw: 0.1 },
      { id: "trial_cd", x: 5.80, z: 5.35, yaw: 0.2 },

      // --- Zone 2 Vignette D: Breakfast Dining Table TOP (surfaceY: 0.72, via Ramp 4!) ---
      { id: "pizza_box", x: 5.60, z: 9.20, yaw: 0.15, surfaceY: 0.72 },
      { id: "soda_can", x: 5.20, z: 8.84, yaw: 0.0, surfaceY: 0.72 },
      { id: "coffee_mug", x: 5.98, z: 9.54, yaw: -0.4, surfaceY: 0.72 },
      { id: "playdebt_console", x: 5.94, z: 8.84, yaw: 0.2, surfaceY: 0.72 },
      { id: "magazine_pile", x: 3.40, z: 7.80, yaw: 0.25 },
      { id: "ramen_cup", x: 4.20, z: 7.80, yaw: -0.2 },
      { id: "pizza_box", x: 7.95, z: 7.55, yaw: 0.15 },
      { id: "soda_can", x: 8.80, z: 9.20, yaw: 0.0 },
      { id: "cardboard_box", x: 9.60, z: 5.80, yaw: -Math.PI / 2 },
      { id: "crt_monitor", x: 8.40, z: 1.80, yaw: -0.2 },
      { id: "cardboard_box", x: 2.85, z: 10.65, yaw: 0.0 },
      { id: "keyboard_90s", x: 3.85, z: 9.20, yaw: Math.PI / 2 },
      { id: "keyboard_90s", x: 7.35, z: 9.20, yaw: -Math.PI / 2 },

      // --- Zone 3 Vignette A: NE TV & Lounge Coffee Table TOP (surfaceY: 0.42, via Ramp 5!) + TV Console (0.56) ---
      { id: "playdebt_console", x: 4.20, z: -9.20, yaw: 0.0, surfaceY: 0.42 },
      { id: "vhs_tape", x: 3.74, z: -9.10, yaw: 0.2, surfaceY: 0.42 },
      { id: "soda_can", x: 4.68, z: -9.06, yaw: 0.0, surfaceY: 0.42 },
      { id: "trial_cd", x: 4.62, z: -9.42, yaw: -0.3, surfaceY: 0.42 },
      { id: "boombox", x: 4.20, z: -11.35, yaw: 0.0, surfaceY: 0.56 },
      { id: "vhs_tape", x: 3.74, z: -11.35, yaw: 0.2, surfaceY: 0.56 },
      { id: "magazine_pile", x: 4.66, z: -11.35, yaw: -0.15, surfaceY: 0.56 },
      // Zone 3 Bookshelves SHELVES (West & East — bump-to-shake!)
      { id: "vhs_tape", x: -11.58, z: -5.60, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -11.58, z: -5.20, yaw: -0.1, surfaceY: 0.65 },
      { id: "trial_cd", x: -11.58, z: -4.80, yaw: 0.2, surfaceY: 1.05 },
      { id: "vhs_tape", x: 11.58, z: -6.00, yaw: -0.1, surfaceY: 0.65 },
      { id: "soda_can", x: 11.58, z: -5.60, yaw: 0.0, surfaceY: 0.65 },
      { id: "coffee_mug", x: 11.58, z: -5.20, yaw: 0.3, surfaceY: 1.05 },
      // Messy living rug ring around NE sofa & coffee table
      { id: "magazine_pile", x: 2.40, z: -7.50, yaw: 0.18 },
      { id: "pizza_box", x: 6.10, z: -9.20, yaw: 0.22 },
      { id: "ramen_cup", x: 5.65, z: -10.30, yaw: -0.15 },
      { id: "vhs_tape", x: 2.80, z: -10.35, yaw: 0.12 },
      { id: "soda_can", x: 5.60, z: -8.35, yaw: -0.1 },
      { id: "trash_bin", x: 7.20, z: -7.40, yaw: -0.2 },

      // --- Zone 3 Vignette B: NW Sleeping Alcove Writing Desk TOP (surfaceY: 0.76, via Ramp 6!) ---
      { id: "crt_monitor", x: -9.50, z: -1.38, yaw: 0.0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -9.30, z: -0.96, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_phone", x: -10.00, z: -1.25, yaw: 0.15, surfaceY: 0.76 },
      { id: "coffee_mug", x: -8.85, z: -1.15, yaw: 0.2, surfaceY: 0.76 },
      { id: "trash_bin", x: -8.15, z: -1.20, yaw: 0.1 },
      { id: "office_chair", x: -7.40, z: -2.55, yaw: Math.PI },
      // Bedroom Alcove: Futon Bed flanked by 2 Nightstands + Sneakers + CRT TV
      { id: "futon_bed", x: -8.4, z: -8.8, yaw: 0.0 },
      { id: "nightstand", x: -10.4, z: -8.8, yaw: 0.0 },
      { id: "nightstand", x: -6.4, z: -8.8, yaw: 0.0 },
      { id: "sneaker", x: -8.8, z: -7.2, yaw: 0.25 },
      { id: "sneaker", x: -8.1, z: -7.2, yaw: -0.2 },
      { id: "crt_tv", x: -6.8, z: -5.8, yaw: Math.PI / 2 },

      // --- Zone 3 Vignette C: Entertainment Wall & Guest Daybed Futon ---
      { id: "crt_tv", x: 1.6, z: -11.0, yaw: 0.0 },
      { id: "crt_tv", x: 7.0, z: -11.0, yaw: 0.0 },
      { id: "nightstand", x: 0.2, z: -10.8, yaw: 0.0 },
      { id: "nightstand", x: 9.8, z: -11.2, yaw: 0.0 },
      { id: "futon_bed", x: 9.8, z: -8.8, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: 10.2, z: -2.4, yaw: -Math.PI / 2 },
      { id: "nightstand", x: 8.2, z: -1.8, yaw: 0.0 },
      { id: "magazine_pile", x: -5.4, z: -7.4, yaw: 0.2 },
      { id: "pizza_box", x: 8.2, z: -6.6, yaw: -0.2 },
    ],
    zoneSpawns: [
      // Zone 1: Entryway Foyer & Study Nook micro & desktop scatter (grows 12 -> ~45cm!)
      { bounds: [-10.2, 0.4, 1.8, 10.4], items: [
        ["penny_coin", 18], ["battery_pack", 14], ["sticky_note", 16], ["floppy_disk", 12],
        ["exposure_buck", 11], ["trial_cd", 10], ["mouse_ball", 9], ["coffee_mug", 8],
        ["stapler", 7], ["soda_can", 7], ["ramen_cup", 6], ["magazine_pile", 5],
        ["desk_phone", 3], ["rent_bill", 5], ["vhs_tape", 4], ["sneaker", 2], ["textbook", 1],
      ]},
      // Zone 2: Galley Kitchenette snacks, dishes & small appliances (grows ~45 -> ~67cm!)
      { bounds: [2.6, 10.0, 1.8, 10.4], items: [
        ["penny_coin", 6], ["soda_can", 8], ["ramen_cup", 8], ["coffee_mug", 6],
        ["magazine_pile", 6], ["rent_bill", 5], ["pizza_box", 5], ["trash_bin", 4],
        ["cardboard_box", 4], ["crt_monitor", 3], ["playdebt_console", 3],
      ]},
      // Zone 3: Sleeping Alcove & TV Lounge (pushes past 78cm Quota, 108cm S-Rank & 116cm Futons -> ~138cm!)
      { bounds: [-10.2, 10.0, -10.2, -1.8], items: [
        ["magazine_pile", 6], ["vhs_tape", 6], ["soda_can", 5], ["pizza_box", 4],
        ["cardboard_box", 4], ["crt_monitor", 4], ["microwave", 5], ["boombox", 5],
        ["office_chair", 7], ["water_cooler", 3], ["crt_tv", 3], ["nightstand", 2],
      ]},
    ],
  },

  // =========================================================================
  // MAP 2: CUBICLE FARM HELL '97 — THE DESK & SHELF PLAYGROUND!
  // Elevated Multi-Desk Sky-Highways, Step-Up Ramps & Shakeable Bookshelves!
  // (14cm -> 88cm Quota, 122cm S-Rank — never requires becoming huge!)
  // =========================================================================
  {
    id: "office",
    title: "2. CUBICLE FARM HELL '97",
    shortTitle: "OFFICE 14→88cm",
    subtitle: "The Desk & Shelf Playground! Climb ramps onto desks, race across elevated desktop sky-bridges, or bump bookshelves to rain loot down -> raid Copy Room & CEO Suite!",
    halfSize: 13.0,
    wallHeight: 4.8,
    startRadius: 0.07, // 14 cm nimble desktop roller!
    targetDiameter: 0.88,
    sRankDiameter: 1.22,
    durationSec: 130,
    skyColor: 0x1d232b,
    fogColor: 0x222933,
    fogNear: 13,
    fogFar: 38,
    baseFloorTex: "office_floor",
    outerWallTex: "cubicle_wall",
    spawn: { x: -6.0, z: 11.6 },
    floorPatches: [
      { x: 7.7, z: 6.9, w: 10.4, d: 12.0, tex: "kitchen_floor", rx: 4, ry: 4 },
      { x: 0.0, z: -6.1, w: 25.8, d: 13.6, tex: "carpet", rx: 6, ry: 3 },
    ],
    rugs: [
      { x: -9.2, z: 10.8, w: 4.4, d: 3.4, tex: "rug_accent" },
      { x: 10.0, z: 8.1, w: 4.0, d: 4.2, tex: "rug_accent" },
      { x: 0.0, z: -6.8, w: 9.4, d: 7.8, tex: "rug_accent" },
    ],
    windows: [
      { x: 0.0, y: 2.6, z: -12.92, ry: 0, w: 4.4, h: 2.2, tint: 0x9cd6f5 },
      { x: -12.92, y: 2.5, z: -6.5, ry: Math.PI / 2, w: 3.6, h: 2.0, tint: 0x9cd6f5 },
      { x: -12.92, y: 2.5, z: 3.2, ry: Math.PI / 2, w: 2.8, h: 1.9, tint: 0x9cd6f5 },
      { x: -12.92, y: 2.5, z: 10.6, ry: Math.PI / 2, w: 2.8, h: 1.9, tint: 0x9cd6f5 },
      { x: 12.92, y: 2.5, z: -6.5, ry: -Math.PI / 2, w: 3.6, h: 2.0, tint: 0x9cd6f5 },
      { x: 12.92, y: 2.5, z: 2.8, ry: -Math.PI / 2, w: 2.6, h: 1.9, tint: 0x9cd6f5 },
      { x: -6.5, y: 2.5, z: 12.92, ry: Math.PI, w: 3.4, h: 1.9, tint: 0x9cd6f5 },
      { x: 7.2, y: 2.5, z: 12.92, ry: Math.PI, w: 3.2, h: 1.9, tint: 0x9cd6f5 },
    ],
    interiorWalls: [
      // Crisp Low Acoustic Cubicle Dividers flanking the Mail Cart spine (clear of ramps & desk highways!)
      { x: -10.0, z: 4.45, w: 4.6, h: 1.55, d: 0.28, tex: "cubicle_wall" },
      { x: -1.6, z: 4.45, w: 3.2, h: 1.55, d: 0.28, tex: "cubicle_wall" },
      { x: -10.4, z: 7.55, w: 4.6, h: 1.55, d: 0.28, tex: "cubicle_wall" },
      { x: -1.2, z: 7.55, w: 4.2, h: 1.55, d: 0.28, tex: "cubicle_wall" },

      // Copy Room & Breakroom divider at x = 2.4 with 3.4m doorway at z = 5.3..8.7
      { x: 2.4, z: 3.1625, w: 0.45, h: 3.2, d: 4.275, tex: "cubicle_wall" },
      { x: 2.4, z: 10.85, w: 0.45, h: 3.2, d: 4.3, tex: "cubicle_wall" },
      // Architectural stub wall separating North Copy Nook from South Breakroom
      { x: 9.8, z: 5.20, w: 6.4, h: 2.8, d: 0.35, tex: "cubicle_wall" },

      // CEO Suite bulkhead at z = 0.8 with 4.08m double-door entrance at x = -2.3..1.78
      { x: -7.65, z: 0.8, w: 10.7, h: 3.8, d: 0.45, tex: "cubicle_wall" },
      { x: 7.39, z: 0.8, w: 11.22, h: 3.8, d: 0.45, tex: "cubicle_wall" },
    ],
    furniture: [
      // --- Zone 1: 8 Connected Study Desks, 3 Bookshelves, 4 File Cabinets, Reception & Lounge (19) ---
      // SW Multi-Level Climb: Waiting Coffee Table (0.42) -> Desk A (0.76) <-> Desk B (0.76)
      { type: "couch_sofa", x: -9.2, z: 12.1, yaw: Math.PI },
      { type: "coffee_table", x: -9.2, z: 10.40, yaw: 0 },
      { type: "study_desk", x: -9.2, z: 8.47, yaw: 0 },
      { type: "study_desk", x: -11.8, z: 8.47, yaw: 0 },
      // SE Desktop Highway: Desk C (0.76) <-> Desk D (0.76)
      { type: "study_desk", x: -2.4, z: 8.47, yaw: 0 },
      { type: "study_desk", x: 0.4, z: 8.47, yaw: 0 },
      // North 4-Desk Continuous Sky-Highway: Desk E <-> Desk F <-> Desk G <-> Desk H (11m span at 0.76m!)
      { type: "study_desk", x: -11.4, z: 2.35, yaw: 0 },
      { type: "study_desk", x: -8.4, z: 2.35, yaw: 0 },
      { type: "study_desk", x: -5.4, z: 2.35, yaw: 0 },
      { type: "study_desk", x: -2.0, z: 2.35, yaw: 0 },
      // Reception Counter, Bookshelves, File Cabinets & Plant
      { type: "kitchen_counter", x: 0.5, z: 12.1, yaw: Math.PI },
      { type: "bookshelf", x: -12.60, z: 5.90, yaw: Math.PI / 2 },
      { type: "bookshelf", x: -12.60, z: 10.60, yaw: Math.PI / 2 },
      { type: "bookshelf", x: 1.85, z: 2.40, yaw: -Math.PI / 2 },
      { type: "file_cabinet", x: -10.1, z: 1.45, yaw: 0 },
      { type: "file_cabinet", x: -7.1, z: 1.45, yaw: 0 },
      { type: "file_cabinet", x: -3.8, z: 1.45, yaw: 0 },
      { type: "file_cabinet", x: -1.0, z: 9.55, yaw: 0 },
      { type: "potted_plant", x: -1.1, z: 12.2, yaw: 0 },

      // --- Zone 2: Copy Room & Toxic Breakroom (8) ---
      { type: "bookshelf", x: 4.6, z: 1.35, yaw: 0 },
      { type: "file_cabinet", x: 6.0, z: 1.45, yaw: 0 },
      { type: "kitchen_counter", x: 7.6, z: 12.2, yaw: Math.PI },
      { type: "dining_table", x: 5.2, z: 7.6, yaw: 0 },
      { type: "dining_table", x: 5.2, z: 10.4, yaw: 0 },
      { type: "couch_sofa", x: 10.0, z: 6.1, yaw: 0 },
      { type: "coffee_table", x: 10.0, z: 8.1, yaw: 0 },
      { type: "bookshelf", x: 12.60, z: 10.2, yaw: -Math.PI / 2 },

      // --- Zone 3: CEO Corner Office & Bridged Assistant Desks (9 — total 36!) ---
      { type: "study_desk", x: -5.2, z: -2.0, yaw: 0 },
      { type: "study_desk", x: -2.2, z: -2.0, yaw: 0 },
      { type: "bookshelf", x: -1.6, z: -12.50, yaw: 0 },
      { type: "bookshelf", x: 1.6, z: -12.50, yaw: 0 },
      { type: "bookshelf", x: -12.60, z: -7.2, yaw: Math.PI / 2 },
      { type: "couch_sofa", x: 9.8, z: -7.2, yaw: -Math.PI / 2 },
      { type: "coffee_table", x: 7.2, z: -7.2, yaw: Math.PI / 2 },
      { type: "tv_stand", x: 7.2, z: -11.4, yaw: 0 },
      { type: "floor_lamp", x: -4.2, z: -12.35, yaw: 0 },
    ],
    ramps: [
      // 1. Floor -> Waiting Area Coffee Table (0 -> 0.42)
      { x: -7.80, z: 10.40, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "-x" },
      // 2. STEP-UP Ramp: Waiting Coffee Table (0.42) -> SW Desk A (0.76)!
      { x: -9.20, z: 9.44, w: 0.84, d: 1.10, lowY: 0.42, highY: 0.76, dir: "-z" },
      // 3. SKY-BRIDGE: SW Desk A <-> SW Desk B (0.76 -> 0.76)
      { x: -10.50, z: 8.47, w: 1.00, d: 0.64, lowY: 0.76, highY: 0.76, dir: "-x", isBridge: true },
      // 4. Long Sloped Ramp: Floor -> SE Desk C (0 -> 0.76)
      { x: -2.40, z: 9.89, w: 0.90, d: 2.00, lowY: 0.0, highY: 0.76, dir: "-z" },
      // 5. SKY-BRIDGE: SE Desk C <-> SE Desk D (0.76 -> 0.76)
      { x: -1.00, z: 8.47, w: 1.20, d: 0.64, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true },
      // 6. Long Sloped Ramp: Bullpen Floor -> North Desk G (0 -> 0.76)
      { x: -5.40, z: 3.72, w: 0.90, d: 1.90, lowY: 0.0, highY: 0.76, dir: "-z" },
      // 7. SKY-BRIDGE: North Desk E <-> Desk F (0.76 -> 0.76)
      { x: -9.90, z: 2.35, w: 1.40, d: 0.64, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true },
      // 8. SKY-BRIDGE: North Desk F <-> Desk G (0.76 -> 0.76)
      { x: -6.90, z: 2.35, w: 1.40, d: 0.64, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true },
      // 9. SKY-BRIDGE: North Desk G <-> Desk H (0.76 -> 0.76)
      { x: -3.70, z: 2.35, w: 1.80, d: 0.64, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true },
      // 10. Breakroom Floor -> Breakroom Coffee Table (0 -> 0.42)
      { x: 10.0, z: 9.21, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // 11. Breakroom Floor -> North Dining Table (0 -> 0.72)
      { x: 6.78, z: 7.60, w: 1.90, d: 0.90, lowY: 0.0, highY: 0.72, dir: "-x" },
      // 12. SKY-BRIDGE: North Dining Table <-> South Dining Table (0.72 -> 0.72)
      { x: 5.20, z: 9.00, w: 0.72, d: 1.54, lowY: 0.72, highY: 0.72, dir: "+z", isBridge: true },
      // 13. CEO Suite Floor -> Assistant Desk 1 (0 -> 0.76)
      { x: -5.20, z: -3.37, w: 0.90, d: 1.90, lowY: 0.0, highY: 0.76, dir: "+z" },
      // 14. SKY-BRIDGE: Assistant Desk 1 <-> Assistant Desk 2 (0.76 -> 0.76)
      { x: -3.70, z: -2.00, w: 1.40, d: 0.64, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true },
      // 15. CEO Suite Floor -> Executive Coffee Table (0 -> 0.42)
      { x: 6.09, z: -7.20, w: 1.40, d: 1.10, lowY: 0.0, highY: 0.42, dir: "+x" },
    ],
    hazards: [
      {
        name: "Micromanager Mail Cart",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -10.6, z: 5.75 },
          { x: 0.2, z: 5.75 },
          { x: 0.2, z: 6.65 },
          { x: -10.6, z: 6.65 },
        ],
        speed: 2.5,
        colliderRadius: 0.34,
        rollableSize: 0.85,
        growthVolume: 0.015,
        quip: "WHERE ARE YOUR TPS REPORTS?!",
      },
    ],
    posters: [
      { x: -6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_vhs", w: 2.5, h: 2.6 },
      { x: 6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_rent", w: 2.4, h: 2.5 },
      { x: 12.92, y: 2.4, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.4, h: 2.4 },
    ],
    checkpoints: [
      { name: "COPY ROOM & BREAKROOM", x: 6.8, z: 7.0, radius: 2.6, hint: "Climb desk ramps, cross desktop sky-bridges & bump bookshelves to hit ~36 cm and bust Gate 1!" },
      { name: "CEO CORNER OFFICE", x: 0.0, z: -5.6, radius: 2.8, hint: "Sweep Breakroom table bridges & Copy Room shelves to ~62 cm and bust into the CEO Suite!" },
      { name: "EXECUTIVE DESK RAID", x: 0.0, z: -9.6, radius: 3.0, hint: "Hit 88 cm Quota (122 cm S-Rank) on desktop & lounge loot — devour the CEO Desk at 132 cm!" },
    ],
    fixedProps: [
      // --- Gate 1: Breakroom/Copy Room Doorway (x = 2.4, z = 5.3..8.7; unlocks 32.4–35.2cm!) ---
      { id: "trash_bin", x: 2.4, z: 5.75, yaw: 0.06 },
      { id: "textbook", x: 2.4, z: 6.58, yaw: -0.09 },
      { id: "textbook", x: 2.4, z: 7.42, yaw: 0.11 },
      { id: "trash_bin", x: 2.4, z: 8.25, yaw: -0.05 },

      // --- Gate 2: CEO Office Double-Door Barricade (z = 0.8, x = -2.3..1.78; unlocks 54.5–61.4cm!) ---
      { id: "cardboard_box", x: -1.65, z: 0.8, yaw: 0.15 },
      { id: "crt_monitor", x: -0.72, z: 0.8, yaw: 0.0 },
      { id: "crt_monitor", x: 0.20, z: 0.8, yaw: 0.1 },
      { id: "cardboard_box", x: 1.12, z: 0.8, yaw: -0.15 },

      // --- Zone 1 Vignette A: Waiting Coffee Table TOP (0.42, Ramp 1 -> Step-Up Ramp 2!) ---
      { id: "sticky_note", x: -9.58, z: 10.62, yaw: 0.15, surfaceY: 0.42 },
      { id: "floppy_disk", x: -9.20, z: 10.62, yaw: -0.2, surfaceY: 0.42 },
      { id: "penny_coin", x: -8.82, z: 10.62, yaw: 0.1, surfaceY: 0.42 },
      { id: "magazine_pile", x: -9.56, z: 10.22, yaw: 0.2, surfaceY: 0.42 },
      { id: "coffee_mug", x: -9.16, z: 10.22, yaw: 0.4, surfaceY: 0.42 },
      { id: "trial_cd", x: -8.80, z: 10.22, yaw: -0.15, surfaceY: 0.42 },

      // --- Zone 1 Vignette B: SW Elevated Sky-Highway (Desk A <-> Desk B, surfaceY: 0.76!) ---
      // Desk A (-9.2, 8.47)
      { id: "penny_coin", x: -9.68, z: 8.66, yaw: 0.1, surfaceY: 0.76 },
      { id: "sticky_note", x: -9.28, z: 8.66, yaw: -0.15, surfaceY: 0.76 },
      { id: "mouse_ball", x: -8.82, z: 8.66, yaw: 0.0, surfaceY: 0.76 },
      { id: "coffee_mug", x: -9.66, z: 8.28, yaw: 0.3, surfaceY: 0.76 },
      { id: "stapler", x: -9.20, z: 8.28, yaw: -0.1, surfaceY: 0.76 },
      { id: "desk_phone", x: -8.74, z: 8.28, yaw: 0.1, surfaceY: 0.76 },
      // Desk B (-11.8, 8.47)
      { id: "floppy_disk", x: -11.30, z: 8.66, yaw: 0.2, surfaceY: 0.76 },
      { id: "exposure_buck", x: -11.74, z: 8.66, yaw: -0.2, surfaceY: 0.76 },
      { id: "soda_can", x: -12.18, z: 8.64, yaw: 0.0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -11.78, z: 8.28, yaw: 0.0, surfaceY: 0.76 },
      { id: "battery_pack", x: -12.24, z: 8.28, yaw: 0.3, surfaceY: 0.76 },
      { id: "trial_cd", x: -11.30, z: 8.28, yaw: -0.1, surfaceY: 0.76 },

      // --- Zone 1 Vignette C: SE Elevated Sky-Highway (Desk C <-> Desk D, surfaceY: 0.76!) ---
      // Desk C (-2.4, 8.47)
      { id: "sticky_note", x: -2.86, z: 8.66, yaw: 0.2, surfaceY: 0.76 },
      { id: "penny_coin", x: -2.44, z: 8.66, yaw: 0.0, surfaceY: 0.76 },
      { id: "floppy_disk", x: -2.02, z: 8.66, yaw: -0.2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -2.86, z: 8.28, yaw: 0.4, surfaceY: 0.76 },
      { id: "stapler", x: -2.38, z: 8.28, yaw: -0.15, surfaceY: 0.76 },
      { id: "mouse_ball", x: -1.94, z: 8.28, yaw: 0.1, surfaceY: 0.76 },
      // Desk D (0.4, 8.47)
      { id: "trial_cd", x: -0.06, z: 8.66, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: 0.38, z: 8.66, yaw: 0.0, surfaceY: 0.76 },
      { id: "ramen_cup", x: 0.82, z: 8.64, yaw: -0.2, surfaceY: 0.76 },
      { id: "desk_phone", x: 0.00, z: 8.28, yaw: 0.15, surfaceY: 0.76 },
      { id: "magazine_pile", x: 0.56, z: 8.28, yaw: -0.1, surfaceY: 0.76 },

      // --- Zone 1 Vignette D: North 4-Desk Continuous Sky-Highway (Desks E, F, G, H, surfaceY: 0.76!) ---
      // Desk E (-11.4, 2.35)
      { id: "penny_coin", x: -11.92, z: 2.54, yaw: 0.0, surfaceY: 0.76 },
      { id: "sticky_note", x: -11.46, z: 2.54, yaw: 0.15, surfaceY: 0.76 },
      { id: "coffee_mug", x: -10.96, z: 2.54, yaw: -0.3, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -11.44, z: 2.16, yaw: 0.0, surfaceY: 0.76 },
      { id: "stapler", x: -10.92, z: 2.16, yaw: 0.1, surfaceY: 0.76 },
      // Desk F (-8.4, 2.35)
      { id: "floppy_disk", x: -8.88, z: 2.54, yaw: -0.2, surfaceY: 0.76 },
      { id: "mouse_ball", x: -8.40, z: 2.54, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: -7.92, z: 2.54, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_phone", x: -8.84, z: 2.16, yaw: 0.15, surfaceY: 0.76 },
      { id: "magazine_pile", x: -8.22, z: 2.16, yaw: -0.1, surfaceY: 0.76 },
      // Desk G (-5.4, 2.35 — Ramp 6 landing!)
      { id: "penny_coin", x: -5.88, z: 2.54, yaw: 0.1, surfaceY: 0.76 },
      { id: "sticky_note", x: -5.40, z: 2.54, yaw: -0.2, surfaceY: 0.76 },
      { id: "trial_cd", x: -4.92, z: 2.54, yaw: 0.25, surfaceY: 0.76 },
      { id: "coffee_mug", x: -5.86, z: 2.16, yaw: 0.3, surfaceY: 0.76 },
      { id: "stapler", x: -5.40, z: 2.16, yaw: -0.1, surfaceY: 0.76 },
      { id: "ramen_cup", x: -4.92, z: 2.16, yaw: 0.0, surfaceY: 0.76 },
      // Desk H (-2.0, 2.35)
      { id: "exposure_buck", x: -2.48, z: 2.54, yaw: 0.2, surfaceY: 0.76 },
      { id: "floppy_disk", x: -2.00, z: 2.54, yaw: -0.15, surfaceY: 0.76 },
      { id: "vhs_tape", x: -1.52, z: 2.54, yaw: 0.1, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -2.04, z: 2.16, yaw: 0.0, surfaceY: 0.76 },
      { id: "coffee_mug", x: -1.50, z: 2.16, yaw: -0.3, surfaceY: 0.76 },

      // --- Zone 1 Vignette E: Reception Counter (0.86) + 3 Shakeable Bookshelves (0.65 & 1.05!) ---
      { id: "desk_phone", x: -0.15, z: 12.05, yaw: Math.PI, surfaceY: 0.86 },
      { id: "stapler", x: 0.50, z: 12.05, yaw: -0.2, surfaceY: 0.86 },
      { id: "sticky_note", x: 1.05, z: 12.15, yaw: 0.15, surfaceY: 0.86 },
      { id: "coffee_mug", x: 1.40, z: 11.95, yaw: 0.3, surfaceY: 0.86 },
      // Bookshelf West-North (-12.60, 5.90)
      { id: "penny_coin", x: -12.60, z: 5.50, yaw: 0.0, surfaceY: 0.65 },
      { id: "floppy_disk", x: -12.60, z: 5.90, yaw: 0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -12.60, z: 6.30, yaw: -0.1, surfaceY: 1.05 },
      // Bookshelf West-South (-12.60, 10.60)
      { id: "sticky_note", x: -12.60, z: 10.20, yaw: 0.1, surfaceY: 0.65 },
      { id: "trial_cd", x: -12.60, z: 10.60, yaw: -0.2, surfaceY: 0.65 },
      { id: "magazine_pile", x: -12.60, z: 11.00, yaw: 0.15, surfaceY: 1.05 },
      // Bookshelf East Bullpen (1.85, 2.40)
      { id: "battery_pack", x: 1.85, z: 2.00, yaw: 0.1, surfaceY: 0.65 },
      { id: "soda_can", x: 1.85, z: 2.40, yaw: 0.0, surfaceY: 0.65 },
      { id: "rent_bill", x: 1.85, z: 2.80, yaw: -0.15, surfaceY: 1.05 },

      // --- Zone 1 Vignette F: Breadcrumb Trails (Spawn -> Ramp 1 & Ramp 4 & Ramp 6 -> Gate 1) ---
      { id: "penny_coin", x: -6.25, z: 11.15, yaw: 0.0 },
      { id: "sticky_note", x: -6.55, z: 10.80, yaw: -0.2 },
      { id: "floppy_disk", x: -6.85, z: 10.45, yaw: 0.15 },
      // Trail east toward Ramp 4 (SE Desk C climb)
      { id: "penny_coin", x: -4.85, z: 11.30, yaw: 0.1 },
      { id: "sticky_note", x: -3.85, z: 11.30, yaw: -0.2 },
      { id: "floppy_disk", x: -2.85, z: 11.30, yaw: 0.15 },
      // Trail north up central aisle toward North 4-Desk Ramp 6 (clear of Mail Cart z=5.41..6.99)
      { id: "penny_coin", x: -5.80, z: 10.10, yaw: 0.0 },
      { id: "battery_pack", x: -5.60, z: 9.40, yaw: 0.25 },
      { id: "sticky_note", x: -5.80, z: 8.70, yaw: -0.2 },
      { id: "floppy_disk", x: -5.50, z: 8.00, yaw: 0.15 },
      { id: "exposure_buck", x: -5.40, z: 7.35, yaw: -0.15 },
      // East side leading into Gate 1 doorway (x=2.4, clear of Mail Cart x <= 0.54)
      { id: "sticky_note", x: 1.00, z: 6.95, yaw: 0.1 },
      { id: "floppy_disk", x: 1.38, z: 6.65, yaw: -0.2 },
      { id: "magazine_pile", x: 1.38, z: 7.25, yaw: 0.15 },
      { id: "coffee_mug", x: 1.78, z: 6.95, yaw: 0.3 },
      // Bullpen floor clutter
      { id: "trash_bin", x: -11.40, z: 3.65, yaw: 0.15 },
      { id: "trash_bin", x: -2.00, z: 3.65, yaw: -0.2 },
      { id: "trash_bin", x: -11.40, z: 9.65, yaw: 0.1 },
      { id: "trash_bin", x: 0.40, z: 9.65, yaw: -0.15 },
      { id: "sneaker", x: -5.20, z: 9.05, yaw: -0.2 },
      { id: "sneaker", x: -6.80, z: 9.05, yaw: 0.25 },
      { id: "textbook", x: -7.40, z: 3.65, yaw: -0.3 },
      { id: "textbook", x: -0.60, z: 3.45, yaw: 0.1 },
      { id: "ramen_cup", x: -8.60, z: 3.65, yaw: 0.1 },
      { id: "soda_can", x: 1.10, z: 4.10, yaw: 0.0 },

      // --- Zone 2 Vignette A: Copy & Mail Nook + Shakeable Bookshelf (0.65 & 1.05) ---
      { id: "copy_machine", x: 8.60, z: 2.00, yaw: 0.0 },
      { id: "copy_machine", x: 11.80, z: 3.20, yaw: -Math.PI / 2 },
      { id: "cardboard_box", x: 10.40, z: 1.80, yaw: 0.08 },
      { id: "cardboard_box", x: 11.80, z: 1.80, yaw: -0.06 },
      { id: "trash_bin", x: 7.30, z: 1.85, yaw: 0.2 },
      { id: "sticky_note", x: 8.20, z: 3.35, yaw: 0.2 },
      { id: "rent_bill", x: 8.85, z: 3.45, yaw: -0.15 },
      { id: "magazine_pile", x: 6.45, z: 3.15, yaw: 0.1 },
      // Copy Room Bookshelf (4.6, 1.35)
      { id: "floppy_disk", x: 4.20, z: 1.35, yaw: 0.1, surfaceY: 0.65 },
      { id: "stapler", x: 4.60, z: 1.35, yaw: -0.2, surfaceY: 0.65 },
      { id: "rent_bill", x: 5.00, z: 1.35, yaw: 0.15, surfaceY: 1.05 },

      // --- Zone 2 Vignette B: Breakroom Counter (0.86) + Bridged Dining Tables (0.72, Ramp 11 + Bridge 12!) ---
      { id: "microwave", x: 6.95, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "microwave", x: 8.25, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "coffee_mug", x: 7.60, z: 12.05, yaw: 0.2, surfaceY: 0.86 },
      { id: "ramen_cup", x: 6.52, z: 12.00, yaw: 0.0, surfaceY: 0.86 },
      { id: "trash_bin", x: 5.75, z: 12.20, yaw: 0.2 },
      // North Dining Table (5.2, 7.6)
      { id: "pizza_box", x: 5.20, z: 7.60, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 4.80, z: 7.25, yaw: 0.0, surfaceY: 0.72 },
      { id: "ramen_cup", x: 5.62, z: 7.94, yaw: 0.3, surfaceY: 0.72 },
      { id: "coffee_mug", x: 4.80, z: 7.94, yaw: -0.2, surfaceY: 0.72 },
      // South Dining Table (5.2, 10.4 — reached via Sky-Bridge 12!)
      { id: "pizza_box", x: 5.20, z: 10.40, yaw: -0.15, surfaceY: 0.72 },
      { id: "coffee_mug", x: 4.82, z: 10.74, yaw: 0.4, surfaceY: 0.72 },
      { id: "soda_can", x: 5.58, z: 10.06, yaw: -0.2, surfaceY: 0.72 },
      { id: "playdebt_console", x: 5.56, z: 10.72, yaw: 0.1, surfaceY: 0.72 },

      // --- Zone 2 Vignette C: Breakroom Lounge Coffee Table (0.42, Ramp 10!) + Bookshelf (12.60, 10.2) ---
      { id: "pizza_box", x: 10.00, z: 8.10, yaw: 0.08, surfaceY: 0.42 },
      { id: "soda_can", x: 9.50, z: 7.96, yaw: 0.0, surfaceY: 0.42 },
      { id: "ramen_cup", x: 10.48, z: 8.22, yaw: 0.2, surfaceY: 0.42 },
      // Breakroom East Bookshelf (12.60, 10.2)
      { id: "coffee_mug", x: 12.60, z: 9.80, yaw: 0.1, surfaceY: 0.65 },
      { id: "ramen_cup", x: 12.60, z: 10.20, yaw: -0.2, surfaceY: 0.65 },
      { id: "magazine_pile", x: 12.60, z: 10.60, yaw: 0.15, surfaceY: 1.05 },
      { id: "vending_machine", x: 12.0, z: 7.2, yaw: -Math.PI / 2 },
      { id: "water_cooler", x: 3.6, z: 6.2, yaw: 0.0 },
      { id: "trash_bin", x: 10.8, z: 12.1, yaw: Math.PI },
      { id: "office_chair", x: 3.8, z: 7.6, yaw: Math.PI / 2 },
      { id: "office_chair", x: 3.8, z: 10.4, yaw: Math.PI / 2 },
      { id: "boombox", x: 9.6, z: 12.0, yaw: -0.3 },
      { id: "soda_can", x: 7.90, z: 9.40, yaw: -0.1 },

      // --- Zone 3 Vignette A: Bridged Assistant Desks (0.76, Ramp 13 + Bridge 14!) ---
      // Assistant Desk 1 (-5.2, -2.0)
      { id: "crt_monitor", x: -5.30, z: -2.18, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -5.10, z: -1.76, yaw: 0, surfaceY: 0.76 },
      { id: "desk_phone", x: -5.80, z: -2.00, yaw: 0.1, surfaceY: 0.76 },
      { id: "coffee_mug", x: -4.62, z: -1.80, yaw: -0.2, surfaceY: 0.76 },
      // Assistant Desk 2 (-2.2, -2.0 — reached via Sky-Bridge 14!)
      { id: "crt_monitor", x: -2.30, z: -2.18, yaw: 0, surfaceY: 0.76 },
      { id: "playdebt_console", x: -2.10, z: -1.76, yaw: 0.1, surfaceY: 0.76 },
      { id: "stapler", x: -2.78, z: -1.86, yaw: -0.2, surfaceY: 0.76 },
      { id: "soda_can", x: -1.62, z: -1.84, yaw: 0.0, surfaceY: 0.76 },
      { id: "trash_bin", x: -3.70, z: -0.95, yaw: 0.1 },
      { id: "office_chair", x: -2.20, z: -3.20, yaw: Math.PI },

      // --- Zone 3 Vignette B: CEO Executive Lounge Coffee Table (0.42, Ramp 15!) + TV Console (0.56) + 3 Bookshelves ---
      { id: "magazine_pile", x: 7.20, z: -7.20, yaw: 0.0, surfaceY: 0.42 },
      { id: "coffee_mug", x: 7.20, z: -6.72, yaw: 0.3, surfaceY: 0.42 },
      { id: "rent_bill", x: 7.20, z: -7.68, yaw: -0.2, surfaceY: 0.42 },
      { id: "crt_monitor", x: 7.20, z: -11.40, yaw: 0, surfaceY: 0.56 },
      { id: "desk_phone", x: 6.74, z: -11.40, yaw: 0.1, surfaceY: 0.56 },
      { id: "vhs_tape", x: 7.66, z: -11.40, yaw: -0.2, surfaceY: 0.56 },
      // CEO Credenza Bookshelves (-1.6, -12.50), (1.6, -12.50), West Wall (-12.60, -7.2)
      { id: "vhs_tape", x: -1.98, z: -12.50, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -1.22, z: -12.50, yaw: -0.1, surfaceY: 1.05 },
      { id: "coffee_mug", x: 1.22, z: -12.50, yaw: 0.2, surfaceY: 0.65 },
      { id: "rent_bill", x: 1.98, z: -12.50, yaw: -0.15, surfaceY: 1.05 },
      { id: "floppy_disk", x: -12.60, z: -7.60, yaw: 0.1, surfaceY: 0.65 },
      { id: "trial_cd", x: -12.60, z: -7.20, yaw: -0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -12.60, z: -6.80, yaw: 0.15, surfaceY: 1.05 },

      // --- Zone 3 Vignette C: CEO Corner Office & West Conference Wing ---
      { id: "executive_desk", x: 0.0, z: -9.6, yaw: 0.0 },
      { id: "executive_desk", x: -8.4, z: -8.2, yaw: 0.0 },
      { id: "copy_machine", x: -11.8, z: -2.4, yaw: Math.PI / 2 },
      { id: "water_cooler", x: -11.8, z: -5.2, yaw: Math.PI / 2 },
      { id: "vending_machine", x: -11.8, z: -10.8, yaw: Math.PI / 4 },
      { id: "vending_machine", x: 11.8, z: -2.6, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: 10.6, z: -11.2, yaw: -0.4 },
      { id: "nightstand", x: -3.8, z: -9.8, yaw: 0.0 },
      { id: "nightstand", x: 3.8, z: -9.8, yaw: 0.0 },
      { id: "office_chair", x: 0.0, z: -11.2, yaw: 0.0 },
      { id: "office_chair", x: -8.4, z: -5.6, yaw: 0.0 },
      { id: "trash_bin", x: 2.2, z: -9.6, yaw: 0.15 },
      { id: "desk_phone", x: 0.0, z: -7.8, yaw: 0.0 },
    ],
    zoneSpawns: [
      // Zone 1: Reception & Cubicle Bullpen micro & small desktop scatter (grows 14 -> ~45cm!)
      { bounds: [-11.8, 1.4, 1.8, 11.8], items: [
        ["sticky_note", 16], ["penny_coin", 14], ["floppy_disk", 12], ["battery_pack", 10],
        ["exposure_buck", 10], ["trial_cd", 9], ["mouse_ball", 8], ["stapler", 7],
        ["coffee_mug", 8], ["soda_can", 7], ["magazine_pile", 7], ["desk_phone", 3],
        ["rent_bill", 6], ["vhs_tape", 4], ["textbook", 2],
      ]},
      // Zone 2: Copy Room & Breakroom (grows ~45 -> ~72cm!)
      { bounds: [3.4, 10.6, 2.2, 11.2], items: [
        ["coffee_mug", 7], ["soda_can", 8], ["ramen_cup", 8], ["magazine_pile", 6],
        ["pizza_box", 5], ["trash_bin", 3], ["cardboard_box", 4], ["crt_monitor", 3],
        ["playdebt_console", 3], ["microwave", 2],
      ]},
      // Zone 3: CEO Corner Office (pushes past 88cm Quota, 122cm S-Rank & 132cm CEO Desk -> ~146cm!)
      { bounds: [-11.2, 11.2, -11.4, -1.4], items: [
        ["magazine_pile", 6], ["rent_bill", 5], ["desk_phone", 4], ["textbook", 4],
        ["cardboard_box", 4], ["crt_monitor", 4], ["boombox", 4], ["office_chair", 5],
        ["water_cooler", 4], ["crt_tv", 3], ["nightstand", 3], ["copy_machine", 1],
      ]},
    ],
  },

  // =========================================================================
  // MAP 3: DEAD STRIP MALL '99 — THE BIG SCALE ESCALATION MAP!
  // (18cm -> 165cm Quota, 225cm S-Rank, devour Mall Fountain & 1994 Sedans!)
  // =========================================================================
  {
    id: "mall",
    title: "3. DEAD STRIP MALL '99",
    shortTitle: "MALL 18→165cm",
    subtitle: "Climb Video Store display & checkout ramps or bump VHS racks to shake tapes loose -> circle the Mall Fountain & Arcade -> devour 1994 Lease Sedans!",
    halfSize: 14.0,
    wallHeight: 5.2,
    startRadius: 0.09, // 18 cm start!
    targetDiameter: 1.65,
    sRankDiameter: 2.25,
    durationSec: 135,
    skyColor: 0x1c1828,
    fogColor: 0x201d2e,
    fogNear: 14,
    fogFar: 42,
    baseFloorTex: "mall_floor",
    outerWallTex: "mall_wall",
    spawn: { x: -8.0, z: 11.4 },
    floorPatches: [
      { x: 6.6, z: 7.0, w: 14.6, d: 13.8, tex: "kitchen_floor", rx: 5, ry: 5 },
      { x: 0.0, z: -7.0, w: 27.8, d: 13.8, tex: "office_floor", rx: 8, ry: 4 },
    ],
    rugs: [
      { x: -7.6, z: 11.4, w: 7.4, d: 3.4, tex: "rug_accent" },
      { x: 6.4, z: 6.4, w: 6.2, d: 6.2, tex: "rug_accent" },
      { x: 11.4, z: 6.4, w: 3.2, d: 6.8, tex: "rug_accent" },
    ],
    windows: [
      { x: -13.92, y: 2.7, z: 5.6, ry: Math.PI / 2, w: 4.0, h: 2.2, tint: 0x6ee7ff },
      { x: -13.92, y: 2.7, z: -6.8, ry: Math.PI / 2, w: 4.4, h: 2.2, tint: 0xff77cc },
      { x: -2.2, y: 2.7, z: 13.92, ry: Math.PI, w: 3.2, h: 2.1, tint: 0xff77cc },
      { x: 2.2, y: 2.7, z: 13.92, ry: Math.PI, w: 3.2, h: 2.1, tint: 0x6ee7ff },
      { x: 13.92, y: 2.7, z: 2.4, ry: -Math.PI / 2, w: 3.2, h: 2.1, tint: 0xff77cc },
      { x: 13.92, y: 2.7, z: 11.4, ry: -Math.PI / 2, w: 3.2, h: 2.1, tint: 0x6ee7ff },
      { x: -6.5, y: 2.8, z: -13.92, ry: 0, w: 4.6, h: 2.2, tint: 0x6ee7ff },
      { x: 6.5, y: 2.8, z: -13.92, ry: 0, w: 4.6, h: 2.2, tint: 0xff77cc },
    ],
    interiorWalls: [
      // Anchor Video Store divider at x = -0.8 with 3.6m doorway at z = 5.2..8.8
      { x: -0.8, z: 2.725, w: 0.45, h: 3.4, d: 4.95, tex: "mall_wall" },
      { x: -0.8, z: 11.4, w: 0.45, h: 3.4, d: 5.2, tex: "mall_wall" },
      // Mall glass storefront exit bulkhead at z = 0.0 with 5.0m sliding doors at x = 0.5..5.5
      { x: -6.75, z: 0.0, w: 14.5, h: 4.0, d: 0.5, tex: "mall_wall" },
      { x: 9.75, z: 0.0, w: 8.5, h: 4.0, d: 0.5, tex: "mall_wall" },
    ],
    furniture: [
      // Zone 1: Anchor Video Store — 6 VHS Racks (shelfHost!) + Checkout Counter + Bargain Table + Preview TV Stand (9)
      { type: "vhs_shelf", x: -10.4, z: 2.6, yaw: 0 },
      { type: "vhs_shelf", x: -5.4, z: 2.6, yaw: 0 },
      { type: "vhs_shelf", x: -10.4, z: 5.6, yaw: 0 },
      { type: "vhs_shelf", x: -5.4, z: 5.6, yaw: 0 },
      { type: "vhs_shelf", x: -10.4, z: 8.6, yaw: 0 },
      { type: "vhs_shelf", x: -5.4, z: 8.6, yaw: 0 },
      { type: "kitchen_counter", x: -10.8, z: 12.2, yaw: 0 },
      { type: "coffee_table", x: -4.8, z: 11.4, yaw: 0 },
      { type: "tv_stand", x: -7.9, z: 0.85, yaw: 0 },

      // Zone 2: Central Octagonal Mall Fountain Atrium + Benches + Food Court + Arcade Prize Table (12)
      { type: "mall_fountain", x: 6.4, z: 6.4, yaw: 0 },
      { type: "mall_bench", x: 6.4, z: 3.85, yaw: 0 },
      { type: "mall_bench", x: 6.4, z: 8.95, yaw: Math.PI },
      { type: "mall_bench", x: 3.85, z: 6.4, yaw: Math.PI / 2 },
      { type: "mall_bench", x: 8.95, z: 6.4, yaw: -Math.PI / 2 },
      { type: "potted_plant", x: 4.2, z: 4.2, yaw: 0 },
      { type: "potted_plant", x: 8.6, z: 8.6, yaw: 0 },
      { type: "kitchen_counter", x: 3.8, z: 12.8, yaw: Math.PI },
      { type: "dining_table", x: 1.4, z: 3.8, yaw: 0 },
      { type: "dining_table", x: 1.4, z: 9.4, yaw: 0 },
      { type: "dining_table", x: 7.8, z: 11.4, yaw: 0 },
      { type: "coffee_table", x: 10.8, z: 6.4, yaw: Math.PI / 2 },

      // Zone 3: Outdoor Storefront Sidewalk Benches, Planters & Curb Bench Table (5 — total 26)
      { type: "mall_bench", x: -2.4, z: -1.2, yaw: 0 },
      { type: "mall_bench", x: 8.2, z: -1.2, yaw: 0 },
      { type: "potted_plant", x: -0.2, z: -1.2, yaw: 0 },
      { type: "potted_plant", x: 6.2, z: -1.2, yaw: 0 },
      { type: "coffee_table", x: -6.8, z: -1.8, yaw: 0 },
    ],
    ramps: [
      // Ramp 1: Video Store floor -> New Release Bargain Table (0 -> 0.42)
      { x: -6.20, z: 11.4, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x" },
      // Ramp 2: Video Store floor -> POS Checkout Counter (0 -> 0.86)
      { x: -10.80, z: 10.77, w: 0.90, d: 2.00, lowY: 0.0, highY: 0.86, dir: "+z" },
      // Ramp 3: Arcade Promenade -> Arcade Prize Table (0 -> 0.42)
      { x: 10.8, z: 5.00, w: 0.82, d: 1.40, lowY: 0.0, highY: 0.42, dir: "+z" },
      // Ramp 4: Food Court floor -> SE Dining Table (0 -> 0.72)
      { x: 6.27, z: 11.40, w: 1.80, d: 0.90, lowY: 0.0, highY: 0.72, dir: "+x" },
      // Ramp 5: Storefront Sidewalk -> Curb Bench Table (0 -> 0.42)
      { x: -5.40, z: -1.8, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "-x" },
    ],
    hazards: [
      {
        name: "Mall Security Bot (Fountain Promenade)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: 2.7, z: 2.0 },
          { x: 9.8, z: 2.0 },
          { x: 9.8, z: 10.2 },
          { x: 2.7, z: 10.2 },
        ],
        speed: 2.7,
        colliderRadius: 0.34,
        rollableSize: 1.05,
        growthVolume: 0.025,
        quip: "NO LOITERING WITHOUT PURCHASING!",
      },
      {
        name: "Mall Security Bot (Parking Lot Lane)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -8.0, z: -4.2 },
          { x: 8.0, z: -4.2 },
          { x: 8.0, z: -6.6 },
          { x: -8.0, z: -6.6 },
        ],
        speed: 2.9,
        colliderRadius: 0.34,
        rollableSize: 1.05,
        growthVolume: 0.025,
        quip: "UNAUTHORIZED CART REMOVAL DETECTED!",
      },
    ],
    posters: [
      { x: -7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_vhs", w: 2.8, h: 2.8 },
      { x: 7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_soda", w: 2.8, h: 2.6 },
      { x: 13.92, y: 2.6, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.8, h: 2.6 },
    ],
    checkpoints: [
      { name: "MALL FOUNTAIN ATRIUM", x: 6.4, z: 10.2, radius: 2.8, hint: "Climb Video Store ramps & bump VHS racks to grow to ~57 cm and bust Gate 1!" },
      { name: "PARKING LOT EXIT", x: 3.0, z: -4.2, radius: 3.0, hint: "Sweep Food Court & Arcade to ~92 cm and crash north through the Glass Storefront Exit!" },
      { name: "ROLL UP A 1994 SEDAN!", x: 0.0, z: -10.6, radius: 3.4, hint: "Pass 165 cm Quota -> devour the Mall Fountain (196 cm) & 1994 Lease Sedans (207 cm) for 225 cm S-Rank!" },
    ],
    fixedProps: [
      // --- Gate 1: Video Store to Mall Atrium Doorway (x = -0.8, z = 5.2..8.8; unlocks 54.5–56.8cm!) ---
      { id: "cardboard_box", x: -0.8, z: 5.65, yaw: 0.08 },
      { id: "cash_register", x: -0.8, z: 6.55, yaw: -0.09 },
      { id: "cash_register", x: -0.8, z: 7.45, yaw: 0.11 },
      { id: "cardboard_box", x: -0.8, z: 8.35, yaw: -0.06 },

      // --- Gate 2: Mall Sliding Exit Barricade (z = 0.0, x = 0.5..5.5; unlocks 75–91cm!) ---
      { id: "boombox", x: 1.15, z: 0.0, yaw: 0.1 },
      { id: "water_cooler", x: 2.40, z: 0.0, yaw: 0.0 },
      { id: "water_cooler", x: 3.60, z: 0.0, yaw: 0.05 },
      { id: "boombox", x: 4.85, z: 0.0, yaw: -0.1 },

      // --- Zone 1 Vignette A: Bargain Bin Table TOP (0.42, Ramp 1!) + Ramp Lead Trail ---
      { id: "arcade_token", x: -5.22, z: 11.40, yaw: 0.1, surfaceY: 0.42 },
      { id: "trial_cd", x: -4.94, z: 11.60, yaw: -0.2, surfaceY: 0.42 },
      { id: "vhs_tape", x: -4.94, z: 11.20, yaw: 0.15, surfaceY: 0.42 },
      { id: "playdebt_console", x: -4.46, z: 11.40, yaw: 0.05, surfaceY: 0.42 },
      { id: "arcade_token", x: -7.25, z: 11.40, yaw: 0.0 },
      { id: "penny_coin", x: -7.05, z: 11.20, yaw: 0.15 },
      { id: "sticky_note", x: -7.05, z: 11.60, yaw: -0.2 },

      // --- Zone 1 Vignette B: Video Store Checkout Counter TOP (0.86, via Ramp 2!) ---
      { id: "cash_register", x: -10.80, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "desk_phone", x: -11.55, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "vhs_tape", x: -10.05, z: 12.10, yaw: 0.2, surfaceY: 0.86 },
      { id: "stapler", x: -10.05, z: 12.42, yaw: -0.1, surfaceY: 0.86 },
      { id: "trash_bin", x: -9.15, z: 12.20, yaw: 0.1 },
      // Preview TV Stand TOP (0.56)
      { id: "crt_monitor", x: -7.90, z: 0.85, yaw: 0.0, surfaceY: 0.56 },
      { id: "vhs_tape", x: -8.36, z: 0.85, yaw: 0.15, surfaceY: 0.56 },
      { id: "magazine_pile", x: -7.44, z: 0.85, yaw: -0.2, surfaceY: 0.56 },

      // --- Zone 1 Vignette C: 6 Shakeable VHS Racks SHELVES (surfaceY: 0.65 & 1.05!) ---
      { id: "vhs_tape", x: -11.10, z: 2.60, yaw: 0.05, surfaceY: 0.65 },
      { id: "trial_cd", x: -10.40, z: 2.60, yaw: -0.1, surfaceY: 0.65 },
      { id: "vhs_tape", x: -9.70, z: 2.60, yaw: 0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -6.10, z: 2.60, yaw: -0.05, surfaceY: 0.65 },
      { id: "arcade_token", x: -5.40, z: 2.60, yaw: 0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -4.70, z: 2.60, yaw: -0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -11.10, z: 5.60, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -10.40, z: 5.60, yaw: -0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -6.10, z: 5.60, yaw: 0.05, surfaceY: 0.65 },
      { id: "trial_cd", x: -5.40, z: 5.60, yaw: 0.15, surfaceY: 1.05 },
      { id: "vhs_tape", x: -11.10, z: 8.60, yaw: -0.1, surfaceY: 0.65 },
      { id: "floppy_disk", x: -10.40, z: 8.60, yaw: 0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -6.10, z: 8.60, yaw: 0.08, surfaceY: 0.65 },
      { id: "arcade_token", x: -5.40, z: 8.60, yaw: -0.15, surfaceY: 1.05 },

      // --- Zone 1 Vignette D: Central Aisle Breadcrumb Trail & Video Store Clutter ---
      { id: "arcade_token", x: -7.90, z: 10.45, yaw: 0.0 },
      { id: "trial_cd", x: -7.90, z: 9.65, yaw: 0.2 },
      { id: "vhs_tape", x: -7.90, z: 8.85, yaw: -0.1 },
      { id: "magazine_pile", x: -7.90, z: 8.05, yaw: 0.15 },
      { id: "arcade_token", x: -7.90, z: 6.25, yaw: 0.0 },
      { id: "trial_cd", x: -7.90, z: 5.45, yaw: -0.2 },
      { id: "magazine_pile", x: -7.90, z: 4.80, yaw: 0.1 },
      { id: "vhs_tape", x: -7.90, z: 3.10, yaw: 0.05 },
      { id: "arcade_token", x: -7.90, z: 2.35, yaw: -0.15 },
      { id: "pizza_box", x: -7.90, z: 1.75, yaw: 0.0 },
      // East trail toward Gate 1 doorway (-0.8, 7.0)
      { id: "arcade_token", x: -3.75, z: 7.00, yaw: 0.0 },
      { id: "vhs_tape", x: -3.15, z: 7.00, yaw: 0.12 },
      { id: "magazine_pile", x: -1.75, z: 7.00, yaw: -0.18 },
      // Stacked VHS tapes & promo displays along the 6 racks
      { id: "vhs_tape", x: -11.0, z: 3.5, yaw: 0.05 },
      { id: "vhs_tape", x: -10.4, z: 3.5, yaw: -0.08 },
      { id: "vhs_tape", x: -9.8, z: 3.5, yaw: 0.1 },
      { id: "vhs_tape", x: -6.0, z: 3.5, yaw: -0.05 },
      { id: "vhs_tape", x: -5.4, z: 3.5, yaw: 0.12 },
      { id: "vhs_tape", x: -4.8, z: 3.5, yaw: -0.1 },
      { id: "vhs_tape", x: -11.0, z: 6.5, yaw: 0.1 },
      { id: "vhs_tape", x: -10.4, z: 6.5, yaw: -0.06 },
      { id: "vhs_tape", x: -6.0, z: 6.5, yaw: 0.08 },
      { id: "vhs_tape", x: -5.4, z: 6.5, yaw: -0.1 },
      { id: "magazine_pile", x: -12.1, z: 9.65, yaw: 0.15 },
      { id: "magazine_pile", x: -5.4, z: 9.65, yaw: -0.12 },
      { id: "soda_can", x: -9.5, z: 9.65, yaw: 0.0 },
      { id: "soda_can", x: -4.8, z: 9.65, yaw: 0.2 },
      { id: "playdebt_console", x: -7.9, z: 7.2, yaw: 0.2 },
      { id: "playdebt_console", x: -7.9, z: 4.0, yaw: -0.15 },
      { id: "pizza_box", x: -2.4, z: 3.8, yaw: 0.15 },
      { id: "pizza_box", x: -2.4, z: 10.4, yaw: -0.2 },
      { id: "cardboard_box", x: -2.4, z: 5.5, yaw: 0.08 },
      { id: "cardboard_box", x: -2.4, z: 8.6, yaw: -0.1 },
      { id: "keyboard_90s", x: -2.4, z: 7.0, yaw: 0.1 },
      { id: "sneaker", x: -12.6, z: 4.0, yaw: 0.25 },
      { id: "sneaker", x: -12.6, z: 7.2, yaw: -0.2 },
      { id: "textbook", x: -12.6, z: 10.2, yaw: 0.1 },
      { id: "trash_bin", x: -1.8, z: 4.6, yaw: 0.15 },
      { id: "trash_bin", x: -1.8, z: 9.2, yaw: -0.15 },
      { id: "crt_monitor", x: -12.6, z: 2.0, yaw: 0.3 },
      { id: "crt_monitor", x: -2.4, z: 1.8, yaw: -0.2 },

      // --- Zone 2 Vignette A: Wishing-Well Fountain Rim Penny Ring! ---
      { id: "penny_coin", x: 5.45, z: 4.85, yaw: 0.0 },
      { id: "penny_coin", x: 6.40, z: 4.78, yaw: 0.2 },
      { id: "penny_coin", x: 7.35, z: 4.85, yaw: -0.1 },
      { id: "penny_coin", x: 8.02, z: 6.40, yaw: 0.1 },
      { id: "penny_coin", x: 7.35, z: 7.95, yaw: -0.2 },
      { id: "penny_coin", x: 6.40, z: 8.02, yaw: 0.0 },
      { id: "penny_coin", x: 5.45, z: 7.95, yaw: 0.3 },
      { id: "penny_coin", x: 4.78, z: 6.40, yaw: -0.15 },
      { id: "soda_can", x: 8.55, z: 4.25, yaw: 0.0 },
      { id: "magazine_pile", x: 4.30, z: 8.55, yaw: 0.2 },

      // --- Zone 2 Vignette B: Food Court Service Counter (0.86) + 3 Dining Tables (0.72, SE Table via Ramp 4!) ---
      { id: "cash_register", x: 3.80, z: 12.80, yaw: Math.PI, surfaceY: 0.86 },
      { id: "microwave", x: 2.95, z: 12.80, yaw: Math.PI, surfaceY: 0.86 },
      { id: "pizza_box", x: 4.55, z: 12.80, yaw: 0.1, surfaceY: 0.86 },
      { id: "soda_can", x: 4.90, z: 12.60, yaw: 0.0, surfaceY: 0.86 },
      { id: "trash_bin", x: 5.75, z: 12.65, yaw: 0.15 },
      { id: "pizza_box", x: 1.40, z: 3.80, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 1.02, z: 3.46, yaw: 0.0, surfaceY: 0.72 },
      { id: "pizza_box", x: 1.40, z: 9.40, yaw: -0.12, surfaceY: 0.72 },
      { id: "coffee_mug", x: 1.78, z: 9.72, yaw: 0.4, surfaceY: 0.72 },
      { id: "ramen_cup", x: 7.80, z: 11.40, yaw: -0.1, surfaceY: 0.72 },
      { id: "pizza_box", x: 7.80, z: 11.05, yaw: 0.2, surfaceY: 0.72 },
      { id: "trash_bin", x: 1.40, z: 6.40, yaw: 0.2 },

      // --- Zone 2 Vignette C: Neon Arcade Alcove & Prize Counter TOP (0.42, Ramp 3!) ---
      { id: "arcade_token", x: 10.80, z: 5.92, yaw: 0.0, surfaceY: 0.42 },
      { id: "playdebt_console", x: 10.80, z: 6.40, yaw: Math.PI / 2, surfaceY: 0.42 },
      { id: "boombox", x: 10.80, z: 6.88, yaw: Math.PI / 2, surfaceY: 0.42 },
      { id: "arcade_token", x: 10.80, z: 3.65, yaw: 0.0 },
      { id: "arcade_token", x: 10.80, z: 4.10, yaw: 0.2 },
      { id: "arcade_cabinet", x: 12.8, z: 2.8, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 5.0, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 7.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 9.4, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 9.6, z: 12.8, yaw: Math.PI },
      { id: "vending_machine", x: 11.8, z: 12.8, yaw: Math.PI },
      { id: "trash_bin", x: 11.6, z: 10.8, yaw: -0.1 },
      { id: "crt_tv", x: 10.8, z: 1.2, yaw: 0.0 },
      { id: "water_cooler", x: 0.8, z: 12.8, yaw: Math.PI },
      { id: "shopping_cart", x: 1.2, z: 1.3, yaw: 0.35 },
      { id: "shopping_cart", x: 1.4, z: 11.4, yaw: -0.25 },

      // --- Zone 3 Vignette A: Storefront Sidewalk Curb Table TOP (0.42, Ramp 5!) + Shopping Cart Corral ---
      { id: "boombox", x: -6.80, z: -1.80, yaw: 0.0, surfaceY: 0.42 },
      { id: "soda_can", x: -7.32, z: -1.65, yaw: 0.0, surfaceY: 0.42 },
      { id: "trash_bin", x: -8.00, z: -1.80, yaw: 0.2 },
      { id: "shopping_cart", x: 10.4, z: -2.2, yaw: 0.05 },
      { id: "shopping_cart", x: 11.6, z: -2.2, yaw: -0.05 },
      { id: "shopping_cart", x: 12.8, z: -2.2, yaw: 0.08 },
      { id: "shopping_cart", x: -6.4, z: -8.8, yaw: 0.45 },
      { id: "shopping_cart", x: 0.0, z: -8.4, yaw: -0.30 },
      { id: "shopping_cart", x: 6.4, z: -8.8, yaw: 0.25 },
      { id: "shopping_cart", x: -10.8, z: -5.4, yaw: 1.2 },
      { id: "shopping_cart", x: 10.8, z: -5.4, yaw: -1.1 },

      // --- Zone 3 Vignette B: Asphalt Parking Lot Climax — 4 Boxy 1994 Lease Sedans! ---
      { id: "retro_sedan", x: -9.5, z: -10.8, yaw: 0.0 },
      { id: "retro_sedan", x: -3.2, z: -10.8, yaw: 0.0 },
      { id: "retro_sedan", x: 3.2, z: -10.8, yaw: 0.0 },
      { id: "retro_sedan", x: 9.5, z: -10.8, yaw: 0.0 },

      // --- Zone 3 Vignette C: Sidewalk Vending Bank & Arcade Liquidation Row ---
      { id: "vending_machine", x: -10.4, z: -1.3, yaw: 0.0 },
      { id: "vending_machine", x: -12.2, z: -1.3, yaw: 0.0 },
      { id: "vending_machine", x: -12.4, z: -4.0, yaw: Math.PI / 2 },
      { id: "vending_machine", x: 12.4, z: -4.0, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: -12.4, z: -7.2, yaw: Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.4, z: -7.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: -12.4, z: -10.8, yaw: Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.4, z: -10.8, yaw: -Math.PI / 2 },
      { id: "cardboard_box", x: -9.6, z: -2.8, yaw: 0.1 },
      { id: "cardboard_box", x: 9.6, z: -2.8, yaw: -0.1 },
    ],
    zoneSpawns: [
      // Zone 1: Anchor Video Store tokens, CDs, zines, VHS & Tier 2 promo boxes (grows 18 -> ~68cm!)
      { bounds: [-12.8, -1.8, 1.2, 12.8], items: [
        ["arcade_token", 14], ["penny_coin", 12], ["trial_cd", 12], ["floppy_disk", 10],
        ["exposure_buck", 8], ["battery_pack", 8], ["soda_can", 8], ["ramen_cup", 6],
        ["magazine_pile", 8], ["rent_bill", 6], ["vhs_tape", 10], ["sneaker", 4],
        ["textbook", 4], ["trash_bin", 4], ["playdebt_console", 3], ["pizza_box", 4], ["cardboard_box", 4],
      ]},
      // Zone 2: Mall Fountain Atrium, Food Court & Arcade (grows ~68 -> ~126cm!)
      { bounds: [0.6, 11.4, 1.2, 11.6], items: [
        ["arcade_token", 8], ["penny_coin", 6], ["soda_can", 7], ["ramen_cup", 6],
        ["magazine_pile", 6], ["pizza_box", 5], ["cardboard_box", 5], ["crt_monitor", 5],
        ["microwave", 4], ["boombox", 6], ["office_chair", 8], ["water_cooler", 9],
      ]},
      // Zone 3: Outdoor Sidewalk & Asphalt Parking Lot (pushes 130 -> 165 Quota -> 207 Sedan -> 225+ S-Rank!)
      { bounds: [-11.8, 11.8, -12.4, -2.0], items: [
        ["soda_can", 5], ["magazine_pile", 5], ["cardboard_box", 5],
        ["boombox", 4], ["water_cooler", 4], ["shopping_cart", 7], ["crt_tv", 4],
        ["vending_machine", 6], ["arcade_cabinet", 7],
      ]},
    ],
  },
];
