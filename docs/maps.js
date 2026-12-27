/**
 * Shared Prop Catalog (32 low-poly .glb props across 5 scale tiers) and
 * 3 multi-zone, size-gated Maps with interior architecture & places to reach.
 */

export const PROP_CATALOG = {
  // --- TIER 0: Micro junk (pickable immediately at 28 cm tiny start!) ---
  penny_coin: {
    name: "Min-Wage Penny", tier: 0, model: "./assets/models/penny_coin.glb", texture: "./assets/textures/prop_penny.png",
    itemSize: 0.14, colliderRadius: 0.08, yOffset: 0.015, growthVolume: 0.00055, emissive: 0.05,
    quips: ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
  },
  arcade_token: {
    name: "Non-Refundable Token", tier: 0, model: "./assets/models/arcade_token.glb", texture: "./assets/textures/prop_arcade_token.png",
    itemSize: 0.15, colliderRadius: 0.085, yOffset: 0.016, growthVolume: 0.0006, emissive: 0.08,
    quips: ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
  },
  sticky_note: {
    name: "Passive-Aggressive Note", tier: 0, model: "./assets/models/sticky_note.glb", texture: "./assets/textures/prop_sticky_note.png",
    itemSize: 0.16, colliderRadius: 0.09, yOffset: 0.014, growthVolume: 0.00065, emissive: 0.04,
    quips: ["'Per my last email...' (1997)", "'Please tidy up!' — Management", "Urgent! (Not actually urgent.)"],
  },
  battery_pack: {
    name: "Overpriced AA Battery", tier: 0, model: "./assets/models/battery_pack.glb", texture: "./assets/textures/prop_battery.png",
    itemSize: 0.17, colliderRadius: 0.08, yOffset: 0.075, growthVolume: 0.00072, emissive: 0.0,
    quips: ["Batteries NOT included (sold for $14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
  },
  floppy_disk: {
    name: "3.5\" Floppy Disk", tier: 0, model: "./assets/models/floppy_disk.glb", texture: "./assets/textures/prop_floppy.png",
    itemSize: 0.21, colliderRadius: 0.11, yOffset: 0.02, growthVolume: 0.00095, emissive: 0.0,
    quips: ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
  },

  // --- TIER 1: Small trinkets (unlocks immediately / at ~32-42 cm) ---
  exposure_buck: {
    name: "$0 Exposure Buck", tier: 1, model: "./assets/models/exposure_buck.glb", texture: "./assets/textures/prop_exposure_buck.png",
    itemSize: 0.23, colliderRadius: 0.12, yOffset: 0.022, growthVolume: 0.0012, emissive: 0.0,
    quips: ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
  },
  trial_cd: {
    name: "1000-Hr Free Trial CD", tier: 1, model: "./assets/models/trial_cd.glb", texture: "./assets/textures/prop_trial_cd.png",
    itemSize: 0.25, colliderRadius: 0.125, yOffset: 0.02, growthVolume: 0.0014, emissive: 0.1,
    quips: ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
  },
  mouse_ball: {
    name: "Crusty Ball Mouse", tier: 1, model: "./assets/models/mouse_ball.glb", texture: "./assets/textures/prop_mouse_ball.png",
    itemSize: 0.27, colliderRadius: 0.13, yOffset: 0.045, growthVolume: 0.0017, emissive: 0.0,
    quips: ["Rubber ball full of 90s lint!", "IT ticket #4902: 'Still pending.'", "Two buttons, zero ergonomics."],
  },
  coffee_mug: {
    name: "#1 Expendable Mug", tier: 1, model: "./assets/models/coffee_mug.glb", texture: "./assets/textures/prop_coffee_mug.png",
    itemSize: 0.29, colliderRadius: 0.13, yOffset: 0.10, growthVolume: 0.0020, emissive: 0.0,
    quips: ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
  },
  stapler: {
    name: "Red Office Stapler", tier: 1, model: "./assets/models/stapler.glb", texture: "./assets/textures/prop_stapler.png",
    itemSize: 0.31, colliderRadius: 0.14, yOffset: 0.06, growthVolume: 0.0023, emissive: 0.04,
    quips: ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
  },
  rent_bill: {
    name: "FINAL NOTICE Bill", tier: 1, model: "./assets/models/rent_bill.glb", texture: "./assets/textures/prop_final_notice_90s.png",
    itemSize: 0.34, colliderRadius: 0.17, yOffset: 0.028, growthVolume: 0.0028, emissive: 0.0,
    quips: ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
  },

  // --- TIER 2: Mid-small clutter & Gate 1 boxes (unlocks ~48-70 cm) ---
  soda_can: {
    name: "Hustle Fizz Can", tier: 2, model: "./assets/models/soda_can.glb", texture: "./assets/textures/prop_soda_can_90s.png",
    itemSize: 0.42, colliderRadius: 0.15, yOffset: 0.125, growthVolume: 0.0046, emissive: 0.06,
    quips: ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
  },
  ramen_cup: {
    name: "3AM Instant Ramen", tier: 2, model: "./assets/models/ramen_cup.glb", texture: "./assets/textures/prop_ramen_cup.png",
    itemSize: 0.45, colliderRadius: 0.16, yOffset: 0.12, growthVolume: 0.0052, emissive: 0.0,
    quips: ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
  },
  keyboard_90s: {
    name: "Beige Mech Keyboard", tier: 2, model: "./assets/models/keyboard_90s.glb", texture: "./assets/textures/prop_keyboard.png",
    itemSize: 0.48, colliderRadius: 0.20, yOffset: 0.04, growthVolume: 0.0062, emissive: 0.0,
    quips: ["CLACK CLACK CLACK (85 decibels).", "Slightly yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
  },
  vhs_tape: {
    name: "Hustle Seminar VHS", tier: 2, model: "./assets/models/vhs_tape.glb", texture: "./assets/textures/prop_vhs_sleeve_90s.png",
    itemSize: 0.50, colliderRadius: 0.20, yOffset: 0.04, growthVolume: 0.0068, emissive: 0.0,
    quips: ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
  },
  sneaker: {
    name: "Limited-Drop Sneaker", tier: 2, model: "./assets/models/sneaker.glb", texture: "./assets/textures/prop_sneaker_90s.png",
    itemSize: 0.54, colliderRadius: 0.22, yOffset: 0.12, growthVolume: 0.0078, emissive: 0.0,
    quips: ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
  },
  cardboard_box: {
    name: "Eviction Moving Box", tier: 2, model: "./assets/models/cardboard_box.glb", texture: "./assets/textures/prop_cardboard_box.png",
    itemSize: 0.62, colliderRadius: 0.30, yOffset: 0.26, growthVolume: 0.013, emissive: 0.0,
    quips: ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
  },

  // --- TIER 3: Medium gear & Gate 2 blockers (unlocks ~85-120 cm) ---
  textbook: {
    name: "$399 Textbook Ed.14", tier: 3, model: "./assets/models/textbook.glb", texture: "./assets/textures/prop_textbook_cover.png",
    itemSize: 0.74, colliderRadius: 0.26, yOffset: 0.09, growthVolume: 0.018, emissive: 0.0,
    quips: ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
  },
  crt_monitor: {
    name: "Beige Office Monitor", tier: 3, model: "./assets/models/crt_monitor.glb", texture: "./assets/textures/prop_crt_monitor.png",
    itemSize: 0.80, colliderRadius: 0.32, yOffset: 0.30, growthVolume: 0.025, emissive: 0.12,
    quips: ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
  },
  playdebt_console: {
    name: "PlayDebt 1 Console", tier: 3, model: "./assets/models/playdebt_console.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.84, colliderRadius: 0.29, yOffset: 0.08, growthVolume: 0.026, emissive: 0.0,
    quips: ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
  },
  microwave: {
    name: "Breakroom Microwave", tier: 3, model: "./assets/models/microwave.glb", texture: "./assets/textures/prop_microwave.png",
    itemSize: 0.88, colliderRadius: 0.34, yOffset: 0.22, growthVolume: 0.032, emissive: 0.05,
    quips: ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
  },
  pizza_box: {
    name: "Corporate Pizza Box", tier: 3, model: "./assets/models/pizza_box.glb", texture: "./assets/textures/prop_pizza_box_90s.png",
    itemSize: 0.90, colliderRadius: 0.33, yOffset: 0.06, growthVolume: 0.030, emissive: 0.0,
    quips: ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
  },
  office_chair: {
    name: "Squeaky Swivel Chair", tier: 3, model: "./assets/models/office_chair.glb", texture: "./assets/textures/prop_office_chair.png",
    itemSize: 0.94, colliderRadius: 0.36, yOffset: 0.46, growthVolume: 0.038, emissive: 0.0,
    quips: ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
  },
  boombox: {
    name: "90s Ghettoblaster", tier: 3, model: "./assets/models/boombox.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.98, colliderRadius: 0.36, yOffset: 0.21, growthVolume: 0.040, emissive: 0.0,
    quips: ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
  },
  water_cooler: {
    name: "Gossip Water Cooler", tier: 3, model: "./assets/models/water_cooler.glb", texture: "./assets/textures/prop_water_cooler.png",
    itemSize: 1.04, colliderRadius: 0.36, yOffset: 0.60, growthVolume: 0.048, emissive: 0.04,
    quips: ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
  },

  // --- TIER 4: Big furniture & commercial units (unlocks ~140-190 cm) ---
  crt_tv: {
    name: "Infomercial CRT TV", tier: 4, model: "./assets/models/crt_tv.glb", texture: "./assets/textures/prop_crt_screen_90s.png",
    itemSize: 1.24, colliderRadius: 0.48, yOffset: 0.41, growthVolume: 0.088, emissive: 0.28,
    quips: ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
  },
  nightstand: {
    name: "Particleboard Stand", tier: 4, model: "./assets/models/nightstand.glb", texture: "./assets/textures/prop_wood_veneer.png",
    itemSize: 1.32, colliderRadius: 0.50, yOffset: 0.46, growthVolume: 0.105, emissive: 0.0,
    quips: ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
  },
  arcade_cabinet: {
    name: "Quarter-Eater Cabinet", tier: 4, model: "./assets/models/arcade_cabinet.glb", texture: "./assets/textures/prop_arcade_cabinet.png",
    itemSize: 1.46, colliderRadius: 0.54, yOffset: 0.84, growthVolume: 0.145, emissive: 0.22,
    quips: ["INSERT 4 MORE QUARTERS TO CONTINUE!", "Sticky joystick included free.", "High score owned by 'ASS'."],
  },
  futon_bed: {
    name: "$2,400/mo Futon", tier: 4, model: "./assets/models/futon_bed.glb", texture: "./assets/textures/prop_futon_plaid_90s.png",
    itemSize: 1.56, colliderRadius: 0.68, yOffset: 0.40, growthVolume: 0.19, emissive: 0.0,
    quips: ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
  },
  vending_machine: {
    name: "$4.50 Vending Machine", tier: 4, model: "./assets/models/vending_machine.glb", texture: "./assets/textures/prop_vending_machine.png",
    itemSize: 1.62, colliderRadius: 0.60, yOffset: 0.92, growthVolume: 0.21, emissive: 0.12,
    quips: ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
  },

  // --- TIER 5: Macro climax landmarks (unlocks ~195-245 cm!) ---
  executive_desk: {
    name: "CEO Mahogany Desk", tier: 5, model: "./assets/models/executive_desk.glb", texture: "./assets/textures/prop_executive_desk.png",
    itemSize: 1.76, colliderRadius: 0.78, yOffset: 0.44, growthVolume: 0.28, emissive: 0.0,
    quips: ["Golden parachute sold separately!", "Signed 400 layoffs on this leather.", "YOU ARE THE BOARD NOW!"],
  },
  retro_sedan: {
    name: "1994 Lease Sedan", tier: 5, model: "./assets/models/retro_sedan.glb", texture: "./assets/textures/prop_retro_sedan.png",
    itemSize: 2.02, colliderRadius: 0.96, yOffset: 0.54, growthVolume: 0.42, emissive: 0.05,
    quips: ["18.9% APR over 84 easy months!", "Check Engine light is a lifestyle.", "YOU JUST ROLLED UP A WHOLE CAR!"],
  },
};

/**
 * 3 distinct, multi-zone maps with interior partition walls, doorways,
 * distinct zone floor textures, size-gated rollable barricades, and
 * reachable Zone Beacons (+15s bonus each!).
 */
export const MAPS = [
  {
    id: "studio",
    title: "1. STUDIO APARTMENT '95",
    shortTitle: "STUDIO '95",
    subtitle: "Start tiny on the study rug -> bust the Moving Box barricade into the Kitchenette -> invade the Living Alcove!",
    halfSize: 12.0,
    wallHeight: 4.8,
    startRadius: 0.14, // 28 cm tiny ball!
    targetDiameter: 1.90,
    sRankDiameter: 2.40,
    durationSec: 105,
    skyColor: 0x221d2e,
    fogColor: 0x262234,
    fogNear: 12,
    fogFar: 36,
    baseFloorTex: "carpet",
    outerWallTex: "wallpaper",
    spawn: { x: -6.2, z: 6.4 },
    // Distinct zone floor patches (x, z, w, d, texKey, repeatX, repeatY)
    floorPatches: [
      { x: 6.0, z: 6.0, w: 11.9, d: 11.9, tex: "kitchen_floor", rx: 4, ry: 4 },
    ],
    // Solid interior partition walls (x, z, w, h, d, texKey) with wide doorways!
    interiorWalls: [
      // Divider between Zone 1 (Study Nook) & Zone 2 (Kitchenette) with 3.4m doorway at z = 6
      { x: 0.0, z: 2.15, w: 0.45, h: 3.4, d: 4.3, tex: "wallpaper" },
      { x: 0.0, z: 9.85, w: 0.45, h: 3.4, d: 4.3, tex: "wallpaper" },
      // Divider between South rooms (z > 0) & Zone 3 (Living Alcove z < 0) with 4.4m central arch at x = 0
      { x: -7.1, z: 0.0, w: 9.8, h: 3.6, d: 0.45, tex: "wallpaper" },
      { x: 7.1, z: 0.0, w: 9.8, h: 3.6, d: 0.45, tex: "wallpaper" },
    ],
    posters: [
      { x: -6.0, y: 2.4, z: -11.92, ry: 0, tex: "poster_vhs", w: 2.3, h: 2.6 },
      { x: 6.0, y: 2.4, z: -11.92, ry: 0, tex: "poster_rent", w: 2.3, h: 2.5 },
      { x: -11.92, y: 2.3, z: 6.0, ry: Math.PI / 2, tex: "poster_soda", w: 2.4, h: 2.2 },
      { x: 11.92, y: 2.3, z: 6.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.3, h: 2.3 },
    ],
    // Places you need to reach in order (each grants +15s overtime!)
    checkpoints: [
      { name: "KITCHENETTE GATE", x: 5.5, z: 6.0, radius: 2.4, hint: "Grow to ~70 cm to roll through the Moving Boxes!" },
      { name: "LIVING ALCOVE", x: 0.0, z: -6.5, radius: 2.8, hint: "Grow to ~105 cm & roll north into the Living Alcove!" },
      { name: "FUTON LIQUIDATION", x: -7.5, z: -7.8, radius: 2.8, hint: "Hit 178 cm+ and devour the $2,400/mo Futon!" },
    ],
    // Hand-placed gate barricades & landmark heroes
    fixedProps: [
      // Gate 1: Moving box barricade across the Kitchenette doorway (x = 0, z = 4.9..7.1)
      { id: "cardboard_box", x: 0.0, z: 5.0, yaw: 0.1 },
      { id: "cardboard_box", x: 0.0, z: 6.0, yaw: -0.08 },
      { id: "cardboard_box", x: 0.0, z: 7.0, yaw: 0.14 },
      // Gate 2: Living Alcove archway barricade (z = 0, x = -1.6..1.6)
      { id: "microwave", x: -1.35, z: 0.0, yaw: 0.05 },
      { id: "pizza_box", x: 0.0, z: 0.0, yaw: 0.3 },
      { id: "microwave", x: 1.35, z: 0.0, yaw: -0.1 },
      // Zone 3 Climax Furniture
      { id: "futon_bed", x: -7.5, z: -8.6, yaw: 0.35 },
      { id: "futon_bed", x: 7.6, z: -8.4, yaw: -0.4 },
      { id: "crt_tv", x: 0.0, z: -9.8, yaw: 0.0 },
      { id: "crt_tv", x: -9.6, z: -3.2, yaw: 1.2 },
      { id: "nightstand", x: -3.6, z: -10.2, yaw: 0.0 },
      { id: "nightstand", x: 3.6, z: -10.2, yaw: 0.0 },
      { id: "vending_machine", x: 9.8, z: -3.0, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 9.6, z: 2.2, yaw: -Math.PI / 2 },
    ],
    // Zone-scoped prop spawners so progression flows naturally room by room!
    zoneSpawns: [
      // Zone 1: Study Nook (Micro -> Tier 1 -> Tier 2)
      { bounds: [-10.8, -1.2, 1.4, 10.8], items: [
        ["penny_coin", 12], ["battery_pack", 10], ["sticky_note", 10], ["floppy_disk", 10],
        ["exposure_buck", 9], ["trial_cd", 8], ["mouse_ball", 6], ["rent_bill", 6],
        ["coffee_mug", 6], ["soda_can", 7], ["vhs_tape", 6], ["keyboard_90s", 4], ["sneaker", 4],
      ]},
      // Zone 2: Kitchenette (Tier 1 -> Tier 2 -> Tier 3)
      { bounds: [1.4, 10.8, 1.4, 10.8], items: [
        ["exposure_buck", 5], ["coffee_mug", 6], ["soda_can", 8], ["ramen_cup", 8],
        ["vhs_tape", 5], ["cardboard_box", 4], ["pizza_box", 6], ["microwave", 3],
        ["playdebt_console", 4], ["textbook", 5], ["boombox", 3],
      ]},
      // Zone 3: Living Alcove (Tier 2 -> Tier 3 -> Tier 4)
      { bounds: [-10.8, 10.8, -10.6, -1.5], items: [
        ["ramen_cup", 5], ["sneaker", 5], ["textbook", 6], ["playdebt_console", 4],
        ["pizza_box", 5], ["boombox", 4], ["office_chair", 4], ["crt_monitor", 4],
        ["crt_tv", 3], ["nightstand", 3], ["water_cooler", 3],
      ]},
    ],
  },

  {
    id: "office",
    title: "2. CUBICLE FARM HELL '97",
    shortTitle: "CUBICLE '97",
    subtitle: "Roll through low cubicle dividers -> smash into the Toxic Breakroom -> raid the CEO's Corner Office!",
    halfSize: 13.0,
    wallHeight: 4.8,
    startRadius: 0.14, // 28 cm tiny start!
    targetDiameter: 2.10,
    sRankDiameter: 2.65,
    durationSec: 115,
    skyColor: 0x1d232b,
    fogColor: 0x222933,
    fogNear: 13,
    fogFar: 38,
    baseFloorTex: "office_floor",
    outerWallTex: "cubicle_wall",
    spawn: { x: -7.5, z: 7.5 },
    floorPatches: [
      { x: 7.5, z: 7.0, w: 10.8, d: 11.8, tex: "kitchen_floor", rx: 4, ry: 4 },
      { x: 0.0, z: -7.0, w: 25.8, d: 11.8, tex: "carpet", rx: 6, ry: 3 },
    ],
    interiorWalls: [
      // Low 1.65m cubicle dividers inside Zone 1 (you start shorter than them, then tower over them!)
      { x: -7.5, z: 4.0, w: 5.5, h: 1.65, d: 0.35, tex: "cubicle_wall" },
      { x: -3.2, z: 8.6, w: 0.35, h: 1.65, d: 5.2, tex: "cubicle_wall" },
      // Breakroom divider at x = 2.0 with 3.4m doorway at z = 7.0
      { x: 2.0, z: 3.1, w: 0.45, h: 3.2, d: 4.4, tex: "cubicle_wall" },
      { x: 2.0, z: 10.8, w: 0.45, h: 3.2, d: 4.4, tex: "cubicle_wall" },
      // CEO Suite bulkhead at z = 0.8 with 4.6m double-door entrance at x = 0
      { x: -7.6, z: 0.8, w: 10.8, h: 3.8, d: 0.45, tex: "cubicle_wall" },
      { x: 7.6, z: 0.8, w: 10.8, h: 3.8, d: 0.45, tex: "cubicle_wall" },
    ],
    posters: [
      { x: -6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_vhs", w: 2.5, h: 2.6 },
      { x: 6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_rent", w: 2.4, h: 2.5 },
      { x: 12.92, y: 2.4, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.4, h: 2.4 },
    ],
    checkpoints: [
      { name: "TOXIC BREAKROOM", x: 7.5, z: 7.0, radius: 2.6, hint: "Grow to ~70 cm to bust the Archive Box barricade!" },
      { name: "CEO CORNER OFFICE", x: 0.0, z: -5.5, radius: 2.8, hint: "Grow to ~110 cm & roll north past the Swivel Chairs!" },
      { name: "EXECUTIVE DESK RAID", x: 0.0, z: -9.5, radius: 3.0, hint: "Reach 200 cm+ to absorb the CEO Mahogany Desk!" },
    ],
    fixedProps: [
      // Gate 1: Breakroom doorway boxes (x = 2.0, z = 5.9..8.1)
      { id: "cardboard_box", x: 2.0, z: 6.0, yaw: 0.05 },
      { id: "cardboard_box", x: 2.0, z: 7.0, yaw: -0.1 },
      { id: "cardboard_box", x: 2.0, z: 8.0, yaw: 0.08 },
      // Gate 2: CEO Office entrance barricade (z = 0.8)
      { id: "office_chair", x: -1.4, z: 0.8, yaw: 0.2 },
      { id: "water_cooler", x: 0.0, z: 0.8, yaw: 0.0 },
      { id: "office_chair", x: 1.4, z: 0.8, yaw: -0.3 },
      // Breakroom hero units
      { id: "vending_machine", x: 11.4, z: 3.6, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 11.4, z: 10.0, yaw: -Math.PI / 2 },
      { id: "water_cooler", x: 5.5, z: 10.8, yaw: Math.PI },
      // CEO Corner Office climax landmarks
      { id: "executive_desk", x: 0.0, z: -9.6, yaw: 0.0 },
      { id: "executive_desk", x: -8.2, z: -7.5, yaw: 0.5 },
      { id: "executive_desk", x: 8.2, z: -7.5, yaw: -0.5 },
      { id: "futon_bed", x: 10.2, z: -2.2, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: -10.5, z: -2.4, yaw: Math.PI / 2 },
    ],
    zoneSpawns: [
      // Zone 1: Cubicle Farm (Micro -> Tier 1 -> Tier 2)
      { bounds: [-11.6, 0.8, 2.0, 11.6], items: [
        ["sticky_note", 14], ["penny_coin", 10], ["floppy_disk", 12], ["battery_pack", 8],
        ["mouse_ball", 8], ["stapler", 8], ["coffee_mug", 8], ["rent_bill", 6],
        ["keyboard_90s", 7], ["soda_can", 6], ["cardboard_box", 4], ["crt_monitor", 5],
      ]},
      // Zone 2: Toxic Breakroom (Tier 1 -> Tier 3)
      { bounds: [3.2, 11.2, 2.0, 11.6], items: [
        ["coffee_mug", 6], ["soda_can", 8], ["ramen_cup", 8], ["pizza_box", 7],
        ["microwave", 5], ["office_chair", 5], ["water_cooler", 3], ["textbook", 4],
      ]},
      // Zone 3: CEO Corner Office (Tier 2 -> Tier 4)
      { bounds: [-11.4, 11.4, -11.4, -0.8], items: [
        ["keyboard_90s", 4], ["textbook", 6], ["crt_monitor", 6], ["office_chair", 6],
        ["water_cooler", 4], ["boombox", 4], ["crt_tv", 3], ["nightstand", 4], ["vending_machine", 2],
      ]},
    ],
  },

  {
    id: "mall",
    title: "3. DEAD STRIP MALL '99",
    shortTitle: "STRIP MALL '99",
    subtitle: "Roll through the Video Aisle -> raid the Neon Arcade & Food Court -> exit into the Parking Lot & roll up a CAR!",
    halfSize: 14.0,
    wallHeight: 5.2,
    startRadius: 0.16, // 32 cm start
    targetDiameter: 2.35,
    sRankDiameter: 2.85,
    durationSec: 120,
    skyColor: 0x1c1828,
    fogColor: 0x201d2e,
    fogNear: 14,
    fogFar: 42,
    baseFloorTex: "mall_floor",
    outerWallTex: "mall_wall",
    spawn: { x: -7.5, z: 7.5 },
    floorPatches: [
      // Food Court linoleum
      { x: 6.8, z: 7.0, w: 14.2, d: 13.8, tex: "kitchen_floor", rx: 5, ry: 5 },
      // Outdoor Parking Lot calm slate asphalt
      { x: 0.0, z: -7.0, w: 27.8, d: 13.8, tex: "office_floor", rx: 8, ry: 4 },
    ],
    interiorWalls: [
      // Video store divider at x = -0.6 with 3.6m doorway at z = 7.0
      { x: -0.6, z: 2.6, w: 0.45, h: 3.4, d: 5.2, tex: "mall_wall" },
      { x: -0.6, z: 11.4, w: 0.45, h: 3.4, d: 5.2, tex: "mall_wall" },
      // Mall sliding exit bulkhead at z = 0.0 with wide 5.6m sliding door opening at x = 0
      { x: -8.4, z: 0.0, w: 11.2, h: 4.0, d: 0.5, tex: "mall_wall" },
      { x: 8.4, z: 0.0, w: 11.2, h: 4.0, d: 0.5, tex: "mall_wall" },
    ],
    posters: [
      { x: -7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_vhs", w: 2.8, h: 2.8 },
      { x: 7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_soda", w: 2.8, h: 2.6 },
      { x: 13.92, y: 2.6, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.8, h: 2.6 },
    ],
    checkpoints: [
      { name: "ARCADE & FOOD COURT", x: 7.0, z: 7.0, radius: 2.8, hint: "Grow to ~72 cm & roll east past the Moving Boxes!" },
      { name: "PARKING LOT EXIT", x: 0.0, z: -5.5, radius: 3.2, hint: "Grow to ~120 cm & crash north into the Parking Lot!" },
      { name: "ROLL UP A 1994 SEDAN!", x: 0.0, z: -10.0, radius: 3.4, hint: "Reach 230 cm+ and devour the 1994 Lease Sedans!" },
    ],
    fixedProps: [
      // Gate 1: Video aisle to Arcade barricade
      { id: "cardboard_box", x: -0.6, z: 5.9, yaw: 0.1 },
      { id: "cardboard_box", x: -0.6, z: 7.0, yaw: -0.1 },
      { id: "cardboard_box", x: -0.6, z: 8.1, yaw: 0.05 },
      // Gate 2: Mall sliding exit barricade
      { id: "boombox", x: -1.8, z: 0.0, yaw: 0.1 },
      { id: "water_cooler", x: 0.0, z: 0.0, yaw: 0.0 },
      { id: "boombox", x: 1.8, z: 0.0, yaw: -0.1 },
      // Arcade cabinet lineup!
      { id: "arcade_cabinet", x: 11.8, z: 3.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 11.8, z: 5.5, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 11.8, z: 7.8, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 11.8, z: 10.1, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 5.0, z: 12.2, yaw: Math.PI },
      { id: "vending_machine", x: 7.8, z: 12.2, yaw: Math.PI },
      // Parking Lot Climax: THREE 1994 Boxy Lease Sedans!
      { id: "retro_sedan", x: 0.0, z: -10.2, yaw: Math.PI / 2 },
      { id: "retro_sedan", x: -8.2, z: -8.6, yaw: 0.4 },
      { id: "retro_sedan", x: 8.2, z: -8.6, yaw: -0.4 },
      { id: "vending_machine", x: -11.5, z: -3.0, yaw: Math.PI / 2 },
      { id: "vending_machine", x: 11.5, z: -3.0, yaw: -Math.PI / 2 },
    ],
    zoneSpawns: [
      // Zone 1: Video Rental Aisle (Micro -> Tier 2)
      { bounds: [-12.6, -1.8, 1.5, 12.6], items: [
        ["arcade_token", 14], ["penny_coin", 10], ["trial_cd", 12], ["floppy_disk", 10],
        ["exposure_buck", 8], ["battery_pack", 8], ["vhs_tape", 12], ["soda_can", 7],
        ["sneaker", 6], ["playdebt_console", 5], ["textbook", 5], ["cardboard_box", 4],
      ]},
      // Zone 2: Arcade & Food Court (Tier 1 -> Tier 4)
      { bounds: [1.0, 10.6, 1.5, 11.2], items: [
        ["arcade_token", 8], ["soda_can", 8], ["ramen_cup", 8], ["pizza_box", 8],
        ["microwave", 4], ["boombox", 5], ["office_chair", 5], ["crt_tv", 4], ["arcade_cabinet", 2],
      ]},
      // Zone 3: Parking Lot (Tier 3 -> Tier 5)
      { bounds: [-12.2, 12.2, -12.0, -1.8], items: [
        ["cardboard_box", 6], ["pizza_box", 5], ["boombox", 4], ["water_cooler", 4],
        ["crt_tv", 4], ["nightstand", 4], ["futon_bed", 3], ["arcade_cabinet", 3], ["executive_desk", 2],
      ]},
    ],
  },
];
