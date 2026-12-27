/**
 * Shared Prop Catalog (32 low-poly .glb props across 6 scale tiers),
 * Architectural Furniture Catalog (6 set-piece .glb models), and
 * 3 multi-zone, lived-in Maps with room furniture, ramps, patrolling hazards,
 * hand-authored clutter vignettes, and size-gated barricades.
 */

export const PROP_CATALOG = {
  // --- TIER 0: Micro junk (pickable immediately at 18–20 cm start!) ---
  penny_coin: {
    name: "Min-Wage Penny", tier: 0, model: "./assets/models/penny_coin.glb", texture: "./assets/textures/prop_penny.png",
    itemSize: 0.08, colliderRadius: 0.045, yOffset: 0.008, growthVolume: 0.00011, emissive: 0.05,
    quips: ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
  },
  arcade_token: {
    name: "Non-Refundable Token", tier: 0, model: "./assets/models/arcade_token.glb", texture: "./assets/textures/prop_arcade_token.png",
    itemSize: 0.09, colliderRadius: 0.05, yOffset: 0.009, growthVolume: 0.00013, emissive: 0.08,
    quips: ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
  },
  battery_pack: {
    name: "Overpriced AA Battery", tier: 0, model: "./assets/models/battery_pack.glb", texture: "./assets/textures/prop_battery.png",
    itemSize: 0.10, colliderRadius: 0.045, yOffset: 0.045, growthVolume: 0.00015, emissive: 0.0,
    quips: ["Batteries NOT included (sold for $14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
  },
  sticky_note: {
    name: "Passive-Aggressive Note", tier: 0, model: "./assets/models/sticky_note.glb", texture: "./assets/textures/prop_sticky_note.png",
    itemSize: 0.11, colliderRadius: 0.06, yOffset: 0.008, growthVolume: 0.00018, emissive: 0.04,
    quips: ["'Per my last email...' (1997)", "'Please tidy up!' — Management", "Urgent! (Not actually urgent.)"],
  },
  floppy_disk: {
    name: "3.5\" Floppy Disk", tier: 0, model: "./assets/models/floppy_disk.glb", texture: "./assets/textures/prop_floppy.png",
    itemSize: 0.13, colliderRadius: 0.065, yOffset: 0.012, growthVolume: 0.00024, emissive: 0.0,
    quips: ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
  },

  // --- TIER 1: Small desktop & snack trinkets (unlocks ~18–32 cm) ---
  exposure_buck: {
    name: "$0 Exposure Buck", tier: 1, model: "./assets/models/exposure_buck.glb", texture: "./assets/textures/prop_exposure_buck.png",
    itemSize: 0.16, colliderRadius: 0.075, yOffset: 0.008, growthVolume: 0.00036, emissive: 0.0,
    quips: ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
  },
  trial_cd: {
    name: "1000-Hr Free Trial CD", tier: 1, model: "./assets/models/trial_cd.glb", texture: "./assets/textures/prop_trial_cd.png",
    itemSize: 0.17, colliderRadius: 0.072, yOffset: 0.008, growthVolume: 0.00042, emissive: 0.1,
    quips: ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
  },
  mouse_ball: {
    name: "Crusty Ball Mouse", tier: 1, model: "./assets/models/mouse_ball.glb", texture: "./assets/textures/prop_mouse_ball.png",
    itemSize: 0.18, colliderRadius: 0.075, yOffset: 0.023, growthVolume: 0.00050, emissive: 0.0,
    quips: ["Rubber ball full of 90s lint!", "IT ticket #4902: 'Still pending.'", "Two buttons, zero ergonomics."],
  },
  coffee_mug: {
    name: "#1 Expendable Mug", tier: 1, model: "./assets/models/coffee_mug.glb", texture: "./assets/textures/prop_coffee_mug.png",
    itemSize: 0.19, colliderRadius: 0.065, yOffset: 0.063, growthVolume: 0.00060, emissive: 0.0,
    quips: ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
  },
  stapler: {
    name: "Red Office Stapler", tier: 1, model: "./assets/models/stapler.glb", texture: "./assets/textures/prop_stapler.png",
    itemSize: 0.21, colliderRadius: 0.085, yOffset: 0.035, growthVolume: 0.00072, emissive: 0.04,
    quips: ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
  },
  soda_can: {
    name: "Hustle Fizz Can", tier: 1, model: "./assets/models/soda_can.glb", texture: "./assets/textures/prop_soda_can_90s.png",
    itemSize: 0.23, colliderRadius: 0.06, yOffset: 0.083, growthVolume: 0.00090, emissive: 0.06,
    quips: ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
  },
  ramen_cup: {
    name: "3AM Instant Ramen", tier: 1, model: "./assets/models/ramen_cup.glb", texture: "./assets/textures/prop_ramen_cup.png",
    itemSize: 0.24, colliderRadius: 0.08, yOffset: 0.08, growthVolume: 0.00105, emissive: 0.0,
    quips: ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
  },
  rent_bill: {
    name: "FINAL NOTICE Bill", tier: 1, model: "./assets/models/rent_bill.glb", texture: "./assets/textures/prop_final_notice_90s.png",
    itemSize: 0.27, colliderRadius: 0.13, yOffset: 0.010, growthVolume: 0.00130, emissive: 0.0,
    quips: ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
  },
  vhs_tape: {
    name: "Hustle Seminar VHS", tier: 1, model: "./assets/models/vhs_tape.glb", texture: "./assets/textures/prop_vhs_sleeve_90s.png",
    itemSize: 0.28, colliderRadius: 0.12, yOffset: 0.020, growthVolume: 0.00145, emissive: 0.0,
    quips: ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
  },

  // --- TIER 2: Mid-small clutter & Gate 1 boxes (unlocks ~38–68 cm) ---
  sneaker: {
    name: "Limited-Drop Sneaker", tier: 2, model: "./assets/models/sneaker.glb", texture: "./assets/textures/prop_sneaker_90s.png",
    itemSize: 0.34, colliderRadius: 0.14, yOffset: 0.075, growthVolume: 0.0024, emissive: 0.0,
    quips: ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
  },
  textbook: {
    name: "$399 Textbook Ed.14", tier: 2, model: "./assets/models/textbook.glb", texture: "./assets/textures/prop_textbook_cover.png",
    itemSize: 0.38, colliderRadius: 0.17, yOffset: 0.043, growthVolume: 0.0032, emissive: 0.0,
    quips: ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
  },
  keyboard_90s: {
    name: "Beige Mech Keyboard", tier: 2, model: "./assets/models/keyboard_90s.glb", texture: "./assets/textures/prop_keyboard.png",
    itemSize: 0.44, colliderRadius: 0.18, yOffset: 0.023, growthVolume: 0.0046, emissive: 0.0,
    quips: ["CLACK CLACK CLACK (85 decibels).", "Slightly yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
  },
  playdebt_console: {
    name: "PlayDebt 1 Console", tier: 2, model: "./assets/models/playdebt_console.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.46, colliderRadius: 0.18, yOffset: 0.043, growthVolume: 0.0052, emissive: 0.0,
    quips: ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
  },
  pizza_box: {
    name: "Corporate Pizza Box", tier: 2, model: "./assets/models/pizza_box.glb", texture: "./assets/textures/prop_pizza_box_90s.png",
    itemSize: 0.54, colliderRadius: 0.24, yOffset: 0.038, growthVolume: 0.0076, emissive: 0.0,
    quips: ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
  },
  cardboard_box: {
    name: "Eviction Moving Box", tier: 2, model: "./assets/models/cardboard_box.glb", texture: "./assets/textures/prop_cardboard_box.png",
    itemSize: 0.60, colliderRadius: 0.26, yOffset: 0.22, growthVolume: 0.0108, emissive: 0.0,
    quips: ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
  },

  // --- TIER 3: Appliances, chairs & Gate 2 blockers (unlocks ~75–132 cm) ---
  crt_monitor: {
    name: "Beige Office Monitor", tier: 3, model: "./assets/models/crt_monitor.glb", texture: "./assets/textures/prop_crt_monitor.png",
    itemSize: 0.66, colliderRadius: 0.25, yOffset: 0.23, growthVolume: 0.0145, emissive: 0.12,
    quips: ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
  },
  microwave: {
    name: "Breakroom Microwave", tier: 3, model: "./assets/models/microwave.glb", texture: "./assets/textures/prop_microwave.png",
    itemSize: 0.72, colliderRadius: 0.28, yOffset: 0.18, growthVolume: 0.0185, emissive: 0.05,
    quips: ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
  },
  boombox: {
    name: "90s Ghettoblaster", tier: 3, model: "./assets/models/boombox.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.76, colliderRadius: 0.26, yOffset: 0.15, growthVolume: 0.0225, emissive: 0.0,
    quips: ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
  },
  office_chair: {
    name: "Squeaky Swivel Chair", tier: 3, model: "./assets/models/office_chair.glb", texture: "./assets/textures/prop_office_chair.png",
    itemSize: 0.86, colliderRadius: 0.32, yOffset: 0.47, growthVolume: 0.032, emissive: 0.0,
    quips: ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
  },
  water_cooler: {
    name: "Gossip Water Cooler", tier: 3, model: "./assets/models/water_cooler.glb", texture: "./assets/textures/prop_water_cooler.png",
    itemSize: 0.94, colliderRadius: 0.25, yOffset: 0.59, growthVolume: 0.042, emissive: 0.04,
    quips: ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
  },
  crt_tv: {
    name: "Infomercial CRT TV", tier: 3, model: "./assets/models/crt_tv.glb", texture: "./assets/textures/prop_crt_screen_90s.png",
    itemSize: 1.08, colliderRadius: 0.42, yOffset: 0.36, growthVolume: 0.068, emissive: 0.28,
    quips: ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
  },
  nightstand: {
    name: "Particleboard Stand", tier: 3, model: "./assets/models/nightstand.glb", texture: "./assets/textures/prop_wood_veneer.png",
    itemSize: 1.16, colliderRadius: 0.40, yOffset: 0.39, growthVolume: 0.085, emissive: 0.0,
    quips: ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
  },

  // --- TIER 4: Big furniture & commercial units (unlocks ~161–193 cm) ---
  arcade_cabinet: {
    name: "Quarter-Eater Cabinet", tier: 4, model: "./assets/models/arcade_cabinet.glb", texture: "./assets/textures/prop_arcade_cabinet.png",
    itemSize: 1.42, colliderRadius: 0.46, yOffset: 0.91, growthVolume: 0.145, emissive: 0.22,
    quips: ["INSERT 4 MORE QUARTERS TO CONTINUE!", "Sticky joystick included free.", "High score owned by 'ASS'."],
  },
  vending_machine: {
    name: "$4.50 Vending Machine", tier: 4, model: "./assets/models/vending_machine.glb", texture: "./assets/textures/prop_vending_machine.png",
    itemSize: 1.58, colliderRadius: 0.54, yOffset: 1.01, growthVolume: 0.195, emissive: 0.12,
    quips: ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
  },
  futon_bed: {
    name: "$2,400/mo Futon", tier: 4, model: "./assets/models/futon_bed.glb", texture: "./assets/textures/prop_futon_plaid_90s.png",
    itemSize: 1.70, colliderRadius: 0.72, yOffset: 0.48, growthVolume: 0.250, emissive: 0.0,
    quips: ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
  },

  // --- TIER 5: Macro climax landmarks (unlocks ~218–262 cm!) ---
  executive_desk: {
    name: "CEO Mahogany Desk", tier: 5, model: "./assets/models/executive_desk.glb", texture: "./assets/textures/prop_executive_desk.png",
    itemSize: 1.92, colliderRadius: 0.80, yOffset: 0.44, growthVolume: 0.340, emissive: 0.0,
    quips: ["Golden parachute sold separately!", "Signed 400 layoffs on this leather.", "YOU ARE THE BOARD NOW!"],
  },
  retro_sedan: {
    name: "1994 Lease Sedan", tier: 5, model: "./assets/models/retro_sedan.glb", texture: "./assets/textures/prop_retro_sedan.png",
    itemSize: 2.30, colliderRadius: 1.15, yOffset: 0.65, growthVolume: 0.520, emissive: 0.05,
    quips: ["18.9% APR over 84 easy months!", "Check Engine light is a lifestyle.", "YOU JUST ROLLED UP A WHOLE CAR!"],
  },
};

/**
 * Architectural Furniture Set-Pieces (solid room fixtures that can support
 * tabletop clutter and even be rolled up once the Katamari towers over them!).
 */
export const FURNITURE_CATALOG = {
  study_desk: {
    name: "Particleboard Study Desk",
    model: "./assets/models/study_desk.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.60, h: 0.76, d: 0.84,
    climbable: true,
    rollableSize: 1.75,
    growthVolume: 0.22,
    quips: ["Home office tax deduction absorbed!", "Stained by 400 late-night mugs."],
  },
  coffee_table: {
    name: "90s Laminate Coffee Table",
    model: "./assets/models/coffee_table.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.40, h: 0.42, d: 0.82,
    climbable: true,
    rollableSize: 1.45,
    growthVolume: 0.14,
    quips: ["Shin-bruiser neutralized!", "Ring-stained thrift-store classic."],
  },
  kitchen_counter: {
    name: "Formica Kitchen Counter",
    model: "./assets/models/kitchen_counter.glb",
    texture: "./assets/textures/prop_counter_top.png",
    w: 2.40, h: 0.86, d: 0.86,
    climbable: true,
    rollableSize: 2.40,
    growthVolume: 0.42,
    quips: ["Landlord deducted $8,000 for this!", "Entire kitchenette liquidated!"],
  },
  vhs_shelf: {
    name: "Blockbuster VHS Rack",
    model: "./assets/models/vhs_shelf.glb",
    texture: "./assets/textures/prop_vhs_rack.png",
    w: 2.60, h: 1.52, d: 0.52,
    climbable: false,
    rollableSize: 2.25,
    growthVolume: 0.36,
    quips: ["Entire New Releases aisle acquired!", "Late fees forgiven by force!"],
  },
  dining_table: {
    name: "Food Court Pedestal Table",
    model: "./assets/models/dining_table.glb",
    texture: "./assets/textures/prop_counter_top.png",
    w: 1.26, h: 0.72, d: 1.26,
    climbable: true,
    rollableSize: 1.65,
    growthVolume: 0.18,
    quips: ["Sticky with 1998 Orange Julius!", "Food court seating eliminated!"],
  },
  ramp_wedge: {
    name: "Cardboard Ramp Wedge",
    model: "./assets/models/ramp_wedge.glb",
    texture: "./assets/textures/prop_ramp_cardboard.png",
    w: 1.10, h: 0.42, d: 1.40,
    climbable: false,
  },
};

/**
 * 3 distinct, multi-zone maps with lived-in furniture layouts, sloped ramps
 * climbing onto loot-covered tabletops, patrolling hazards, hand-authored
 * clutter vignettes, and size-gated barricades.
 */
export const MAPS = [
  // =========================================================================
  // MAP 1: STUDIO APARTMENT '95
  // =========================================================================
  {
    id: "studio",
    title: "1. STUDIO APARTMENT '95",
    shortTitle: "STUDIO '95",
    subtitle: "Climb the cardboard ramp onto the cluttered Study Coffee Table -> bust the Moving Boxes into the Kitchenette -> dodge the Landlord Robo-Vac & devour the Futons!",
    halfSize: 12.0,
    wallHeight: 4.8,
    startRadius: 0.09, // 18 cm tiny start!
    targetDiameter: 1.95,
    sRankDiameter: 2.45,
    durationSec: 115,
    skyColor: 0x221d2e,
    fogColor: 0x262234,
    fogNear: 12,
    fogFar: 36,
    baseFloorTex: "carpet",
    outerWallTex: "wallpaper",
    spawn: { x: -6.0, z: 8.6 },
    floorPatches: [
      { x: 6.0, z: 6.0, w: 11.9, d: 11.9, tex: "kitchen_floor", rx: 4, ry: 4 },
    ],
    interiorWalls: [
      // Divider between Zone 1 (Study Nook) & Zone 2 (Kitchenette) with 3.4m doorway at z = 4.3..7.7
      { x: 0.0, z: 2.15, w: 0.45, h: 3.4, d: 4.3, tex: "wallpaper" },
      { x: 0.0, z: 9.85, w: 0.45, h: 3.4, d: 4.3, tex: "wallpaper" },
      // Divider between South rooms (z > 0) & Zone 3 (Living Alcove z < 0) with 4.4m arch at x = -2.2..2.2
      { x: -7.1, z: 0.0, w: 9.8, h: 3.6, d: 0.45, tex: "wallpaper" },
      { x: 7.1, z: 0.0, w: 9.8, h: 3.6, d: 0.45, tex: "wallpaper" },
    ],
    furniture: [
      // Zone 1: Study Nook
      { type: "coffee_table", x: -6.0, z: 4.8, yaw: 0 },
      { type: "study_desk", x: -11.40, z: 6.2, yaw: Math.PI / 2 },
      { type: "study_desk", x: -3.6, z: 0.85, yaw: 0 },
      // Zone 2: Kitchenette
      { type: "kitchen_counter", x: 11.40, z: 3.4, yaw: -Math.PI / 2 },
      { type: "kitchen_counter", x: 11.40, z: 8.6, yaw: -Math.PI / 2 },
      { type: "dining_table", x: 6.0, z: 9.2, yaw: 0 },
      { type: "coffee_table", x: 5.6, z: 3.2, yaw: 0 },
      // Zone 3: Living Alcove
      { type: "coffee_table", x: 0.0, z: -6.4, yaw: 0 },
      { type: "study_desk", x: -9.8, z: -1.4, yaw: 0 },
    ],
    ramps: [
      // Ramp 1: Study rug -> Study Coffee Table (right ahead of spawn!)
      { x: -6.0, z: 5.91, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // Ramp 2: Kitchenette floor -> Kitchenette Low Island Coffee Table
      { x: 5.6, z: 4.31, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // Ramp 3: Living Alcove floor -> Living Room Coffee Table
      { x: 0.0, z: -5.29, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
    ],
    hazards: [
      {
        name: "Landlord Robo-Vac",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -4.2, z: -3.2 },
          { x: 4.2, z: -3.2 },
          { x: 4.2, z: -8.6 },
          { x: -4.2, z: -8.6 },
        ],
        speed: 2.3,
        colliderRadius: 0.34,
        rollableSize: 1.10,
        growthVolume: 0.08,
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
      { name: "KITCHENETTE GATE", x: 5.2, z: 6.0, radius: 2.4, hint: "Climb the Coffee Table ramp & grow to ~69 cm to bust the Moving Boxes!" },
      { name: "LIVING ALCOVE", x: 0.0, z: -3.2, radius: 2.6, hint: "Grow to ~87 cm & smash north into the Living Alcove!" },
      { name: "FUTON LIQUIDATION", x: -8.2, z: -8.4, radius: 2.8, hint: "Dodge (or roll up!) the Landlord Robo-Vac & devour the $2,400/mo Futon!" },
    ],
    fixedProps: [
      // --- Gate 1: Moving Box Barricade across Kitchenette doorway (x = 0, z = 4.3..7.7) ---
      { id: "cardboard_box", x: 0.0, z: 4.75, yaw: 0.08 },
      { id: "cardboard_box", x: 0.0, z: 5.58, yaw: -0.06 },
      { id: "cardboard_box", x: 0.0, z: 6.42, yaw: 0.11 },
      { id: "cardboard_box", x: 0.0, z: 7.25, yaw: -0.09 },

      // --- Gate 2: Living Alcove Archway Barricade (z = 0, x = -2.2..2.2) ---
      { id: "microwave", x: -1.55, z: 0.0, yaw: 0.05 },
      { id: "boombox", x: -0.52, z: 0.0, yaw: -0.08 },
      { id: "boombox", x: 0.52, z: 0.0, yaw: 0.12 },
      { id: "microwave", x: 1.55, z: 0.0, yaw: -0.06 },

      // --- Zone 1 Vignette A: Study Coffee Table TOP (surfaceY: 0.42, reached via Ramp 1!) ---
      { id: "penny_coin", x: -6.36, z: 5.04, yaw: 0.2, surfaceY: 0.42 },
      { id: "sticky_note", x: -6.10, z: 5.02, yaw: -0.15, surfaceY: 0.42 },
      { id: "floppy_disk", x: -5.82, z: 5.02, yaw: 0.3, surfaceY: 0.42 },
      { id: "exposure_buck", x: -5.54, z: 5.00, yaw: -0.2, surfaceY: 0.42 },
      { id: "soda_can", x: -6.42, z: 4.62, yaw: 0.1, surfaceY: 0.42 },
      { id: "coffee_mug", x: -5.56, z: 4.62, yaw: -0.4, surfaceY: 0.42 },
      { id: "playdebt_console", x: -6.00, z: 4.66, yaw: 0.04, surfaceY: 0.42 },

      // --- Zone 1 Vignette B: Ramp-lead trail & Coffee Table Floor Clutter ---
      { id: "penny_coin", x: -6.00, z: 7.50, yaw: 0.0 },
      { id: "battery_pack", x: -6.22, z: 7.15, yaw: 0.4 },
      { id: "sticky_note", x: -5.78, z: 7.15, yaw: -0.3 },
      { id: "floppy_disk", x: -6.00, z: 6.80, yaw: 0.15 },
      { id: "pizza_box", x: -4.25, z: 4.80, yaw: 0.18 },
      { id: "pizza_box", x: -4.25, z: 5.65, yaw: -0.22 },
      { id: "sneaker", x: -7.55, z: 5.15, yaw: 0.25 },
      { id: "sneaker", x: -7.55, z: 4.45, yaw: -0.15 },
      { id: "textbook", x: -7.60, z: 3.45, yaw: 0.1 },
      { id: "textbook", x: -7.05, z: 3.30, yaw: -0.3 },
      { id: "vhs_tape", x: -4.75, z: 3.70, yaw: 0.1 },
      { id: "vhs_tape", x: -4.40, z: 3.75, yaw: -0.12 },
      { id: "vhs_tape", x: -4.05, z: 3.70, yaw: 0.2 },
      { id: "ramen_cup", x: -4.65, z: 6.50, yaw: 0.0 },
      { id: "soda_can", x: -4.35, z: 6.72, yaw: 0.5 },
      { id: "playdebt_console", x: -8.35, z: 7.45, yaw: 0.3 },
      { id: "keyboard_90s", x: -8.40, z: 8.35, yaw: -0.1 },
      { id: "pizza_box", x: -8.35, z: 9.45, yaw: 0.25 },
      { id: "textbook", x: -3.40, z: 8.60, yaw: 0.4 },
      { id: "sneaker", x: -2.85, z: 9.40, yaw: -0.3 },
      { id: "keyboard_90s", x: -2.40, z: 3.60, yaw: 0.15 },

      // --- Zone 1 Vignette C: West Study Desk TOP (surfaceY: 0.76) + Chair ---
      { id: "crt_monitor", x: -11.60, z: 6.20, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -11.14, z: 6.20, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "mouse_ball", x: -11.16, z: 6.68, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -11.20, z: 5.65, yaw: 0.4, surfaceY: 0.76 },
      { id: "sticky_note", x: -11.54, z: 5.65, yaw: 0.2, surfaceY: 0.76 },
      { id: "stapler", x: -11.52, z: 6.72, yaw: 0.1, surfaceY: 0.76 },
      { id: "office_chair", x: -10.10, z: 6.20, yaw: -Math.PI / 2 },

      // --- Zone 1 Vignette D: North Study Desk TOP (surfaceY: 0.76) + Chair ---
      { id: "crt_monitor", x: -3.60, z: 0.65, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -3.60, z: 1.11, yaw: 0, surfaceY: 0.76 },
      { id: "floppy_disk", x: -4.16, z: 0.94, yaw: 0.3, surfaceY: 0.76 },
      { id: "rent_bill", x: -3.04, z: 0.92, yaw: -0.2, surfaceY: 0.76 },
      { id: "office_chair", x: -3.60, z: 2.05, yaw: Math.PI },

      // --- Zone 2 Vignette A: Kitchen Counters TOP (surfaceY: 0.86) ---
      { id: "microwave", x: 11.40, z: 2.85, yaw: -Math.PI / 2, surfaceY: 0.86 },
      { id: "ramen_cup", x: 11.35, z: 3.65, yaw: 0.2, surfaceY: 0.86 },
      { id: "coffee_mug", x: 11.35, z: 4.15, yaw: -0.3, surfaceY: 0.86 },
      { id: "pizza_box", x: 11.40, z: 8.10, yaw: 0.1, surfaceY: 0.86 },
      { id: "soda_can", x: 11.35, z: 8.85, yaw: 0.0, surfaceY: 0.86 },
      { id: "soda_can", x: 11.35, z: 9.25, yaw: 0.4, surfaceY: 0.86 },

      // --- Zone 2 Vignette B: Kitchenette Low Island TOP (surfaceY: 0.42, via Ramp 2!) ---
      { id: "pizza_box", x: 5.30, z: 3.16, yaw: 0.12, surfaceY: 0.42 },
      { id: "ramen_cup", x: 5.86, z: 3.36, yaw: 0.0, surfaceY: 0.42 },
      { id: "soda_can", x: 6.08, z: 3.04, yaw: 0.2, surfaceY: 0.42 },
      { id: "rent_bill", x: 5.68, z: 2.94, yaw: -0.25, surfaceY: 0.42 },

      // --- Zone 2 Vignette C: Breakfast Dining Table TOP (surfaceY: 0.72) + Chairs & Appliances ---
      { id: "pizza_box", x: 6.00, z: 9.20, yaw: 0.15, surfaceY: 0.72 },
      { id: "soda_can", x: 5.60, z: 8.84, yaw: 0.0, surfaceY: 0.72 },
      { id: "coffee_mug", x: 6.38, z: 9.54, yaw: -0.4, surfaceY: 0.72 },
      { id: "office_chair", x: 4.45, z: 9.20, yaw: Math.PI / 2 },
      { id: "office_chair", x: 7.55, z: 9.20, yaw: -Math.PI / 2 },
      { id: "water_cooler", x: 1.85, z: 1.65, yaw: 0.4 },
      { id: "microwave", x: 9.60, z: 6.00, yaw: -Math.PI / 2 },
      { id: "boombox", x: 8.40, z: 1.75, yaw: -0.2 },
      { id: "crt_monitor", x: 2.60, z: 10.20, yaw: 0.6 },
      { id: "arcade_cabinet", x: 10.60, z: 10.80, yaw: -Math.PI / 2 },

      // --- Zone 3 Vignette A: Living Room Coffee Table TOP (surfaceY: 0.42, via Ramp 3!) ---
      { id: "playdebt_console", x: 0.0, z: -6.40, yaw: 0.0, surfaceY: 0.42 },
      { id: "vhs_tape", x: -0.46, z: -6.30, yaw: 0.2, surfaceY: 0.42 },
      { id: "soda_can", x: 0.48, z: -6.26, yaw: 0.0, surfaceY: 0.42 },
      { id: "trial_cd", x: 0.42, z: -6.62, yaw: -0.3, surfaceY: 0.42 },

      // --- Zone 3 Vignette B: NW Gaming Desk TOP (surfaceY: 0.76) ---
      { id: "crt_monitor", x: -9.80, z: -1.60, yaw: 0.0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -9.80, z: -1.14, yaw: 0.0, surfaceY: 0.76 },
      { id: "soda_can", x: -10.35, z: -1.35, yaw: 0.2, surfaceY: 0.76 },

      // --- Zone 3 Vignette C: Entertainment Wall & Climax Furniture ---
      { id: "crt_tv", x: 0.0, z: -10.4, yaw: 0.0 },
      { id: "nightstand", x: -2.6, z: -10.5, yaw: 0.0 },
      { id: "nightstand", x: 2.6, z: -10.5, yaw: 0.0 },
      { id: "futon_bed", x: -8.2, z: -8.4, yaw: 0.0 },
      { id: "futon_bed", x: 8.2, z: -8.4, yaw: 0.0 },
      { id: "crt_tv", x: -10.2, z: -3.4, yaw: Math.PI / 2 },
      { id: "water_cooler", x: -10.4, z: -5.4, yaw: Math.PI / 2 },
      { id: "vending_machine", x: 10.2, z: -3.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 10.2, z: -5.6, yaw: -Math.PI / 2 },
      { id: "nightstand", x: 6.4, z: -1.8, yaw: 0.0 },
    ],
    // Purposeful floor micro-clusters (coins/crumbs/bills around furniture, not random soup!)
    zoneSpawns: [
      // Zone 1: Study Nook micro & small scatter around the rug
      { bounds: [-10.0, -1.2, 2.2, 10.8], items: [
        ["penny_coin", 8], ["battery_pack", 7], ["sticky_note", 7], ["floppy_disk", 7],
        ["exposure_buck", 7], ["trial_cd", 6], ["mouse_ball", 5], ["coffee_mug", 5],
        ["stapler", 4], ["soda_can", 5], ["ramen_cup", 5], ["rent_bill", 5],
        ["vhs_tape", 4], ["sneaker", 2], ["textbook", 2],
      ]},
      // Zone 2: Kitchenette mid-tier crumbs & appliances
      { bounds: [1.4, 9.8, 1.8, 10.8], items: [
        ["soda_can", 5], ["ramen_cup", 5], ["rent_bill", 4], ["pizza_box", 4],
        ["cardboard_box", 4], ["crt_monitor", 3], ["microwave", 2], ["boombox", 2],
      ]},
      // Zone 3: Living Alcove medium-to-large clutter
      { bounds: [-10.2, 9.4, -10.4, -2.0], items: [
        ["vhs_tape", 4], ["pizza_box", 3], ["cardboard_box", 3], ["crt_monitor", 3],
        ["boombox", 3], ["office_chair", 3], ["water_cooler", 2], ["crt_tv", 2], ["nightstand", 2],
      ]},
    ],
  },

  // =========================================================================
  // MAP 2: CUBICLE FARM HELL '97
  // =========================================================================
  {
    id: "office",
    title: "2. CUBICLE FARM HELL '97",
    shortTitle: "CUBICLE '97",
    subtitle: "Weave through 4 L-shaped cubicle bays & dodge the Micromanager Mail Cart -> smash into the Toxic Breakroom -> raid the CEO's Corner Office!",
    halfSize: 13.0,
    wallHeight: 4.8,
    startRadius: 0.09, // 18 cm tiny start!
    targetDiameter: 2.25,
    sRankDiameter: 2.75,
    durationSec: 125,
    skyColor: 0x1d232b,
    fogColor: 0x222933,
    fogNear: 13,
    fogFar: 38,
    baseFloorTex: "office_floor",
    outerWallTex: "cubicle_wall",
    spawn: { x: -6.0, z: 11.2 },
    floorPatches: [
      { x: 7.5, z: 6.9, w: 10.8, d: 12.0, tex: "kitchen_floor", rx: 4, ry: 4 },
      { x: 0.0, z: -6.1, w: 25.8, d: 13.6, tex: "carpet", rx: 6, ry: 3 },
    ],
    interiorWalls: [
      // 4 Structured L-Shaped Cubicle Bays (low 1.65m partitions flanking wide main corridors!)
      // Bay 1 (NW Cubicle) south divider
      { x: -10.5, z: 5.1, w: 4.2, h: 1.65, d: 0.30, tex: "cubicle_wall" },
      // Bay 2 (NE Cubicle) L-shape (west + south wings, 0.05m clean corner seam)
      { x: -3.6, z: 3.05, w: 0.30, h: 1.65, d: 3.70, tex: "cubicle_wall" },
      { x: -1.8, z: 5.1, w: 3.3, h: 1.65, d: 0.30, tex: "cubicle_wall" },
      // Bay 3 (SW Cubicle) north divider
      { x: -10.5, z: 8.8, w: 4.2, h: 1.65, d: 0.30, tex: "cubicle_wall" },
      // Bay 4 (SE Cubicle) L-shape (west + north wings)
      { x: -3.6, z: 10.85, w: 0.30, h: 1.65, d: 3.70, tex: "cubicle_wall" },
      { x: -1.8, z: 8.8, w: 3.3, h: 1.65, d: 0.30, tex: "cubicle_wall" },

      // Breakroom divider at x = 2.0 with 3.4m doorway at z = 5.3..8.7 (starts flush behind z = 0.8 bulkhead)
      { x: 2.0, z: 3.165, w: 0.45, h: 3.2, d: 4.27, tex: "cubicle_wall" },
      { x: 2.0, z: 10.85, w: 0.45, h: 3.2, d: 4.3, tex: "cubicle_wall" },

      // CEO Suite bulkhead at z = 0.8 with 4.08m double-door entrance at x = -2.3..1.78
      { x: -7.65, z: 0.8, w: 10.7, h: 3.8, d: 0.45, tex: "cubicle_wall" },
      { x: 7.39, z: 0.8, w: 11.22, h: 3.8, d: 0.45, tex: "cubicle_wall" },
    ],
    furniture: [
      // Zone 1: 4 Cubicle Study Desks + Reception Coffee Table
      { type: "study_desk", x: -11.6, z: 2.6, yaw: 0 },
      { type: "study_desk", x: -2.0, z: 2.0, yaw: 0 },
      { type: "study_desk", x: -11.6, z: 11.4, yaw: Math.PI },
      { type: "study_desk", x: -2.0, z: 11.8, yaw: Math.PI },
      { type: "coffee_table", x: -5.8, z: 3.0, yaw: 0 },
      // Zone 2: Toxic Breakroom Counter, Dining Tables & Lounge Coffee Table
      { type: "kitchen_counter", x: 7.4, z: 1.65, yaw: 0 },
      { type: "dining_table", x: 5.6, z: 5.0, yaw: 0 },
      { type: "dining_table", x: 5.6, z: 9.4, yaw: 0 },
      { type: "coffee_table", x: 9.2, z: 7.0, yaw: Math.PI / 2 },
      // Zone 3: CEO Corner Office Assistant Desks & Executive Lounge Table
      { type: "coffee_table", x: 0.0, z: -4.4, yaw: 0 },
      { type: "study_desk", x: -9.8, z: -2.2, yaw: 0 },
      { type: "study_desk", x: 9.8, z: -2.2, yaw: 0 },
    ],
    ramps: [
      // Ramp 1: Cubicle vertical aisle -> Reception Coffee Table
      { x: -5.8, z: 4.11, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
      // Ramp 2: Breakroom floor -> Breakroom Lounge Coffee Table
      { x: 8.09, z: 7.0, w: 1.40, d: 1.10, lowY: 0.0, highY: 0.42, dir: "+x" },
      // Ramp 3: CEO Suite entrance -> Executive Lounge Coffee Table
      { x: 0.0, z: -3.29, w: 1.10, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z" },
    ],
    hazards: [
      {
        name: "Micromanager Mail Cart",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -10.8, z: 6.2 },
          { x: -0.6, z: 6.2 },
          { x: -0.6, z: 7.6 },
          { x: -10.8, z: 7.6 },
        ],
        speed: 2.6,
        colliderRadius: 0.34,
        rollableSize: 1.10,
        growthVolume: 0.08,
        quip: "WHERE ARE YOUR TPS REPORTS?!",
      },
    ],
    posters: [
      { x: -6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_vhs", w: 2.5, h: 2.6 },
      { x: 6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_rent", w: 2.4, h: 2.5 },
      { x: 12.92, y: 2.4, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.4, h: 2.4 },
    ],
    checkpoints: [
      { name: "TOXIC BREAKROOM", x: 6.6, z: 7.0, radius: 2.6, hint: "Clear the 4 cubicle bays & grow to ~69 cm to bust the Archive Boxes!" },
      { name: "CEO CORNER OFFICE", x: 0.0, z: -5.6, radius: 2.8, hint: "Grow to ~107 cm & roll north past the Swivel Chairs & Coolers!" },
      { name: "EXECUTIVE DESK RAID", x: 0.0, z: -9.8, radius: 3.0, hint: "Reach 219 cm+ to absorb the CEO Mahogany Desk!" },
    ],
    fixedProps: [
      // --- Gate 1: Breakroom Doorway Archive Boxes (x = 2.0, z = 5.3..8.7) ---
      { id: "cardboard_box", x: 2.0, z: 5.75, yaw: 0.06 },
      { id: "cardboard_box", x: 2.0, z: 6.58, yaw: -0.09 },
      { id: "cardboard_box", x: 2.0, z: 7.42, yaw: 0.11 },
      { id: "cardboard_box", x: 2.0, z: 8.25, yaw: -0.05 },

      // --- Gate 2: CEO Office Double-Door Barricade (z = 0.8, x = -2.3..1.78) ---
      { id: "office_chair", x: -1.65, z: 0.8, yaw: 0.2 },
      { id: "water_cooler", x: -0.72, z: 0.8, yaw: 0.0 },
      { id: "water_cooler", x: 0.20, z: 0.8, yaw: 0.1 },
      { id: "office_chair", x: 1.12, z: 0.8, yaw: -0.25 },

      // --- Zone 1 Vignette A: Reception Coffee Table TOP (surfaceY: 0.42, via Ramp 1!) ---
      { id: "sticky_note", x: -6.18, z: 3.22, yaw: 0.15, surfaceY: 0.42 },
      { id: "floppy_disk", x: -5.82, z: 3.22, yaw: -0.2, surfaceY: 0.42 },
      { id: "penny_coin", x: -5.44, z: 3.22, yaw: 0.1, surfaceY: 0.42 },
      { id: "coffee_mug", x: -6.22, z: 2.82, yaw: 0.4, surfaceY: 0.42 },
      { id: "stapler", x: -5.80, z: 2.80, yaw: 0.05, surfaceY: 0.42 },
      { id: "rent_bill", x: -5.36, z: 2.82, yaw: -0.15, surfaceY: 0.42 },

      // --- Zone 1 Vignette B: 4 Cubicle Desk Workstations (surfaceY: 0.76) + Chairs ---
      // Bay 1 (NW)
      { id: "crt_monitor", x: -11.60, z: 2.40, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -11.60, z: 2.86, yaw: 0, surfaceY: 0.76 },
      { id: "mouse_ball", x: -11.12, z: 2.86, yaw: 0, surfaceY: 0.76 },
      { id: "coffee_mug", x: -12.16, z: 2.74, yaw: 0.3, surfaceY: 0.76 },
      { id: "office_chair", x: -11.60, z: 3.85, yaw: Math.PI },
      // Bay 2 (NE)
      { id: "crt_monitor", x: -2.00, z: 1.80, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -2.00, z: 2.26, yaw: 0, surfaceY: 0.76 },
      { id: "stapler", x: -1.46, z: 2.15, yaw: -0.2, surfaceY: 0.76 },
      { id: "sticky_note", x: -2.54, z: 2.18, yaw: 0.1, surfaceY: 0.76 },
      { id: "office_chair", x: -2.00, z: 3.25, yaw: Math.PI },
      // Bay 3 (SW)
      { id: "crt_monitor", x: -11.60, z: 11.60, yaw: Math.PI, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -11.60, z: 11.14, yaw: Math.PI, surfaceY: 0.76 },
      { id: "mouse_ball", x: -12.08, z: 11.14, yaw: Math.PI, surfaceY: 0.76 },
      { id: "soda_can", x: -11.06, z: 11.24, yaw: 0.0, surfaceY: 0.76 },
      { id: "office_chair", x: -11.60, z: 10.15, yaw: 0 },
      // Bay 4 (SE)
      { id: "crt_monitor", x: -2.00, z: 12.00, yaw: Math.PI, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -2.00, z: 11.54, yaw: Math.PI, surfaceY: 0.76 },
      { id: "coffee_mug", x: -1.44, z: 11.66, yaw: -0.3, surfaceY: 0.76 },
      { id: "floppy_disk", x: -2.52, z: 11.62, yaw: 0.25, surfaceY: 0.76 },
      { id: "office_chair", x: -2.00, z: 10.55, yaw: 0 },

      // --- Zone 1 Vignette C: Cubicle Floor Clutter (Growth Bridge to 69 cm!) ---
      { id: "pizza_box", x: -9.40, z: 3.40, yaw: 0.2 },
      { id: "textbook", x: -8.60, z: 2.40, yaw: -0.3 },
      { id: "keyboard_90s", x: -9.20, z: 10.40, yaw: 0.15 },
      { id: "pizza_box", x: -8.20, z: 11.20, yaw: -0.1 },
      { id: "playdebt_console", x: -4.60, z: 10.80, yaw: 0.4 },
      { id: "sneaker", x: -5.20, z: 9.60, yaw: -0.2 },
      { id: "sneaker", x: -6.80, z: 9.60, yaw: 0.25 },
      { id: "textbook", x: -0.60, z: 2.80, yaw: 0.1 },
      { id: "pizza_box", x: -0.40, z: 10.60, yaw: 0.3 },
      { id: "keyboard_90s", x: -0.50, z: 3.90, yaw: -0.2 },
      { id: "playdebt_console", x: -7.60, z: 1.90, yaw: 0.15 },

      // --- Zone 2 Vignette A: Breakroom Counter TOP (surfaceY: 0.86) ---
      { id: "microwave", x: 6.75, z: 1.65, yaw: 0, surfaceY: 0.86 },
      { id: "microwave", x: 8.05, z: 1.65, yaw: 0, surfaceY: 0.86 },
      { id: "coffee_mug", x: 7.40, z: 1.80, yaw: 0.2, surfaceY: 0.86 },
      { id: "ramen_cup", x: 6.32, z: 1.85, yaw: 0.0, surfaceY: 0.86 },

      // --- Zone 2 Vignette B: Breakroom Dining Tables TOP (surfaceY: 0.72) ---
      { id: "pizza_box", x: 5.60, z: 5.00, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 5.20, z: 4.65, yaw: 0.0, surfaceY: 0.72 },
      { id: "ramen_cup", x: 6.02, z: 5.34, yaw: 0.3, surfaceY: 0.72 },
      { id: "pizza_box", x: 5.60, z: 9.40, yaw: -0.15, surfaceY: 0.72 },
      { id: "coffee_mug", x: 5.22, z: 9.74, yaw: 0.4, surfaceY: 0.72 },
      { id: "soda_can", x: 5.98, z: 9.06, yaw: -0.2, surfaceY: 0.72 },

      // --- Zone 2 Vignette C: Breakroom Lounge Coffee Table TOP (surfaceY: 0.42, via Ramp 2!) ---
      { id: "pizza_box", x: 9.20, z: 7.00, yaw: 0.08, surfaceY: 0.42 },
      { id: "soda_can", x: 9.20, z: 6.46, yaw: 0.0, surfaceY: 0.42 },
      { id: "ramen_cup", x: 9.20, z: 7.52, yaw: 0.2, surfaceY: 0.42 },

      // --- Zone 2 Vignette D: Breakroom Appliances & Chairs ---
      { id: "vending_machine", x: 11.8, z: 4.2, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 11.8, z: 9.8, yaw: -Math.PI / 2 },
      { id: "water_cooler", x: 10.6, z: 1.9, yaw: 0.0 },
      { id: "water_cooler", x: 3.6, z: 11.4, yaw: Math.PI },
      { id: "office_chair", x: 4.2, z: 5.0, yaw: Math.PI / 2 },
      { id: "office_chair", x: 4.2, z: 9.4, yaw: Math.PI / 2 },
      { id: "boombox", x: 9.6, z: 11.4, yaw: -0.3 },

      // --- Zone 3 Vignette A: Executive Lounge Coffee Table TOP (surfaceY: 0.42, via Ramp 3!) ---
      { id: "playdebt_console", x: 0.0, z: -4.40, yaw: 0.0, surfaceY: 0.42 },
      { id: "coffee_mug", x: -0.48, z: -4.32, yaw: 0.3, surfaceY: 0.42 },
      { id: "rent_bill", x: 0.46, z: -4.36, yaw: -0.2, surfaceY: 0.42 },

      // --- Zone 3 Vignette B: Assistant Desks TOP (surfaceY: 0.76) ---
      { id: "crt_monitor", x: -9.80, z: -2.40, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -9.80, z: -1.94, yaw: 0, surfaceY: 0.76 },
      { id: "crt_monitor", x: 9.80, z: -2.40, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: 9.80, z: -1.94, yaw: 0, surfaceY: 0.76 },

      // --- Zone 3 Vignette C: CEO Corner Office Climax Landmarks ---
      { id: "executive_desk", x: 0.0, z: -9.8, yaw: 0.0 },
      { id: "executive_desk", x: -8.0, z: -8.2, yaw: 0.4 },
      { id: "executive_desk", x: 8.0, z: -8.2, yaw: -0.4 },
      { id: "futon_bed", x: 10.6, z: -5.0, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: -10.8, z: -5.2, yaw: Math.PI / 2 },
      { id: "vending_machine", x: -11.4, z: -10.8, yaw: Math.PI / 4 },
      { id: "vending_machine", x: 11.4, z: -10.8, yaw: -Math.PI / 4 },
      { id: "nightstand", x: -4.2, z: -10.8, yaw: 0.0 },
      { id: "nightstand", x: 4.2, z: -10.8, yaw: 0.0 },
      { id: "arcade_cabinet", x: -5.6, z: -2.0, yaw: 0.0 },
      { id: "arcade_cabinet", x: 5.6, z: -2.0, yaw: 0.0 },
    ],
    zoneSpawns: [
      // Zone 1: Cubicle Farm micro & desktop clutter
      { bounds: [-11.8, 1.0, 1.8, 11.8], items: [
        ["sticky_note", 10], ["penny_coin", 8], ["floppy_disk", 8], ["battery_pack", 7],
        ["exposure_buck", 6], ["trial_cd", 6], ["mouse_ball", 6], ["stapler", 6],
        ["coffee_mug", 6], ["soda_can", 5], ["rent_bill", 5], ["vhs_tape", 4], ["textbook", 2],
      ]},
      // Zone 2: Toxic Breakroom snacks & mid appliances
      { bounds: [3.2, 10.6, 2.8, 11.4], items: [
        ["coffee_mug", 5], ["soda_can", 6], ["ramen_cup", 6], ["pizza_box", 5],
        ["cardboard_box", 4], ["crt_monitor", 3], ["microwave", 3], ["office_chair", 3], ["water_cooler", 2],
      ]},
      // Zone 3: CEO Corner Office executive clutter
      { bounds: [-11.2, 11.2, -11.4, -1.2], items: [
        ["textbook", 4], ["crt_monitor", 4], ["boombox", 4], ["office_chair", 4],
        ["water_cooler", 3], ["crt_tv", 3], ["nightstand", 3], ["arcade_cabinet", 2],
      ]},
    ],
  },

  // =========================================================================
  // MAP 3: DEAD STRIP MALL '99
  // =========================================================================
  {
    id: "mall",
    title: "3. DEAD STRIP MALL '99",
    shortTitle: "STRIP MALL '99",
    subtitle: "Sweep the 3 parallel VHS aisles -> evade the Mall Security Bots through the Arcade & Food Court -> roll into the Parking Lot & devour 1994 Lease Sedans!",
    halfSize: 14.0,
    wallHeight: 5.2,
    startRadius: 0.10, // 20 cm start!
    targetDiameter: 2.65,
    sRankDiameter: 3.05,
    durationSec: 135,
    skyColor: 0x1c1828,
    fogColor: 0x201d2e,
    fogNear: 14,
    fogFar: 42,
    baseFloorTex: "mall_floor",
    outerWallTex: "mall_wall",
    spawn: { x: -7.7, z: 11.4 },
    floorPatches: [
      { x: 6.8, z: 7.0, w: 14.2, d: 13.8, tex: "kitchen_floor", rx: 5, ry: 5 },
      { x: 0.0, z: -7.0, w: 27.8, d: 13.8, tex: "office_floor", rx: 8, ry: 4 },
    ],
    interiorWalls: [
      // Video store divider at x = -0.6 with 3.6m doorway at z = 5.2..8.8 (starts flush behind z = 0.0 bulkhead)
      { x: -0.6, z: 2.73, w: 0.45, h: 3.4, d: 4.94, tex: "mall_wall" },
      { x: -0.6, z: 11.4, w: 0.45, h: 3.4, d: 5.2, tex: "mall_wall" },
      // Mall sliding exit bulkhead at z = 0.0 with wide 5.4m sliding door opening from Zone 2 at x = 0.2..5.6
      { x: -6.9, z: 0.0, w: 14.2, h: 4.0, d: 0.5, tex: "mall_wall" },
      { x: 9.8, z: 0.0, w: 8.4, h: 4.0, d: 0.5, tex: "mall_wall" },
    ],
    furniture: [
      // Zone 1: 3 Parallel VHS Rental Aisles (6 racks) + Checkout Counter + Bargain Table
      { type: "vhs_shelf", x: -10.2, z: 2.4, yaw: 0 },
      { type: "vhs_shelf", x: -5.2, z: 2.4, yaw: 0 },
      { type: "vhs_shelf", x: -10.2, z: 5.6, yaw: 0 },
      { type: "vhs_shelf", x: -5.2, z: 5.6, yaw: 0 },
      { type: "vhs_shelf", x: -10.2, z: 8.8, yaw: 0 },
      { type: "vhs_shelf", x: -5.2, z: 8.8, yaw: 0 },
      { type: "kitchen_counter", x: -10.8, z: 12.2, yaw: 0 },
      { type: "coffee_table", x: -4.8, z: 11.4, yaw: 0 },

      // Zone 2: Food Court 2x2 Dining Tables + Food Counter + Arcade Prize Table
      { type: "dining_table", x: 3.2, z: 4.4, yaw: 0 },
      { type: "dining_table", x: 7.4, z: 4.4, yaw: 0 },
      { type: "dining_table", x: 3.2, z: 9.2, yaw: 0 },
      { type: "dining_table", x: 7.4, z: 9.2, yaw: 0 },
      { type: "kitchen_counter", x: 4.0, z: 12.8, yaw: Math.PI },
      { type: "coffee_table", x: 9.8, z: 6.8, yaw: Math.PI / 2 },

      // Zone 3: Outdoor Sidewalk Bench Table
      { type: "coffee_table", x: -6.4, z: -2.0, yaw: 0 },
    ],
    ramps: [
      // Ramp 1: Video Store floor -> New Release Bargain Table (flush 0.82m edge!)
      { x: -6.20, z: 11.4, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x" },
      // Ramp 2: Food Court -> Arcade Prize Table
      { x: 8.69, z: 6.8, w: 1.40, d: 1.10, lowY: 0.0, highY: 0.42, dir: "+x" },
      // Ramp 3: Mall Exterior Sidewalk -> Curb Bench Table (flush 0.82m edge!)
      { x: -5.00, z: -2.0, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "-x" },
    ],
    hazards: [
      {
        name: "Mall Security Bot (Food Court)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: 1.2, z: 2.2 },
          { x: 5.3, z: 2.2 },
          { x: 5.3, z: 11.2 },
          { x: 1.2, z: 11.2 },
        ],
        speed: 2.7,
        colliderRadius: 0.34,
        rollableSize: 1.10,
        growthVolume: 0.08,
        quip: "NO LOITERING WITHOUT PURCHASING!",
      },
      {
        name: "Mall Security Bot (Parking Exit)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -7.0, z: -3.8 },
          { x: 7.0, z: -3.8 },
          { x: 7.0, z: -7.0 },
          { x: -7.0, z: -7.0 },
        ],
        speed: 2.9,
        colliderRadius: 0.34,
        rollableSize: 1.10,
        growthVolume: 0.08,
        quip: "UNAUTHORIZED CART REMOVAL DETECTED!",
      },
    ],
    posters: [
      { x: -7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_vhs", w: 2.8, h: 2.8 },
      { x: 7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_soda", w: 2.8, h: 2.6 },
      { x: 13.92, y: 2.6, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.8, h: 2.6 },
    ],
    checkpoints: [
      { name: "ARCADE & FOOD COURT", x: 5.3, z: 6.8, radius: 2.8, hint: "Sweep the VHS aisles & grow to ~69 cm to bust the Moving Boxes!" },
      { name: "PARKING LOT EXIT", x: 2.9, z: -3.8, radius: 3.0, hint: "Grow to ~107 cm & crash north through the Mall Exit!" },
      { name: "ROLL UP A 1994 SEDAN!", x: 0.0, z: -10.5, radius: 3.4, hint: "Reach 262 cm+ and devour the parked 1994 Lease Sedans!" },
    ],
    fixedProps: [
      // --- Gate 1: Video Store to Arcade Doorway (x = -0.6, z = 5.2..8.8) ---
      { id: "cardboard_box", x: -0.6, z: 5.65, yaw: 0.08 },
      { id: "cardboard_box", x: -0.6, z: 6.55, yaw: -0.09 },
      { id: "cardboard_box", x: -0.6, z: 7.45, yaw: 0.11 },
      { id: "cardboard_box", x: -0.6, z: 8.35, yaw: -0.06 },

      // --- Gate 2: Mall Sliding Exit Barricade (z = 0.0, x = 0.2..5.6) ---
      { id: "boombox", x: 0.90, z: 0.0, yaw: 0.1 },
      { id: "water_cooler", x: 2.25, z: 0.0, yaw: 0.0 },
      { id: "water_cooler", x: 3.55, z: 0.0, yaw: 0.05 },
      { id: "boombox", x: 4.90, z: 0.0, yaw: -0.1 },

      // --- Zone 1 Vignette A: Bargain Bin Table TOP (surfaceY: 0.42, via Ramp 1!) ---
      { id: "arcade_token", x: -5.22, z: 11.40, yaw: 0.1, surfaceY: 0.42 },
      { id: "trial_cd", x: -4.94, z: 11.60, yaw: -0.2, surfaceY: 0.42 },
      { id: "vhs_tape", x: -4.94, z: 11.20, yaw: 0.15, surfaceY: 0.42 },
      { id: "playdebt_console", x: -4.46, z: 11.40, yaw: 0.05, surfaceY: 0.42 },

      // --- Zone 1 Vignette B: Video Rental Checkout Counter TOP (surfaceY: 0.86) ---
      { id: "crt_monitor", x: -11.40, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "keyboard_90s", x: -10.80, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "vhs_tape", x: -10.10, z: 12.15, yaw: 0.2, surfaceY: 0.86 },
      { id: "stapler", x: -10.10, z: 12.45, yaw: -0.1, surfaceY: 0.86 },

      // --- Zone 1 Vignette C: Neatly Stacked VHS Tapes & Promo Clutter along the 3 Aisles ---
      { id: "vhs_tape", x: -10.8, z: 3.3, yaw: 0.05 },
      { id: "vhs_tape", x: -10.2, z: 3.3, yaw: -0.08 },
      { id: "vhs_tape", x: -9.6, z: 3.3, yaw: 0.1 },
      { id: "vhs_tape", x: -5.8, z: 3.3, yaw: -0.05 },
      { id: "vhs_tape", x: -5.2, z: 3.3, yaw: 0.12 },
      { id: "vhs_tape", x: -4.6, z: 3.3, yaw: -0.1 },
      { id: "vhs_tape", x: -10.8, z: 6.5, yaw: 0.1 },
      { id: "vhs_tape", x: -10.2, z: 6.5, yaw: -0.06 },
      { id: "vhs_tape", x: -5.8, z: 6.5, yaw: 0.08 },
      { id: "vhs_tape", x: -5.2, z: 6.5, yaw: -0.1 },
      { id: "playdebt_console", x: -7.7, z: 7.2, yaw: 0.2 },
      { id: "playdebt_console", x: -7.7, z: 4.0, yaw: -0.15 },
      { id: "pizza_box", x: -2.4, z: 3.8, yaw: 0.15 },
      { id: "pizza_box", x: -2.4, z: 10.4, yaw: -0.2 },
      { id: "keyboard_90s", x: -2.4, z: 7.0, yaw: 0.1 },
      { id: "sneaker", x: -12.4, z: 4.0, yaw: 0.25 },
      { id: "sneaker", x: -12.4, z: 7.2, yaw: -0.2 },
      { id: "textbook", x: -12.4, z: 10.2, yaw: 0.1 },
      { id: "pizza_box", x: -7.7, z: 1.1, yaw: 0.0 },

      // --- Zone 2 Vignette A: Food Court 4 Dining Tables TOP (surfaceY: 0.72) ---
      { id: "pizza_box", x: 3.20, z: 4.40, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 2.82, z: 4.06, yaw: 0.0, surfaceY: 0.72 },
      { id: "ramen_cup", x: 7.40, z: 4.40, yaw: 0.2, surfaceY: 0.72 },
      { id: "soda_can", x: 7.78, z: 4.10, yaw: 0.0, surfaceY: 0.72 },
      { id: "pizza_box", x: 3.20, z: 9.20, yaw: -0.12, surfaceY: 0.72 },
      { id: "coffee_mug", x: 3.58, z: 9.52, yaw: 0.4, surfaceY: 0.72 },
      { id: "ramen_cup", x: 7.40, z: 9.20, yaw: -0.1, surfaceY: 0.72 },
      { id: "pizza_box", x: 7.40, z: 8.85, yaw: 0.2, surfaceY: 0.72 },

      // --- Zone 2 Vignette B: Food Counter TOP (surfaceY: 0.86) ---
      { id: "microwave", x: 3.30, z: 12.80, yaw: Math.PI, surfaceY: 0.86 },
      { id: "pizza_box", x: 4.20, z: 12.80, yaw: 0.1, surfaceY: 0.86 },
      { id: "soda_can", x: 4.82, z: 12.75, yaw: 0.0, surfaceY: 0.86 },

      // --- Zone 2 Vignette C: Arcade Prize Table TOP (surfaceY: 0.42, via Ramp 2!) ---
      { id: "arcade_token", x: 9.80, z: 6.32, yaw: 0.0, surfaceY: 0.42 },
      { id: "playdebt_console", x: 9.80, z: 6.80, yaw: Math.PI / 2, surfaceY: 0.42 },
      { id: "boombox", x: 9.80, z: 7.28, yaw: Math.PI / 2, surfaceY: 0.42 },

      // --- Zone 2 Vignette D: Neon Arcade Lineup & Vending Bank ---
      { id: "arcade_cabinet", x: 12.6, z: 2.8, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.6, z: 5.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.6, z: 7.6, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.6, z: 10.0, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 8.6, z: 12.8, yaw: Math.PI },
      { id: "vending_machine", x: 11.0, z: 12.8, yaw: Math.PI },
      { id: "crt_tv", x: 10.4, z: 1.5, yaw: 0.0 },
      { id: "water_cooler", x: 0.8, z: 12.8, yaw: Math.PI },

      // --- Zone 3 Vignette A: Sidewalk Curb Table TOP (surfaceY: 0.42, via Ramp 3!) ---
      { id: "boombox", x: -6.40, z: -2.00, yaw: 0.0, surfaceY: 0.42 },
      { id: "soda_can", x: -6.92, z: -1.85, yaw: 0.0, surfaceY: 0.42 },

      // --- Zone 3 Vignette B: Parking Lot Climax — 3 Sedans Aligned Inside Parking Stalls! ---
      { id: "retro_sedan", x: -8.0, z: -10.5, yaw: 0.0 },
      { id: "retro_sedan", x: 0.0, z: -10.5, yaw: 0.0 },
      { id: "retro_sedan", x: 8.0, z: -10.5, yaw: 0.0 },

      // --- Zone 3 Vignette C: Liquidation Loading Bay & Curbside Appliances ---
      { id: "vending_machine", x: -12.2, z: -3.4, yaw: Math.PI / 2 },
      { id: "vending_machine", x: 12.2, z: -3.4, yaw: -Math.PI / 2 },
      { id: "futon_bed", x: -11.4, z: -6.8, yaw: Math.PI / 2 },
      { id: "futon_bed", x: 11.4, z: -6.8, yaw: -Math.PI / 2 },
      { id: "executive_desk", x: -4.2, z: -5.4, yaw: 0.0 },
      { id: "executive_desk", x: 4.2, z: -5.4, yaw: 0.0 },
      { id: "arcade_cabinet", x: -12.2, z: -10.8, yaw: Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.2, z: -10.8, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: 6.4, z: -1.8, yaw: 0.0 },
      { id: "nightstand", x: 8.4, z: -1.8, yaw: 0.0 },
      { id: "nightstand", x: -9.0, z: -1.8, yaw: 0.0 },
    ],
    zoneSpawns: [
      // Zone 1: Video Rental Aisles tokens, CDs, and VHS clutter
      { bounds: [-12.8, -1.6, 1.0, 12.8], items: [
        ["arcade_token", 10], ["penny_coin", 8], ["trial_cd", 9], ["floppy_disk", 7],
        ["exposure_buck", 6], ["battery_pack", 6], ["soda_can", 5], ["ramen_cup", 4],
        ["rent_bill", 4], ["vhs_tape", 6], ["sneaker", 2], ["textbook", 2],
      ]},
      // Zone 2: Arcade & Food Court tokens, snacks, chairs & cabinets
      { bounds: [0.8, 11.2, 1.2, 11.4], items: [
        ["arcade_token", 6], ["soda_can", 5], ["ramen_cup", 5], ["pizza_box", 4],
        ["cardboard_box", 4], ["crt_monitor", 3], ["microwave", 2], ["boombox", 3],
        ["office_chair", 4], ["crt_tv", 3], ["nightstand", 2],
      ]},
      // Zone 3: Parking Lot liquidation clutter (stepping stones from 130 cm -> 262 cm!)
      { bounds: [-12.2, 12.2, -12.4, -1.6], items: [
        ["cardboard_box", 4], ["boombox", 3], ["water_cooler", 3], ["crt_tv", 4],
        ["nightstand", 4], ["arcade_cabinet", 4], ["vending_machine", 3], ["futon_bed", 3], ["executive_desk", 2],
      ]},
    ],
  },
];
