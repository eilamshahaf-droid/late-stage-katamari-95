/**
 * Shared Prop Catalog (48 low-poly .glb props across 6 scale tiers),
 * Architectural Furniture & Landmark Catalog (20 set-piece .glb models with true
 * over-and-under `underClearance` crawl tunnels, including the 90s College Loft Bed,
 * Boardroom Conference Table, Atrium Canopy Kiosk, Architect Drafting Table,
 * Butcher-Block Kitchen Island, and 3-tier stepped New Releases Pyramid),
 * Natural Sculpted Climb & Sky-Bridge Catalog (6 .glb models replacing generic wedges),
 * and 3 highly vertical, Over-and-Under 1990s Maps with relaxed timers:
 *   1. Studio Apartment '95 (12->65cm, S 95cm, 210s: Gaming Study Island + Drafting Crown, Kitchen Island & Loft Bed Cave/Summit)
 *   2. Cubicle Farm Hell '97 (14->74cm, S 108cm, 225s: Quad-Cubicle + Drafting Annex, Copy Boardroom & CEO Boardroom Sky-Highway)
 *   3. Dead Strip Mall '99 (18->140cm, S 200cm, 240s: 3-Tier Pyramid + Promo Boardroom, Fountain Atrium Kiosk & Storefront Canopy Skyway)
 */

export const PROP_CATALOG = {
  // --- TIER 0: Micro junk (pickable immediately at 12–14 cm start!) ---
  penny_coin: {
    name: "Min-Wage Penny", tier: 0, model: "./assets/models/penny_coin.glb", texture: "./assets/textures/prop_penny.png",
    itemSize: 0.070, colliderRadius: 0.042, yOffset: 0.006, growthVolume: 0.000024, emissive: 0.05,
    quips: ["Worth less than the copper inside.", "Found under a 1993 couch cushion.", "Annual cost-of-living adjustment!"],
  },
  paperclip_pile: {
    name: "Bent Paperclip Pile", tier: 0, model: "./assets/models/paperclip_pile.glb", texture: "./assets/textures/prop_paperclip.png",
    itemSize: 0.072, colliderRadius: 0.048, yOffset: 0.011, growthVolume: 0.000026, emissive: 0.04,
    quips: ["'It looks like you're trying to escape rent!'", "Office supply budget: 3 clips/quarter.", "Bent into a tiny corporate shiv!"],
  },
  arcade_token: {
    name: "Non-Refundable Token", tier: 0, model: "./assets/models/arcade_token.glb", texture: "./assets/textures/prop_arcade_token.png",
    itemSize: 0.075, colliderRadius: 0.045, yOffset: 0.007, growthVolume: 0.000030, emissive: 0.08,
    quips: ["No cash value. Literally zero.", "Costs $1, buys 45 seconds of joy.", "Mall arcade company scrip!"],
  },
  tamagotchi: {
    name: "Neglected Cyber-Pet", tier: 0, model: "./assets/models/tamagotchi.glb", texture: "./assets/textures/prop_tamagotchi.png",
    itemSize: 0.082, colliderRadius: 0.050, yOffset: 0.016, growthVolume: 0.000033, emissive: 0.08,
    quips: ["Beeped nonstop during the Q3 earnings call!", "Forgot to feed it during unpaid overtime.", "Confiscated by management in 1997!"],
  },
  battery_pack: {
    name: "Overpriced AA Battery", tier: 0, model: "./assets/models/battery_pack.glb", texture: "./assets/textures/prop_battery.png",
    itemSize: 0.085, colliderRadius: 0.036, yOffset: 0.048, growthVolume: 0.000035, emissive: 0.0,
    quips: ["Batteries NOT included (sold for $14).", "Lasts 22 minutes in a Game Gear.", "Leaking mild 1995 acid!"],
  },
  sticky_note: {
    name: "Passive-Aggressive Note", tier: 0, model: "./assets/models/sticky_note.glb", texture: "./assets/textures/prop_sticky_note.png",
    itemSize: 0.092, colliderRadius: 0.056, yOffset: 0.006, growthVolume: 0.000043, emissive: 0.04,
    quips: ["'Per my last email...' (1997)", "'Please tidy up!' — Management", "Urgent! (Not actually urgent.)"],
  },
  cassette_tape: {
    name: "Bootleg Mixtape '95", tier: 0, model: "./assets/models/cassette_tape.glb", texture: "./assets/textures/prop_cassette.png",
    itemSize: 0.105, colliderRadius: 0.062, yOffset: 0.011, growthVolume: 0.000050, emissive: 0.0,
    quips: ["Side A: 90s Grunge. Side B: Rent Panic.", "Needs a #2 pencil to rewind!", "Taped off FM radio — DJ talked over the intro!"],
  },
  floppy_disk: {
    name: "3.5\" Floppy Disk", tier: 0, model: "./assets/models/floppy_disk.glb", texture: "./assets/textures/prop_floppy.png",
    itemSize: 0.110, colliderRadius: 0.065, yOffset: 0.012, growthVolume: 0.000057, emissive: 0.0,
    quips: ["Contains Q3_LAYOFFS_FINAL_v2.XLS", "1.44 MB of pure corporate synergy.", "Don't put near magnets!"],
  },

  // --- TIER 1: Small desktop & snack trinkets (unlocks ~14.2–31.8 cm) ---
  game_cartridge: {
    name: "Blow-To-Boot Cart", tier: 1, model: "./assets/models/game_cartridge.glb", texture: "./assets/textures/prop_game_cart.png",
    itemSize: 0.125, colliderRadius: 0.072, yOffset: 0.014, growthVolume: 0.000048, emissive: 0.04,
    quips: ["Blow firmly into pins to void warranty!", "$79.99 in 1996 dollars (basically rent)!", "Save battery died right before the final boss!"],
  },
  exposure_buck: {
    name: "$0 Exposure Buck", tier: 1, model: "./assets/models/exposure_buck.glb", texture: "./assets/textures/prop_exposure_buck.png",
    itemSize: 0.128, colliderRadius: 0.075, yOffset: 0.008, growthVolume: 0.000046, emissive: 0.0,
    quips: ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
  },
  trial_cd: {
    name: "1000-Hr Free Trial CD", tier: 1, model: "./assets/models/trial_cd.glb", texture: "./assets/textures/prop_trial_cd.png",
    itemSize: 0.140, colliderRadius: 0.072, yOffset: 0.008, growthVolume: 0.000054, emissive: 0.1,
    quips: ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized oath.", "Free coaster from 1996!"],
  },
  mouse_ball: {
    name: "Crusty Ball Mouse", tier: 1, model: "./assets/models/mouse_ball.glb", texture: "./assets/textures/prop_mouse_ball.png",
    itemSize: 0.152, colliderRadius: 0.075, yOffset: 0.023, growthVolume: 0.000062, emissive: 0.0,
    quips: ["Rubber ball full of 90s lint!", "IT ticket #4902: 'Still pending.'", "Two buttons, zero ergonomics."],
  },
  coffee_mug: {
    name: "#1 Expendable Mug", tier: 1, model: "./assets/models/coffee_mug.glb", texture: "./assets/textures/prop_coffee_mug.png",
    itemSize: 0.165, colliderRadius: 0.065, yOffset: 0.063, growthVolume: 0.000073, emissive: 0.0,
    quips: ["Company gift instead of a bonus!", "Filled with lukewarm breakroom tar.", "World's Okayest Wage Slave."],
  },
  stapler: {
    name: "Red Office Stapler", tier: 1, model: "./assets/models/stapler.glb", texture: "./assets/textures/prop_stapler.png",
    itemSize: 0.180, colliderRadius: 0.085, yOffset: 0.035, growthVolume: 0.000086, emissive: 0.04,
    quips: ["I believe you have my stapler.", "Moved your desk to the basement.", "Jam-prone corporate hardware."],
  },
  soda_can: {
    name: "Hustle Fizz Can", tier: 1, model: "./assets/models/soda_can.glb", texture: "./assets/textures/prop_soda_can_90s.png",
    itemSize: 0.198, colliderRadius: 0.06, yOffset: 0.083, growthVolume: 0.000103, emissive: 0.06,
    quips: ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now 20% smaller, same price!"],
  },
  ramen_cup: {
    name: "3AM Instant Ramen", tier: 1, model: "./assets/models/ramen_cup.glb", texture: "./assets/textures/prop_ramen_cup.png",
    itemSize: 0.212, colliderRadius: 0.08, yOffset: 0.08, growthVolume: 0.000119, emissive: 0.0,
    quips: ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury 90s studio cuisine!"],
  },
  magazine_pile: {
    name: "90s Cheat-Code Zine", tier: 1, model: "./assets/models/magazine_pile.glb", texture: "./assets/textures/prop_magazine.png",
    itemSize: 0.228, colliderRadius: 0.14, yOffset: 0.04, growthVolume: 0.000138, emissive: 0.0,
    quips: ["'100 Secret Codes for Debt!'", "Free demo disc already stolen.", "Pages stuck together with Surge."],
  },
  desk_phone: {
    name: "1996 Hold-Music Phone", tier: 1, model: "./assets/models/desk_phone.glb", texture: "./assets/textures/prop_desk_phone.png",
    itemSize: 0.240, colliderRadius: 0.11, yOffset: 0.068, growthVolume: 0.000151, emissive: 0.0,
    quips: ["Caller #47 in queue (since Tuesday).", "Coiled cord permanently knotted.", "Press 9 to speak to nobody!"],
  },
  rent_bill: {
    name: "FINAL NOTICE Bill", tier: 1, model: "./assets/models/rent_bill.glb", texture: "./assets/textures/prop_final_notice_90s.png",
    itemSize: 0.250, colliderRadius: 0.13, yOffset: 0.010, growthVolume: 0.000162, emissive: 0.0,
    quips: ["$50 convenience fee for paying!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
  },
  donut_box: {
    name: "Mandatory Morale Donuts", tier: 1, model: "./assets/models/donut_box.glb", texture: "./assets/textures/prop_donut_box.png",
    itemSize: 0.250, colliderRadius: 0.150, yOffset: 0.048, growthVolume: 0.000180, emissive: 0.0,
    quips: ["Instead of a 3% raise, enjoy half a cruller!", "Only the stale coconut one is left.", "HR calls this 'Culture & Wellness'!"],
  },
  vhs_tape: {
    name: "Hustle Seminar VHS", tier: 1, model: "./assets/models/vhs_tape.glb", texture: "./assets/textures/prop_vhs_sleeve_90s.png",
    itemSize: 0.260, colliderRadius: 0.12, yOffset: 0.020, growthVolume: 0.000178, emissive: 0.0,
    quips: ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
  },
  desk_lamp: {
    name: "Overtime Banker's Lamp", tier: 1, model: "./assets/models/desk_lamp.glb", texture: "./assets/textures/prop_desk_lamp.png",
    itemSize: 0.280, colliderRadius: 0.120, yOffset: 0.180, growthVolume: 0.00025, emissive: 0.18,
    quips: ["Emerald glow of 2AM spreadsheet dread!", "Pull-chain clicks louder than your boss.", "Illuminates zero career advancement!"],
  },

  // --- TIER 2: Mid-small clutter & Gate 1/2 barricades (unlocks ~31–57 cm) ---
  sneaker: {
    name: "Limited-Drop Sneaker", tier: 2, model: "./assets/models/sneaker.glb", texture: "./assets/textures/prop_sneaker_90s.png",
    itemSize: 0.275, colliderRadius: 0.14, yOffset: 0.075, growthVolume: 0.00024, emissive: 0.0,
    quips: ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
  },
  trash_bin: {
    name: "Overflowing Trash Bin", tier: 2, model: "./assets/models/trash_bin.glb", texture: "./assets/textures/prop_trash_bin.png",
    itemSize: 0.285, colliderRadius: 0.19, yOffset: 0.22, growthVolume: 0.00030, emissive: 0.0,
    quips: ["Full of rejected resumes!", "Shredded compliance memos inside.", "Empty me? Not in my job description."],
  },
  textbook: {
    name: "$399 Textbook Ed.14", tier: 2, model: "./assets/models/textbook.glb", texture: "./assets/textures/prop_textbook_cover.png",
    itemSize: 0.310, colliderRadius: 0.17, yOffset: 0.043, growthVolume: 0.00036, emissive: 0.0,
    quips: ["Buyback value: $3.50 store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
  },
  lava_lamp: {
    name: "1996 Groovy Lava Lamp", tier: 2, model: "./assets/models/lava_lamp.glb", texture: "./assets/textures/prop_lava_lamp.png",
    itemSize: 0.340, colliderRadius: 0.100, yOffset: 0.220, growthVolume: 0.00046, emissive: 0.35,
    quips: ["Takes 4 hours to melt, scorches desk in 5.", "Spencer's Gifts luxury interior design!", "Do NOT drink the forbidden neon wax!"],
  },
  keyboard_90s: {
    name: "Beige Mech Keyboard", tier: 2, model: "./assets/models/keyboard_90s.glb", texture: "./assets/textures/prop_keyboard.png",
    itemSize: 0.355, colliderRadius: 0.18, yOffset: 0.023, growthVolume: 0.00051, emissive: 0.0,
    quips: ["CLACK CLACK CLACK (85 decibels).", "Slightly yellowed by fluorescent light.", "Ctrl+Alt+Delete your weekend."],
  },
  shopping_basket: {
    name: "Impulse-Buy Basket", tier: 2, model: "./assets/models/shopping_basket.glb", texture: "./assets/textures/prop_shopping_basket.png",
    itemSize: 0.380, colliderRadius: 0.200, yOffset: 0.125, growthVolume: 0.00062, emissive: 0.0,
    quips: ["Came in for milk, left with $94 of junk!", "Chrome handle pinched every finger.", "Clearance bin scavenging vessel!"],
  },
  playdebt_console: {
    name: "PlayDebt 1 Console", tier: 2, model: "./assets/models/playdebt_console.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.395, colliderRadius: 0.18, yOffset: 0.043, growthVolume: 0.00068, emissive: 0.0,
    quips: ["Memory card sold separately!", "Insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
  },
  printer_inkjet: {
    name: "Cyan-Low Inkjet '98", tier: 2, model: "./assets/models/printer_inkjet.glb", texture: "./assets/textures/prop_printer.png",
    itemSize: 0.440, colliderRadius: 0.210, yOffset: 0.120, growthVolume: 0.00095, emissive: 0.04,
    quips: ["Cannot print black text: OUT OF MAGENTA!", "Ink costs more per ounce than liquid gold.", "Screeches like dial-up for 1 page!"],
  },
  pizza_box: {
    name: "Corporate Pizza Box", tier: 2, model: "./assets/models/pizza_box.glb", texture: "./assets/textures/prop_pizza_box_90s.png",
    itemSize: 0.445, colliderRadius: 0.24, yOffset: 0.038, growthVolume: 0.00097, emissive: 0.0,
    quips: ["Record profits! Here's 1 cold slice.", "Raise replaced with lukewarm cheese.", "We're a family here (unpaid OT)."],
  },
  pc_tower: {
    name: "Pentium 90 Beige Tower", tier: 2, model: "./assets/models/pc_tower.glb", texture: "./assets/textures/prop_pc_tower.png",
    itemSize: 0.460, colliderRadius: 0.200, yOffset: 0.230, growthVolume: 0.00112, emissive: 0.06,
    quips: ["TURBO button locked at 90 MHz forever!", "38 lbs of pure 1995 beige steel!", "Whirs like a jet engine running Minesweeper!"],
  },
  cardboard_box: {
    name: "Eviction Moving Box", tier: 2, model: "./assets/models/cardboard_box.glb", texture: "./assets/textures/prop_cardboard_box.png",
    itemSize: 0.480, colliderRadius: 0.26, yOffset: 0.22, growthVolume: 0.00128, emissive: 0.0,
    quips: ["BARRICADE BUSTED! New area open!", "Marked FRAGILE (landlord kicked it).", "Your entire net worth fits inside!"],
  },
  cash_register: {
    name: "Beige Retail POS '98", tier: 2, model: "./assets/models/cash_register.glb", texture: "./assets/textures/prop_cash_register.png",
    itemSize: 0.500, colliderRadius: 0.21, yOffset: 0.17, growthVolume: 0.00148, emissive: 0.04,
    quips: ["PRICE CHECK ON AISLE 4!", "No cash refunds, store credit only.", "Drawer jammed on $14.37 in dimes!"],
  },

  // --- TIER 3: Appliances, chairs & shopping carts (unlocks ~61–106 cm) ---
  crt_monitor: {
    name: "Beige Office Monitor", tier: 3, model: "./assets/models/crt_monitor.glb", texture: "./assets/textures/prop_crt_monitor.png",
    itemSize: 0.540, colliderRadius: 0.25, yOffset: 0.23, growthVolume: 0.00202, emissive: 0.12,
    quips: ["Frozen on Windows 95 Defrag.", "Weighs 42 lbs, displays 800x600.", "Spreadsheet says you're replaceable!"],
  },
  microwave: {
    name: "Breakroom Microwave", tier: 3, model: "./assets/models/microwave.glb", texture: "./assets/textures/prop_microwave.png",
    itemSize: 0.600, colliderRadius: 0.28, yOffset: 0.18, growthVolume: 0.00277, emissive: 0.05,
    quips: ["Somebody reheated salmon again!", "Plate is lava, center is frozen.", "DO NOT PUT FOIL (too late)."],
  },
  boombox: {
    name: "90s Ghettoblaster", tier: 3, model: "./assets/models/boombox.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.660, colliderRadius: 0.26, yOffset: 0.15, growthVolume: 0.00378, emissive: 0.0,
    quips: ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
  },
  office_chair: {
    name: "Squeaky Swivel Chair", tier: 3, model: "./assets/models/office_chair.glb", texture: "./assets/textures/prop_office_chair.png",
    itemSize: 0.740, colliderRadius: 0.32, yOffset: 0.47, growthVolume: 0.00540, emissive: 0.0,
    quips: ["Hydraulic piston gave up in 1994.", "Zero lumbar support, maximum hustle.", "Wheels permanently tangled in hair."],
  },
  water_cooler: {
    name: "Gossip Water Cooler", tier: 3, model: "./assets/models/water_cooler.glb", texture: "./assets/textures/prop_water_cooler.png",
    itemSize: 0.800, colliderRadius: 0.25, yOffset: 0.59, growthVolume: 0.00730, emissive: 0.04,
    quips: ["'Did you hear HR cut dental?'", "Glug-glug of corporate dread.", "Cone paper cups out of stock."],
  },
  shopping_cart: {
    name: "Squeaky Strip-Mall Cart", tier: 3, model: "./assets/models/shopping_cart.glb", texture: "./assets/textures/prop_shopping_cart.png",
    itemSize: 0.860, colliderRadius: 0.42, yOffset: 0.48, growthVolume: 0.01150, emissive: 0.0,
    quips: ["One front wheel aggressively pulls left.", "Quarter deposit confiscated!", "Abandoned diagonally across two stalls."],
  },
  crt_tv: {
    name: "Infomercial CRT TV", tier: 3, model: "./assets/models/crt_tv.glb", texture: "./assets/textures/prop_crt_screen_90s.png",
    itemSize: 0.890, colliderRadius: 0.42, yOffset: 0.36, growthVolume: 0.01150, emissive: 0.28,
    quips: ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO crises!"],
  },
  nightstand: {
    name: "Particleboard Stand", tier: 3, model: "./assets/models/nightstand.glb", texture: "./assets/textures/prop_wood_veneer.png",
    itemSize: 0.930, colliderRadius: 0.40, yOffset: 0.39, growthVolume: 0.01380, emissive: 0.0,
    quips: ["100% authentic compressed sawdust!", "Wobbles if you stare at it.", "Mystery leftover Allen wrench inside."],
  },

  // --- TIER 4: Big furniture, copiers & commercial units (unlocks ~111–141 cm) ---
  copy_machine: {
    name: "PC LOAD LETTER Copier", tier: 4, model: "./assets/models/copy_machine.glb", texture: "./assets/textures/prop_copy_machine.png",
    itemSize: 0.980, colliderRadius: 0.50, yOffset: 0.59, growthVolume: 0.01820, emissive: 0.06,
    quips: ["Toner low (still prints 400 memos).", "Jam in Tray 3 — please call IT.", "Warm photocopy of someone's hand!"],
  },
  futon_bed: {
    name: "$2,400/mo Futon", tier: 4, model: "./assets/models/futon_bed.glb", texture: "./assets/textures/prop_futon_plaid_90s.png",
    itemSize: 1.020, colliderRadius: 0.72, yOffset: 0.48, growthVolume: 0.02630, emissive: 0.0,
    quips: ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited!", "Peak real estate acquired!"],
  },
  vending_machine: {
    name: "$4.50 Vending Machine", tier: 4, model: "./assets/models/vending_machine.glb", texture: "./assets/textures/prop_vending_machine.png",
    itemSize: 1.080, colliderRadius: 0.54, yOffset: 1.01, growthVolume: 0.03380, emissive: 0.12,
    quips: ["Chips got stuck on spiral B4!", "Exact change only (eats $5 bills).", "Now with surge pricing!"],
  },
  arcade_cabinet: {
    name: "Quarter-Eater Cabinet", tier: 4, model: "./assets/models/arcade_cabinet.glb", texture: "./assets/textures/prop_arcade_cabinet.png",
    itemSize: 1.240, colliderRadius: 0.46, yOffset: 0.91, growthVolume: 0.07560, emissive: 0.22,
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
 * Natural Sculpted Climb & Sky-Bridge Visual Catalog (6 .glb models replacing
 * generic cardboard wedges — every ramp & bridge in MAPS uses one of these keys).
 */
export const CLIMB_CATALOG = {
  skateboard: {
    name: "90s Skateboard Deck",
    model: "./assets/models/skateboard_ramp.glb",
    texture: "./assets/textures/prop_skateboard_90s.png",
    baseW: 0.72, baseH: 0.42, baseD: 1.40,
  },
  book_steps: {
    name: "Textbook & Binder Steps",
    model: "./assets/models/book_steps.glb",
    texture: "./assets/textures/prop_book_steps.png",
    baseW: 0.96, baseH: 0.42, baseD: 1.26,
  },
  binder: {
    name: "3-Ring Office Binder Ramp",
    model: "./assets/models/binder_ramp.glb",
    texture: "./assets/textures/prop_binder_office.png",
    baseW: 0.92, baseH: 0.34, baseD: 1.16,
  },
  ruler: {
    name: "Wooden Yardstick Bridge",
    model: "./assets/models/ruler_bridge.glb",
    texture: "./assets/textures/prop_ruler_wood.png",
    baseW: 1.30, baseH: 0.06, baseD: 0.68,
  },
  ironing_board: {
    name: "Leaning Ironing Board",
    model: "./assets/models/ironing_board.glb",
    texture: "./assets/textures/prop_ironing_board.png",
    baseW: 0.84, baseH: 0.86, baseD: 1.95,
  },
  pallet: {
    name: "Loading Dock Wood Pallet",
    model: "./assets/models/pallet_ramp.glb",
    texture: "./assets/textures/prop_pallet_wood.png",
    baseW: 1.15, baseH: 0.46, baseD: 1.45,
  },
};

/**
 * Architectural Furniture & Landmark Set-Pieces (20 solid room fixtures that
 * support tabletop/shelf/stepped-tier clutter, true `underClearance` crawl-under
 * tunnels & hidden stashes, bump-to-shake loot tumbling, natural climbs,
 * sky-bridges, and late-game roll-up).
 */
export const FURNITURE_CATALOG = {
  study_desk: {
    name: "Particleboard Study Desk",
    model: "./assets/models/study_desk.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.60, h: 0.76, d: 0.84,
    climbable: true,
    underClearance: 0.66,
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
    underClearance: 0.34,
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
  kitchen_island: {
    name: "Butcher-Block Island",
    model: "./assets/models/kitchen_island.glb",
    texture: "./assets/textures/prop_counter_top.png",
    w: 1.70, h: 0.86, d: 1.35,
    climbable: true,
    rollableSize: 1.95,
    growthVolume: 0.16,
    quips: ["Rolling chef's island — wheels rusted shut!"],
  },
  loft_bed: {
    name: "90s College Loft Bed",
    model: "./assets/models/loft_bed.glb",
    texture: "./assets/textures/prop_loft_bed.png",
    w: 2.20, h: 1.38, d: 1.30,
    climbable: true,
    underClearance: 0.96,
    rollableSize: 2.35,
    growthVolume: 0.32,
    quips: ["Rent is $2,100/mo — ladder extra!"],
  },
  conference_table: {
    name: "Boardroom Table",
    model: "./assets/models/conference_table.glb",
    texture: "./assets/textures/prop_conference_table.png",
    w: 2.80, h: 0.76, d: 1.36,
    climbable: true,
    underClearance: 0.64,
    rollableSize: 2.40,
    growthVolume: 0.34,
    quips: ["Where 3-hour meetings could've been emails!"],
  },
  mall_arch_kiosk: {
    name: "Atrium Canopy Kiosk",
    model: "./assets/models/mall_arch_kiosk.glb",
    texture: "./assets/textures/prop_mall_kiosk.png",
    w: 2.50, h: 1.48, d: 1.80,
    climbable: true,
    underClearance: 0.92,
    rollableSize: 2.60,
    growthVolume: 0.40,
    quips: ["Walk-under 1999 mall skyline conquered!"],
  },
  drafting_table: {
    name: "Architect Worktable",
    model: "./assets/models/drafting_table.glb",
    texture: "./assets/textures/prop_furniture_wood.png",
    w: 1.85, h: 0.88, d: 1.05,
    climbable: true,
    underClearance: 0.74,
    rollableSize: 2.05,
    growthVolume: 0.22,
    quips: ["Unpaid internship blueprints still taped on!"],
  },
  display_pyramid: {
    name: "New Releases Pyramid",
    model: "./assets/models/display_pyramid.glb",
    texture: "./assets/textures/prop_display_pyramid.png",
    w: 2.10, h: 1.14, d: 2.10,
    climbable: true,
    steppedTiers: [
      { halfW: 1.05, halfD: 1.05, h: 0.38 },
      { halfW: 0.72, halfD: 0.72, h: 0.76 },
      { halfW: 0.41, halfD: 0.41, h: 1.14 },
    ],
    rollableSize: 2.15,
    growthVolume: 0.28,
    quips: ["3-tier Blockbuster shrine conquered!"],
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
    underClearance: 0.64,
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
    climbable: true,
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
 * 3 richly vertical, Over-and-Under 1990s maps with huge climbable landmarks,
 * secret under-furniture stashes, 100% natural sculpted climbs, wide wooden
 * yardstick sky-bridges, and generous relaxed timers!
 */
export const MAPS = [
  // =========================================================================
  // MAP 1: STUDIO APARTMENT '95
  // Over-and-Under Apartment Playground (12cm -> 65cm Quota, 95cm S-Rank, 210s!)
  // =========================================================================
  {
    id: "studio",
    title: "1. STUDIO APARTMENT '95",
    shortTitle: "STUDIO 12→65cm",
    subtitle: "Dive UNDER desks, drafting tables & the 90s Loft Bed for hidden stashes -> climb the Skateboard, Ironing Boards & yardstick sky-bridges onto the 138cm Loft Summit!",
    halfSize: 12.0,
    wallHeight: 4.8,
    startRadius: 0.06, // 12 cm micro start!
    targetDiameter: 0.65,
    sRankDiameter: 0.95,
    durationSec: 210,
    skyColor: 0x221d2e,
    fogColor: 0x262234,
    fogNear: 12,
    fogFar: 36,
    baseFloorTex: "carpet",
    outerWallTex: "wallpaper",
    spawn: { x: -6.0, z: 9.4 },
    floorPatches: [
      { x: 6.75, z: 6.0, w: 10.4, d: 11.9, tex: "kitchen_floor", rx: 4, ry: 4 },
    ],
    rugs: [
      { x: -6.0, z: 10.2, w: 3.8, d: 2.6, tex: "rug_accent" },
      { x: -6.0, z: 5.4, w: 6.4, d: 4.8, tex: "rug_accent" },
      { x: -8.0, z: -8.2, w: 5.4, d: 5.0, tex: "rug_accent" },
      { x: 4.4, z: -8.8, w: 6.4, d: 5.4, tex: "rug_accent" },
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
      // Zone 1 Centerpiece: Gaming Study Island (Coffee Table + 4 Bridged Study Desks + Architect Drafting Table Crown + TV Console) + perimeter (13)
      { type: "coffee_table", x: -6.00, z: 5.40, yaw: 0 },
      { type: "study_desk", x: -8.38, z: 5.40, yaw: Math.PI / 2 },
      { type: "study_desk", x: -3.62, z: 5.40, yaw: -Math.PI / 2 },
      { type: "study_desk", x: -8.38, z: 2.20, yaw: 0 },
      { type: "study_desk", x: -3.62, z: 2.20, yaw: 0 },
      { type: "drafting_table", x: -6.00, z: 2.10, yaw: 0 },
      { type: "tv_stand", x: -6.00, z: 3.39, yaw: 0 },
      { type: "couch_sofa", x: -2.80, z: 11.20, yaw: Math.PI },
      { type: "bookshelf", x: -11.58, z: 5.40, yaw: Math.PI / 2 },
      { type: "file_cabinet", x: -11.45, z: 8.20, yaw: Math.PI / 2 },
      { type: "floor_lamp", x: -11.35, z: 11.35, yaw: 0 },
      { type: "potted_plant", x: 0.75, z: 3.85, yaw: 0 },
      { type: "potted_plant", x: 0.75, z: 8.15, yaw: 0 },

      // Zone 2 Centerpiece: Rolling Butcher-Block Kitchen Island (0.86m) + Linked Counters, Dining & Breakfast Table (7)
      { type: "kitchen_island", x: 7.40, z: 5.80, yaw: 0 },
      { type: "kitchen_counter", x: 11.40, z: 5.80, yaw: -Math.PI / 2 },
      { type: "kitchen_counter", x: 9.20, z: 11.40, yaw: Math.PI },
      { type: "dining_table", x: 7.40, z: 8.30, yaw: 0 },
      { type: "coffee_table", x: 7.40, z: 3.30, yaw: 0 },
      { type: "bookshelf", x: 3.60, z: 0.65, yaw: 0 },
      { type: "floor_lamp", x: 11.35, z: 0.90, yaw: 0 },

      // Zone 3 Centerpiece: 90s College Loft Bed (1.38m Summit / 0.96m Cave!) + Lounge Sky-Loop + East Drafting Table (15 — total 35)
      { type: "coffee_table", x: 4.20, z: -9.20, yaw: 0 },
      { type: "tv_stand", x: 4.20, z: -11.35, yaw: 0 },
      { type: "study_desk", x: 6.62, z: -9.20, yaw: -Math.PI / 2 },
      { type: "study_desk", x: 6.62, z: -6.20, yaw: 0 },
      { type: "drafting_table", x: 6.62, z: -4.10, yaw: 0 },
      { type: "couch_sofa", x: 4.20, z: -7.20, yaw: Math.PI },
      { type: "study_desk", x: -9.00, z: -1.60, yaw: 0 },
      { type: "study_desk", x: -5.60, z: -1.60, yaw: 0 },
      { type: "loft_bed", x: -9.00, z: -4.60, yaw: 0 },
      { type: "bookshelf", x: -11.58, z: -5.20, yaw: Math.PI / 2 },
      { type: "bookshelf", x: 11.58, z: -5.60, yaw: -Math.PI / 2 },
      { type: "floor_lamp", x: -11.35, z: -11.35, yaw: 0 },
      { type: "floor_lamp", x: 8.40, z: -6.20, yaw: 0 },
      { type: "potted_plant", x: -3.80, z: -0.75, yaw: 0 },
      { type: "potted_plant", x: 1.60, z: -0.75, yaw: 0 },
    ],
    ramps: [
      // --- Zone 1: Gaming Study Island + Drafting Table Crown Vertical Circuit ---
      // 1. Skateboard climb: Entryway floor -> Central Study Coffee Table (0 -> 0.42)
      { x: -6.00, z: 6.51, w: 0.90, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z", visual: "skateboard" },
      // 2. Book Steps step-up: Coffee Table (0.42) -> West Study Desk #1 (0.76)
      { x: -7.33, z: 5.40, w: 1.26, d: 0.82, lowY: 0.42, highY: 0.76, dir: "-x", visual: "book_steps" },
      // 3. Binder step-up: Coffee Table (0.42) -> East Study Desk #2 (0.76)
      { x: -4.67, z: 5.40, w: 1.26, d: 0.82, lowY: 0.42, highY: 0.76, dir: "+x", visual: "binder" },
      // 4. Binder step-up: Coffee Table (0.42) -> Central TV Console (0.56)
      { x: -6.00, z: 4.34, w: 0.90, d: 1.30, lowY: 0.42, highY: 0.56, dir: "-z", visual: "binder" },
      // 5. Ruler Sky-Bridge: West Study Desk #1 <-> NW Study Desk #3 (0.76 -> 0.76)
      { x: -8.38, z: 3.61, w: 0.84, d: 1.98, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
      // 6. Ruler Sky-Bridge: East Study Desk #2 <-> NE Study Desk #4 (0.76 -> 0.76)
      { x: -3.62, z: 3.61, w: 0.84, d: 1.98, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
      // 7. Binder step-up: NW Study Desk #3 (0.76) -> Architect Drafting Table (0.88)
      { x: -7.2525, z: 2.20, w: 0.655, d: 0.80, lowY: 0.76, highY: 0.88, dir: "+x", visual: "binder" },
      // 8. Binder step-up: NE Study Desk #4 (0.76) -> Architect Drafting Table (0.88)
      { x: -4.7475, z: 2.20, w: 0.655, d: 0.80, lowY: 0.76, highY: 0.88, dir: "-x", visual: "binder" },

      // --- Zone 2: Rolling Butcher-Block Kitchen Island Skyline ---
      // 9. Ironing Board climb: Kitchen floor -> Central Butcher-Block Island (0 -> 0.86)
      { x: 5.575, z: 5.80, w: 1.95, d: 0.96, lowY: 0.0, highY: 0.86, dir: "+x", visual: "ironing_board" },
      // 10. Ruler Sky-Bridge: Butcher-Block Island <-> East Kitchen Counter (0.86 -> 0.86)
      { x: 9.61, z: 5.80, w: 2.72, d: 0.96, lowY: 0.86, highY: 0.86, dir: "+x", isBridge: true, visual: "ruler" },
      // 11. Book Steps climb: Kitchen floor -> Breakfast Dining Table (0 -> 0.72)
      { x: 5.97, z: 8.30, w: 1.60, d: 0.96, lowY: 0.0, highY: 0.72, dir: "+x", visual: "book_steps" },
      // 12. Binder step-up: Breakfast Dining Table (0.72) -> Butcher-Block Island (0.86)
      { x: 7.40, z: 7.0725, w: 0.96, d: 1.195, lowY: 0.72, highY: 0.86, dir: "-z", visual: "binder" },
      // 13. Skateboard climb: Kitchen floor -> North Breakfast Coffee Table (0 -> 0.42)
      { x: 6.00, z: 3.30, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x", visual: "skateboard" },
      // 14. Book Steps step-up: North Coffee Table (0.42) -> Butcher-Block Island (0.86)
      { x: 7.40, z: 4.4175, w: 0.96, d: 1.415, lowY: 0.42, highY: 0.86, dir: "+z", visual: "book_steps" },

      // --- Zone 3: Lounge Sky-Loop, East Drafting Extension & 138cm Loft Bed Summit ---
      // 15. Skateboard climb: Lounge floor -> Lounge Coffee Table (0 -> 0.42)
      { x: 2.80, z: -9.20, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x", visual: "skateboard" },
      // 16. Binder step-up: Lounge Coffee Table (0.42) -> Entertainment TV Console (0.56)
      { x: 4.20, z: -10.33, w: 0.90, d: 1.44, lowY: 0.42, highY: 0.56, dir: "-z", visual: "binder" },
      // 17. Book Steps step-up: Lounge Coffee Table (0.42) -> East Lounge Desk #5 (0.76)
      { x: 5.55, z: -9.20, w: 1.30, d: 0.82, lowY: 0.42, highY: 0.76, dir: "+x", visual: "book_steps" },
      // 18. Ruler Sky-Bridge: East Lounge Desk #5 <-> Overlook Desk #6 (0.76 -> 0.76)
      { x: 6.62, z: -7.51, w: 0.84, d: 1.78, lowY: 0.76, highY: 0.76, dir: "+z", isBridge: true, visual: "ruler" },
      // 19. Binder step-up: Overlook Desk #6 (0.76) -> East Architect Drafting Table (0.88)
      { x: 6.62, z: -5.2025, w: 0.90, d: 1.155, lowY: 0.76, highY: 0.88, dir: "+z", visual: "binder" },
      // 20. Ironing Board climb: Alcove floor -> Alcove Desk #8 (0 -> 0.76)
      { x: -5.60, z: -2.97, w: 0.90, d: 1.90, lowY: 0.0, highY: 0.76, dir: "+z", visual: "ironing_board" },
      // 21. Ruler Sky-Bridge: Alcove Desk #8 <-> NW Writing Desk #7 (0.76 -> 0.76)
      { x: -7.30, z: -1.60, w: 1.80, d: 0.84, lowY: 0.76, highY: 0.76, dir: "-x", isBridge: true, visual: "ruler" },
      // 22. Ironing Board summit climb: NW Writing Desk #7 (0.76) -> 90s College Loft Bed (1.38!)
      { x: -9.00, z: -2.985, w: 0.90, d: 1.93, lowY: 0.76, highY: 1.38, dir: "-z", visual: "ironing_board" },
    ],
    hazards: [
      {
        name: "Landlord Robo-Vac",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -4.2, z: -3.4 },
          { x: 4.6, z: -3.4 },
          { x: 4.6, z: -5.0 },
          { x: -4.2, z: -5.0 },
        ],
        speed: 1.35,
        colliderRadius: 0.34,
        rollableSize: 0.85,
        growthVolume: 0.018,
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
      { name: "BUTCHER-BLOCK KITCHENETTE", x: 4.0, z: 5.8, radius: 2.4, hint: "Dive UNDER the Study Desks & Drafting Table for secret stashes, then ride the Skateboard to ~33 cm and bust Gate 1!" },
      { name: "LOFT BED & LOUNGE SUITE", x: -1.2, z: -3.2, radius: 2.6, hint: "Climb the Ironing Board onto the Butcher-Block Island to hit ~55 cm and smash the Archway Boxes!" },
      { name: "LOFT SUMMIT & FUTON RAID", x: -8.4, z: -8.8, radius: 2.8, hint: "Raid under & atop the 138cm Loft Bed past 65 cm Quota (95 cm S-Rank) — devour Futons at 116 cm!" },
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

      // --- Zone 1 Elevated: Gaming Study Island + Drafting Table Crown (0.42, 0.56, 0.76, 0.88, 0.65/1.05, 1.24) ---
      // Central Coffee Table (-6.00, 5.40, h=0.42)
      { id: "penny_coin", x: -6.42, z: 5.64, yaw: 0.2, surfaceY: 0.42 },
      { id: "paperclip_pile", x: -6.12, z: 5.62, yaw: -0.15, surfaceY: 0.42 },
      { id: "tamagotchi", x: -5.82, z: 5.62, yaw: 0.3, surfaceY: 0.42 },
      { id: "cassette_tape", x: -5.52, z: 5.60, yaw: -0.2, surfaceY: 0.42 },
      { id: "soda_can", x: -6.42, z: 5.20, yaw: 0.1, surfaceY: 0.42 },
      { id: "coffee_mug", x: -5.56, z: 5.20, yaw: -0.4, surfaceY: 0.42 },
      { id: "donut_box", x: -6.00, z: 5.22, yaw: 0.04, surfaceY: 0.42 },
      // Central TV Console (-6.00, 3.39, h=0.56)
      { id: "game_cartridge", x: -6.44, z: 3.39, yaw: 0.2, surfaceY: 0.56 },
      { id: "ramen_cup", x: -6.00, z: 3.39, yaw: 0.0, surfaceY: 0.56 },
      { id: "vhs_tape", x: -5.56, z: 3.39, yaw: 0.1, surfaceY: 0.56 },
      // West Study Desk #1 (-8.38, 5.40, yaw: PI/2, x:-8.80..-7.96, z:4.60..6.20, h=0.76)
      { id: "paperclip_pile", x: -8.56, z: 4.84, yaw: 0.2, surfaceY: 0.76 },
      { id: "sticky_note", x: -8.18, z: 4.86, yaw: -0.2, surfaceY: 0.76 },
      { id: "floppy_disk", x: -8.56, z: 5.24, yaw: 0.1, surfaceY: 0.76 },
      { id: "mouse_ball", x: -8.18, z: 5.22, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -8.56, z: 5.62, yaw: 0.4, surfaceY: 0.76 },
      { id: "stapler", x: -8.18, z: 5.60, yaw: 0.1, surfaceY: 0.76 },
      { id: "desk_lamp", x: -8.48, z: 6.00, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "trial_cd", x: -8.14, z: 5.98, yaw: 0.3, surfaceY: 0.76 },
      // East Study Desk #2 (-3.62, 5.40, yaw: -PI/2, x:-4.04..-3.20, z:4.60..6.20, h=0.76)
      { id: "battery_pack", x: -3.82, z: 4.84, yaw: 0.1, surfaceY: 0.76 },
      { id: "tamagotchi", x: -3.42, z: 4.84, yaw: -0.2, surfaceY: 0.76 },
      { id: "soda_can", x: -3.82, z: 5.24, yaw: 0.0, surfaceY: 0.76 },
      { id: "ramen_cup", x: -3.42, z: 5.24, yaw: 0.3, surfaceY: 0.76 },
      { id: "cassette_tape", x: -3.82, z: 5.64, yaw: -0.1, surfaceY: 0.76 },
      { id: "coffee_mug", x: -3.42, z: 5.64, yaw: 0.4, surfaceY: 0.76 },
      { id: "desk_lamp", x: -3.62, z: 6.00, yaw: 0.2, surfaceY: 0.76 },
      // NW Study Desk #3 (-8.38, 2.20, yaw: 0, x:-9.18..-7.58, z:1.78..2.62, h=0.76)
      { id: "sticky_note", x: -8.90, z: 2.38, yaw: 0.1, surfaceY: 0.76 },
      { id: "game_cartridge", x: -8.38, z: 2.38, yaw: -0.2, surfaceY: 0.76 },
      { id: "trial_cd", x: -7.86, z: 2.38, yaw: 0.25, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -8.38, z: 2.00, yaw: 0.0, surfaceY: 0.76 },
      { id: "lava_lamp", x: -7.82, z: 2.00, yaw: -0.3, surfaceY: 0.76 },
      // NE Study Desk #4 (-3.62, 2.20, yaw: 0, x:-4.42..-2.82, z:1.78..2.62, h=0.76)
      { id: "paperclip_pile", x: -4.14, z: 2.38, yaw: 0.0, surfaceY: 0.76 },
      { id: "mouse_ball", x: -3.62, z: 2.38, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: -3.10, z: 2.38, yaw: 0.0, surfaceY: 0.76 },
      { id: "donut_box", x: -3.96, z: 2.00, yaw: 0.15, surfaceY: 0.76 },
      { id: "desk_phone", x: -3.26, z: 2.00, yaw: -0.1, surfaceY: 0.76 },
      // Zone 1 Architect Drafting Table Crown (-6.00, 2.10, x:-6.925..-5.075, z:1.575..2.625, h=0.88)
      { id: "desk_lamp", x: -6.62, z: 1.84, yaw: 0.2, surfaceY: 0.88 },
      { id: "donut_box", x: -6.00, z: 1.86, yaw: -0.05, surfaceY: 0.88 },
      { id: "lava_lamp", x: -5.36, z: 1.84, yaw: 0.1, surfaceY: 0.88 },
      { id: "paperclip_pile", x: -6.54, z: 2.38, yaw: 0.25, surfaceY: 0.88 },
      { id: "tamagotchi", x: -6.00, z: 2.38, yaw: -0.15, surfaceY: 0.88 },
      { id: "game_cartridge", x: -5.46, z: 2.38, yaw: 0.1, surfaceY: 0.88 },
      // West Bookshelf (-11.58, 5.40) + File Cabinet Top (-11.45, 8.20, h=1.24)
      { id: "penny_coin", x: -11.58, z: 4.96, yaw: 0.1, surfaceY: 0.65 },
      { id: "cassette_tape", x: -11.58, z: 5.40, yaw: -0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -11.58, z: 5.84, yaw: 0.15, surfaceY: 1.05 },
      { id: "tamagotchi", x: -11.58, z: 5.18, yaw: 0.2, surfaceY: 1.05 },
      { id: "lava_lamp", x: -11.45, z: 8.20, yaw: 0.2, surfaceY: 1.24 },

      // --- Zone 1 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Central Coffee Table (-6.00, 5.40, underClearance: 0.34)
      { id: "penny_coin", x: -6.38, z: 5.56, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -5.62, z: 5.56, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -6.36, z: 5.22, yaw: 0.3, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -5.62, z: 5.22, yaw: -0.1, surfaceY: 0, underHost: true },
      // Under West Study Desk #1 (-8.38, 5.40, underClearance: 0.66)
      { id: "pc_tower", x: -8.38, z: 5.76, yaw: Math.PI / 2, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -8.38, z: 5.24, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -8.38, z: 4.90, yaw: -0.15, surfaceY: 0, underHost: true },
      // Under East Study Desk #2 (-3.62, 5.40, underClearance: 0.66)
      { id: "donut_box", x: -3.62, z: 5.76, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -3.62, z: 5.26, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: -3.62, z: 4.92, yaw: 0.25, surfaceY: 0, underHost: true },
      // Under NW Study Desk #3 (-8.38, 2.20, underClearance: 0.66)
      { id: "game_cartridge", x: -8.72, z: 2.20, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -8.04, z: 2.20, yaw: -0.2, surfaceY: 0, underHost: true },
      // Under NE Study Desk #4 (-3.62, 2.20, underClearance: 0.66)
      { id: "cassette_tape", x: -3.96, z: 2.20, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -3.28, z: 2.20, yaw: 0.2, surfaceY: 0, underHost: true },
      // Under Zone 1 Architect Drafting Table (-6.00, 2.10, underClearance: 0.74)
      { id: "pc_tower", x: -6.46, z: 2.10, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -5.54, z: 2.10, yaw: 0.12, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -6.00, z: 1.82, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: -6.00, z: 2.38, yaw: 0.18, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -6.00, z: 2.10, yaw: 0.05, surfaceY: 0, underHost: true },

      // --- Zone 1 Floor Trails & Clutter ---
      { id: "sneaker", x: -7.35, z: 10.75, yaw: 0.28 },
      { id: "sneaker", x: -6.70, z: 10.85, yaw: -0.18 },
      { id: "rent_bill", x: -5.85, z: 10.65, yaw: 0.15 },
      { id: "rent_bill", x: -5.30, z: 10.82, yaw: -0.22 },
      { id: "magazine_pile", x: -6.00, z: 10.25, yaw: 0.12 },
      { id: "textbook", x: -8.60, z: 10.85, yaw: 0.08 },
      // Trail straight from spawn (-6.0, 9.4) up the Skateboard ramp (z=7.21)
      { id: "penny_coin", x: -6.00, z: 8.75, yaw: 0.0 },
      { id: "paperclip_pile", x: -6.20, z: 8.38, yaw: -0.25 },
      { id: "tamagotchi", x: -5.80, z: 8.38, yaw: 0.2 },
      { id: "battery_pack", x: -6.00, z: 8.00, yaw: 0.4 },
      { id: "cassette_tape", x: -6.22, z: 7.64, yaw: 0.15 },
      { id: "game_cartridge", x: -5.78, z: 7.64, yaw: -0.3 },
      // Trail east from Gaming Island toward Galley Kitchen Gate 1 (x = 1.5)
      { id: "penny_coin", x: -2.50, z: 5.80, yaw: 0.1 },
      { id: "sticky_note", x: -1.90, z: 5.80, yaw: -0.2 },
      { id: "floppy_disk", x: -1.30, z: 5.80, yaw: 0.3 },
      { id: "trial_cd", x: -0.70, z: 5.80, yaw: -0.1 },
      { id: "magazine_pile", x: -0.05, z: 5.80, yaw: 0.15 },
      { id: "soda_can", x: 0.65, z: 5.80, yaw: 0.0 },
      // Room floor scatter
      { id: "magazine_pile", x: -3.30, z: 10.05, yaw: 0.2 },
      { id: "vhs_tape", x: -2.55, z: 10.05, yaw: -0.15 },
      { id: "soda_can", x: -1.90, z: 10.12, yaw: 0.0 },
      { id: "textbook", x: -0.85, z: 10.55, yaw: 0.18 },
      { id: "trash_bin", x: -10.35, z: 4.55, yaw: 0.2 },
      { id: "trash_bin", x: -0.40, z: 2.10, yaw: -0.15 },
      { id: "sneaker", x: -10.20, z: 6.95, yaw: 0.3 },
      { id: "textbook", x: -10.20, z: 3.15, yaw: 0.1 },
      { id: "vhs_tape", x: -1.60, z: 3.55, yaw: 0.1 },
      { id: "ramen_cup", x: -2.20, z: 7.45, yaw: 0.0 },
      { id: "soda_can", x: -1.75, z: 7.70, yaw: 0.5 },
      { id: "vhs_tape", x: -8.60, z: 8.65, yaw: -0.1 },
      { id: "textbook", x: -3.40, z: 8.60, yaw: 0.4 },
      { id: "magazine_pile", x: -1.60, z: 1.45, yaw: 0.15 },
      { id: "vhs_tape", x: -6.00, z: 0.95, yaw: -0.15 },

      // --- Zone 2 Elevated: Rolling Butcher-Block Kitchen Island (0.86) + Linked Counters (0.86), Dining (0.72), Breakfast Table (0.42), Bookshelf ---
      // Butcher-Block Island (7.40, 5.80, x:6.55..8.25, z:5.125..6.475, h=0.86)
      { id: "donut_box", x: 7.12, z: 5.56, yaw: 0.1, surfaceY: 0.86 },
      { id: "ramen_cup", x: 7.86, z: 5.50, yaw: 0.2, surfaceY: 0.86 },
      { id: "coffee_mug", x: 7.90, z: 6.08, yaw: -0.3, surfaceY: 0.86 },
      { id: "soda_can", x: 6.92, z: 6.14, yaw: 0.0, surfaceY: 0.86 },
      { id: "playdebt_console", x: 7.40, z: 6.12, yaw: 0.15, surfaceY: 0.86 },
      // East Kitchen Counter (11.40, 5.80, yaw:-PI/2, x:10.97..11.83, z:4.60..7.00, h=0.86)
      { id: "microwave", x: 11.40, z: 5.05, yaw: -Math.PI / 2, surfaceY: 0.86 },
      { id: "donut_box", x: 11.35, z: 5.75, yaw: 0.2, surfaceY: 0.86 },
      { id: "coffee_mug", x: 11.35, z: 6.20, yaw: -0.3, surfaceY: 0.86 },
      { id: "soda_can", x: 11.35, z: 6.65, yaw: 0.0, surfaceY: 0.86 },
      // South-East Kitchen Counter (9.20, 11.40, x:8.00..10.40, z:10.97..11.83, h=0.86)
      { id: "printer_inkjet", x: 9.75, z: 11.40, yaw: Math.PI, surfaceY: 0.86 },
      { id: "desk_lamp", x: 8.55, z: 11.40, yaw: Math.PI, surfaceY: 0.86 },
      { id: "ramen_cup", x: 9.15, z: 11.25, yaw: 0.2, surfaceY: 0.86 },
      // Breakfast Dining Table (7.40, 8.30, x:6.77..8.03, z:7.67..8.93, h=0.72)
      { id: "pizza_box", x: 7.36, z: 8.30, yaw: 0.15, surfaceY: 0.72 },
      { id: "soda_can", x: 6.96, z: 7.94, yaw: 0.0, surfaceY: 0.72 },
      { id: "coffee_mug", x: 7.80, z: 8.64, yaw: -0.4, surfaceY: 0.72 },
      { id: "ramen_cup", x: 7.80, z: 7.94, yaw: 0.2, surfaceY: 0.72 },
      // North Kitchen Coffee Table (7.40, 3.30, x:6.70..8.10, z:2.89..3.71, h=0.42)
      { id: "donut_box", x: 7.12, z: 3.30, yaw: 0.12, surfaceY: 0.42 },
      { id: "ramen_cup", x: 7.72, z: 3.48, yaw: 0.0, surfaceY: 0.42 },
      { id: "soda_can", x: 7.88, z: 3.12, yaw: 0.2, surfaceY: 0.42 },
      { id: "rent_bill", x: 7.56, z: 3.12, yaw: -0.25, surfaceY: 0.42 },
      // Kitchen Bookshelf (3.60, 0.65)
      { id: "ramen_cup", x: 3.20, z: 0.65, yaw: 0.1, surfaceY: 0.65 },
      { id: "coffee_mug", x: 3.60, z: 0.65, yaw: -0.2, surfaceY: 0.65 },
      { id: "soda_can", x: 4.00, z: 0.65, yaw: 0.2, surfaceY: 1.05 },
      { id: "cassette_tape", x: 3.40, z: 0.65, yaw: 0.0, surfaceY: 1.05 },

      // --- Zone 2 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Breakfast Dining Table (7.40, 8.30, underClearance: 0.64)
      { id: "shopping_basket", x: 7.08, z: 8.30, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "donut_box", x: 7.72, z: 8.30, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: 7.40, z: 8.66, yaw: 0.1, surfaceY: 0, underHost: true },
      // Under North Kitchen Coffee Table (7.40, 3.30, underClearance: 0.34)
      { id: "paperclip_pile", x: 7.10, z: 3.30, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: 7.70, z: 3.30, yaw: -0.15, surfaceY: 0, underHost: true },

      // --- Zone 2 Floor Trail & Clutter ---
      { id: "penny_coin", x: 2.55, z: 5.80, yaw: 0.0 },
      { id: "soda_can", x: 3.20, z: 5.80, yaw: 0.2 },
      { id: "magazine_pile", x: 3.90, z: 5.80, yaw: -0.15 },
      { id: "trash_bin", x: 10.45, z: 3.80, yaw: 0.15 },
      { id: "trash_bin", x: 7.20, z: 11.20, yaw: -0.2 },
      { id: "shopping_basket", x: 3.40, z: 7.80, yaw: 0.25 },
      { id: "ramen_cup", x: 4.10, z: 7.80, yaw: -0.2 },
      { id: "pizza_box", x: 9.60, z: 8.60, yaw: 0.15 },
      { id: "soda_can", x: 10.60, z: 9.20, yaw: 0.0 },
      { id: "cardboard_box", x: 10.60, z: 2.60, yaw: -Math.PI / 2 },
      { id: "crt_monitor", x: 8.80, z: 1.60, yaw: -0.2 },
      { id: "cardboard_box", x: 2.85, z: 10.65, yaw: 0.0 },
      { id: "keyboard_90s", x: 4.40, z: 10.40, yaw: Math.PI / 2 },
      { id: "pc_tower", x: 9.80, z: 7.50, yaw: -Math.PI / 2 },

      // --- Zone 3 Elevated: 138cm Loft Bed Summit + Lounge Sky-Loop + East Drafting Table + Desks + Bookshelves ---
      // 90s College Loft Bed Rooftop (-9.00, -4.60, x:-10.10..-7.90, z:-5.25..-3.95, h=1.38!)
      { id: "lava_lamp", x: -9.76, z: -4.90, yaw: 0.1, surfaceY: 1.38 },
      { id: "playdebt_console", x: -9.00, z: -4.90, yaw: 0.0, surfaceY: 1.38 },
      { id: "donut_box", x: -8.26, z: -4.90, yaw: -0.15, surfaceY: 1.38 },
      { id: "tamagotchi", x: -9.68, z: -4.28, yaw: 0.25, surfaceY: 1.38 },
      { id: "game_cartridge", x: -9.00, z: -4.28, yaw: 0.0, surfaceY: 1.38 },
      { id: "cassette_tape", x: -8.32, z: -4.28, yaw: -0.2, surfaceY: 1.38 },
      // East Architect Drafting Table (6.62, -4.10, x:5.695..7.545, z:-4.625..-3.575, h=0.88)
      { id: "printer_inkjet", x: 6.12, z: -4.28, yaw: 0.0, surfaceY: 0.88 },
      { id: "desk_lamp", x: 7.14, z: -4.28, yaw: -0.2, surfaceY: 0.88 },
      { id: "donut_box", x: 6.62, z: -3.86, yaw: 0.1, surfaceY: 0.88 },
      { id: "cassette_tape", x: 6.02, z: -3.82, yaw: 0.15, surfaceY: 0.88 },
      { id: "paperclip_pile", x: 7.22, z: -3.82, yaw: -0.1, surfaceY: 0.88 },
      // Lounge Coffee Table (4.20, -9.20, h=0.42)
      { id: "playdebt_console", x: 4.20, z: -9.20, yaw: 0.0, surfaceY: 0.42 },
      { id: "game_cartridge", x: 3.74, z: -9.10, yaw: 0.2, surfaceY: 0.42 },
      { id: "soda_can", x: 4.68, z: -9.06, yaw: 0.0, surfaceY: 0.42 },
      { id: "trial_cd", x: 4.62, z: -9.42, yaw: -0.3, surfaceY: 0.42 },
      // Entertainment TV Console (4.20, -11.35, h=0.56)
      { id: "boombox", x: 4.20, z: -11.35, yaw: 0.0, surfaceY: 0.56 },
      { id: "vhs_tape", x: 3.74, z: -11.35, yaw: 0.2, surfaceY: 0.56 },
      { id: "lava_lamp", x: 4.66, z: -11.35, yaw: -0.15, surfaceY: 0.56 },
      // East Lounge Desk #5 (6.62, -9.20, yaw:-PI/2, x:6.20..7.04, z:-10.00..-8.40, h=0.76)
      { id: "crt_monitor", x: 6.62, z: -9.58, yaw: -Math.PI / 2, surfaceY: 0.76 },
      { id: "keyboard_90s", x: 6.62, z: -9.02, yaw: -Math.PI / 2, surfaceY: 0.76 },
      { id: "desk_lamp", x: 6.62, z: -8.62, yaw: 0.3, surfaceY: 0.76 },
      // Overlook Desk #6 (6.62, -6.20, yaw:0, x:5.82..7.42, z:-6.62..-5.78, h=0.76)
      { id: "boombox", x: 6.26, z: -6.20, yaw: 0.1, surfaceY: 0.76 },
      { id: "playdebt_console", x: 6.94, z: -6.20, yaw: -0.1, surfaceY: 0.76 },
      { id: "soda_can", x: 7.26, z: -6.02, yaw: 0.0, surfaceY: 0.76 },
      // NW Writing Desk #7 (-9.00, -1.60, x:-9.80..-8.20, z:-2.02..-1.18, h=0.76)
      { id: "crt_monitor", x: -9.14, z: -1.72, yaw: 0.0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -8.90, z: -1.36, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_lamp", x: -9.60, z: -1.55, yaw: 0.15, surfaceY: 0.76 },
      { id: "coffee_mug", x: -8.40, z: -1.50, yaw: 0.2, surfaceY: 0.76 },
      // NW Alcove Desk #8 (-5.60, -1.60, x:-6.40..-4.80, z:-2.02..-1.18, h=0.76)
      { id: "printer_inkjet", x: -5.92, z: -1.60, yaw: 0.0, surfaceY: 0.76 },
      { id: "vhs_tape", x: -5.24, z: -1.42, yaw: 0.2, surfaceY: 0.76 },
      { id: "ramen_cup", x: -5.18, z: -1.80, yaw: -0.1, surfaceY: 0.76 },
      // Zone 3 Bookshelves
      { id: "vhs_tape", x: -11.58, z: -5.60, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -11.58, z: -5.20, yaw: -0.1, surfaceY: 0.65 },
      { id: "trial_cd", x: -11.58, z: -4.80, yaw: 0.2, surfaceY: 1.05 },
      { id: "vhs_tape", x: 11.58, z: -6.00, yaw: -0.1, surfaceY: 0.65 },
      { id: "soda_can", x: 11.58, z: -5.60, yaw: 0.0, surfaceY: 0.65 },
      { id: "coffee_mug", x: 11.58, z: -5.20, yaw: 0.3, surfaceY: 1.05 },

      // --- Zone 3 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under 90s College Loft Bed Dorm Cave (-9.00, -4.60, underClearance: 0.96!)
      { id: "pc_tower", x: -9.62, z: -4.85, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "lava_lamp", x: -8.36, z: -4.85, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -9.00, z: -4.88, yaw: 0.08, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: -9.56, z: -4.28, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -9.00, z: -4.28, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -8.44, z: -4.28, yaw: 0.12, surfaceY: 0, underHost: true },
      { id: "penny_coin", x: -9.00, z: -4.56, yaw: 0.0, surfaceY: 0, underHost: true },
      // Under East Architect Drafting Table (6.62, -4.10, underClearance: 0.74)
      { id: "pc_tower", x: 6.10, z: -4.10, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "printer_inkjet", x: 7.14, z: -4.10, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "lava_lamp", x: 6.62, z: -4.34, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: 6.62, z: -3.86, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: 6.62, z: -4.10, yaw: -0.2, surfaceY: 0, underHost: true },

      // --- Zone 3 Floor Vignettes & Climax Futons ---
      { id: "magazine_pile", x: 2.20, z: -7.50, yaw: 0.18 },
      { id: "ramen_cup", x: 5.65, z: -10.45, yaw: -0.15 },
      { id: "vhs_tape", x: 2.80, z: -10.45, yaw: 0.12 },
      { id: "trash_bin", x: 7.90, z: -7.60, yaw: -0.2 },
      { id: "trash_bin", x: -10.60, z: -2.80, yaw: 0.1 },
      { id: "office_chair", x: -6.80, z: -6.20, yaw: Math.PI },
      { id: "futon_bed", x: -8.4, z: -8.8, yaw: 0.0 },
      { id: "nightstand", x: -10.4, z: -8.8, yaw: 0.0 },
      { id: "nightstand", x: -6.4, z: -8.8, yaw: 0.0 },
      { id: "sneaker", x: -8.8, z: -7.2, yaw: 0.25 },
      { id: "sneaker", x: -8.1, z: -7.2, yaw: -0.2 },
      { id: "crt_tv", x: -5.4, z: -7.4, yaw: Math.PI / 2 },
      { id: "crt_tv", x: 1.4, z: -11.0, yaw: 0.0 },
      { id: "crt_tv", x: 7.4, z: -11.0, yaw: 0.0 },
      { id: "nightstand", x: 0.0, z: -10.8, yaw: 0.0 },
      { id: "nightstand", x: 9.8, z: -11.2, yaw: 0.0 },
      { id: "futon_bed", x: 9.8, z: -8.8, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: 10.2, z: -2.4, yaw: -Math.PI / 2 },
      { id: "nightstand", x: 8.2, z: -1.8, yaw: 0.0 },
      { id: "magazine_pile", x: -4.6, z: -8.6, yaw: 0.2 },
      { id: "pizza_box", x: 9.4, z: -5.6, yaw: -0.2 },
    ],
    zoneSpawns: [
      // Zone 1: Entryway & Gaming Study Island perimeter micro scatter (145 items)
      { bounds: [-10.8, 0.6, 1.0, 10.6], items: [
        ["penny_coin", 12], ["paperclip_pile", 11], ["tamagotchi", 9], ["battery_pack", 9],
        ["sticky_note", 11], ["cassette_tape", 9], ["floppy_disk", 8], ["game_cartridge", 8],
        ["exposure_buck", 8], ["trial_cd", 7], ["mouse_ball", 7], ["coffee_mug", 6],
        ["stapler", 6], ["soda_can", 6], ["ramen_cup", 5], ["magazine_pile", 5],
        ["desk_phone", 3], ["rent_bill", 4], ["donut_box", 4], ["vhs_tape", 4],
        ["desk_lamp", 2], ["sneaker", 2],
      ]},
      // Zone 2: Galley Kitchenette scatter (68 items)
      { bounds: [2.4, 10.4, 1.4, 10.4], items: [
        ["penny_coin", 5], ["paperclip_pile", 5], ["cassette_tape", 4], ["soda_can", 7],
        ["ramen_cup", 7], ["coffee_mug", 6], ["donut_box", 5], ["magazine_pile", 5],
        ["rent_bill", 4], ["shopping_basket", 4], ["pizza_box", 3], ["trash_bin", 3],
        ["cardboard_box", 3], ["printer_inkjet", 2], ["crt_monitor", 2], ["playdebt_console", 3],
      ]},
      // Zone 3: Loft Alcove & Lounge Sky-Loop (66 items)
      { bounds: [-10.4, 10.4, -10.4, -1.6], items: [
        ["tamagotchi", 4], ["cassette_tape", 4], ["game_cartridge", 4], ["magazine_pile", 5],
        ["vhs_tape", 5], ["soda_can", 4], ["donut_box", 4], ["desk_lamp", 3],
        ["lava_lamp", 4], ["pc_tower", 3], ["printer_inkjet", 3], ["pizza_box", 3],
        ["cardboard_box", 3], ["crt_monitor", 3], ["microwave", 4], ["boombox", 4],
        ["office_chair", 5], ["water_cooler", 2], ["crt_tv", 2], ["nightstand", 2],
      ]},
    ],
  },

  // =========================================================================
  // MAP 2: CUBICLE FARM HELL '97 — BOARDROOM OVER-AND-UNDER SKY-HIGHWAY!
  // (14cm -> 74cm Quota, 108cm S-Rank, 225s!)
  // =========================================================================
  {
    id: "office",
    title: "2. CUBICLE FARM HELL '97",
    shortTitle: "OFFICE 14→74cm",
    subtitle: "Dive UNDER Cubicle Desks, Drafting Annex & Boardroom Tables for secret PC Towers & Donuts -> cross the 2.8m CEO Boardroom Sky-Highway!",
    halfSize: 13.0,
    wallHeight: 4.8,
    startRadius: 0.07, // 14 cm nimble desktop roller!
    targetDiameter: 0.74,
    sRankDiameter: 1.08,
    durationSec: 225,
    skyColor: 0x1d232b,
    fogColor: 0x222933,
    fogNear: 13,
    fogFar: 38,
    baseFloorTex: "office_floor",
    outerWallTex: "cubicle_wall",
    spawn: { x: -5.6, z: 11.6 },
    floorPatches: [
      { x: 7.7, z: 6.9, w: 10.4, d: 12.0, tex: "kitchen_floor", rx: 4, ry: 4 },
      { x: 0.0, z: -6.1, w: 25.8, d: 13.6, tex: "carpet", rx: 6, ry: 3 },
    ],
    rugs: [
      { x: -5.6, z: 6.8, w: 6.0, d: 5.2, tex: "rug_accent" },
      { x: 7.8, z: 8.6, w: 6.8, d: 4.6, tex: "rug_accent" },
      { x: 0.0, z: -7.2, w: 9.2, d: 7.6, tex: "rug_accent" },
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
      // Crisp Low Acoustic Cubicle Wing Dividers framing West Bullpen aisles
      { x: -11.5, z: 7.00, w: 3.0, h: 1.55, d: 0.28, tex: "cubicle_wall" },
      { x: -11.5, z: 10.20, w: 3.0, h: 1.55, d: 0.28, tex: "cubicle_wall" },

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
      // --- Zone 1 Centerpiece: Central 4-Desk Quad-Cubicle Island + Architect Drafting Annex + 1.24m File Cabinet Summit (18) ---
      { type: "file_cabinet", x: -5.60, z: 6.80, yaw: 0 },
      { type: "study_desk", x: -7.20, z: 5.30, yaw: 0 },
      { type: "study_desk", x: -4.00, z: 5.30, yaw: 0 },
      { type: "study_desk", x: -7.20, z: 8.30, yaw: 0 },
      { type: "study_desk", x: -4.00, z: 8.30, yaw: 0 },
      // Radiating Perimeter Desks + Architect Drafting Table Annex + Climbable 1.24m Summit Cabinet!
      { type: "study_desk", x: -10.60, z: 5.30, yaw: 0 },
      { type: "study_desk", x: -1.00, z: 8.30, yaw: 0 },
      { type: "study_desk", x: -7.20, z: 2.35, yaw: 0 },
      { type: "study_desk", x: -4.00, z: 2.35, yaw: 0 },
      { type: "drafting_table", x: -10.50, z: 2.35, yaw: 0 },
      { type: "file_cabinet", x: -1.90, z: 2.35, yaw: 0 },
      // Waiting Approach Coffee Table + Reception & Perimeter Bookshelves
      { type: "coffee_table", x: -7.20, z: 10.60, yaw: 0 },
      { type: "couch_sofa", x: -9.80, z: 12.10, yaw: Math.PI },
      { type: "kitchen_counter", x: 0.50, z: 12.10, yaw: Math.PI },
      { type: "bookshelf", x: -12.60, z: 5.30, yaw: Math.PI / 2 },
      { type: "bookshelf", x: -12.60, z: 11.40, yaw: Math.PI / 2 },
      { type: "bookshelf", x: 1.85, z: 2.40, yaw: -Math.PI / 2 },
      { type: "potted_plant", x: -1.10, z: 12.20, yaw: 0 },

      // --- Zone 2 Centerpiece: Copy-Room Boardroom Table + Elevated Breakroom Butcher-Block Island (9) ---
      { type: "conference_table", x: 5.60, z: 3.40, yaw: 0 },
      { type: "kitchen_island", x: 7.80, z: 8.60, yaw: 0 },
      { type: "dining_table", x: 5.00, z: 8.60, yaw: 0 },
      { type: "dining_table", x: 5.00, z: 11.40, yaw: 0 },
      { type: "kitchen_counter", x: 7.80, z: 12.20, yaw: Math.PI },
      { type: "coffee_table", x: 10.60, z: 8.60, yaw: Math.PI / 2 },
      { type: "couch_sofa", x: 10.60, z: 6.20, yaw: 0 },
      { type: "bookshelf", x: 4.60, z: 1.35, yaw: 0 },
      { type: "bookshelf", x: 12.60, z: 10.60, yaw: -Math.PI / 2 },

      // --- Zone 3 Centerpiece: CEO Boardroom Conference Table Sky-Highway + 6 Bridged Desks + Lounge (13 — total 40) ---
      { type: "conference_table", x: 0.00, z: -5.70, yaw: 0 },
      { type: "study_desk", x: -4.80, z: -2.60, yaw: 0 },
      { type: "study_desk", x: -1.80, z: -2.60, yaw: 0 },
      { type: "study_desk", x: -4.80, z: -5.60, yaw: Math.PI / 2 },
      { type: "study_desk", x: -4.80, z: -8.80, yaw: Math.PI / 2 },
      { type: "study_desk", x: 4.60, z: -5.80, yaw: -Math.PI / 2 },
      { type: "study_desk", x: 4.60, z: -9.20, yaw: -Math.PI / 2 },
      { type: "coffee_table", x: 7.20, z: -6.20, yaw: Math.PI / 2 },
      { type: "tv_stand", x: 7.20, z: -8.50, yaw: 0 },
      { type: "couch_sofa", x: 10.20, z: -7.50, yaw: -Math.PI / 2 },
      { type: "bookshelf", x: -1.60, z: -12.50, yaw: 0 },
      { type: "bookshelf", x: 1.60, z: -12.50, yaw: 0 },
      { type: "floor_lamp", x: -4.20, z: -12.35, yaw: 0 },
    ],
    ramps: [
      // --- Zone 1: Central 4-Desk Quad-Cubicle Island + Drafting Annex + Radiating Sky-Bridges ---
      // 1. Skateboard climb: Floor -> Waiting Coffee Table (0 -> 0.42)
      { x: -5.80, z: 10.60, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "-x", visual: "skateboard" },
      // 2. Book Steps step-up: Waiting Coffee Table (0.42) -> Quad SW Desk (0.76)
      { x: -7.20, z: 9.455, w: 0.96, d: 1.47, lowY: 0.42, highY: 0.76, dir: "-z", visual: "book_steps" },
      // 3. Ironing Board climb: South Bullpen floor -> Quad SE Desk (0 -> 0.76)
      { x: -4.00, z: 9.67, w: 0.92, d: 1.90, lowY: 0.0, highY: 0.76, dir: "-z", visual: "ironing_board" },
      // 4. Ruler Sky-Bridge (Quad North): Quad NW <-> Quad NE (0.76 -> 0.76)
      { x: -5.60, z: 5.30, w: 1.60, d: 0.84, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 5. Ruler Sky-Bridge (Quad South): Quad SW <-> Quad SE (0.76 -> 0.76)
      { x: -5.60, z: 8.30, w: 1.60, d: 0.84, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 6. Ruler Sky-Bridge (Quad West): Quad NW <-> Quad SW (0.76 -> 0.76)
      { x: -7.20, z: 6.80, w: 0.96, d: 2.16, lowY: 0.76, highY: 0.76, dir: "+z", isBridge: true, visual: "ruler" },
      // 7. Ruler Sky-Bridge (Quad East): Quad NE <-> Quad SE (0.76 -> 0.76)
      { x: -4.00, z: 6.80, w: 0.96, d: 2.16, lowY: 0.76, highY: 0.76, dir: "+z", isBridge: true, visual: "ruler" },
      // 8. Ruler Sky-Bridge (Radiating West): Quad NW <-> Perimeter West Desk (0.76 -> 0.76)
      { x: -8.90, z: 5.30, w: 1.80, d: 0.84, lowY: 0.76, highY: 0.76, dir: "-x", isBridge: true, visual: "ruler" },
      // 9. Ruler Sky-Bridge (Radiating East): Quad SE <-> Perimeter East Desk (0.76 -> 0.76)
      { x: -2.50, z: 8.30, w: 1.40, d: 0.84, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 10. Ruler Sky-Bridge (Radiating North): Quad NW <-> North Desk #1 (0.76 -> 0.76)
      { x: -7.20, z: 3.825, w: 0.96, d: 2.11, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
      // 11. Ruler Sky-Bridge (North Span): North Desk #1 <-> North Desk #2 (0.76 -> 0.76)
      { x: -5.60, z: 2.35, w: 1.60, d: 0.84, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 12. Binder step-up: North Desk #1 (0.76) -> Architect Drafting Table Annex (0.88!)
      { x: -8.7875, z: 2.35, w: 1.575, d: 0.80, lowY: 0.76, highY: 0.88, dir: "-x", visual: "binder" },
      // 13. Binder step-up: North Desk #2 (0.76) -> 1.24m File Cabinet Summit!
      { x: -2.685, z: 2.35, w: 1.03, d: 0.62, lowY: 0.76, highY: 1.24, dir: "+x", visual: "binder" },

      // --- Zone 2: Copy Room Boardroom Table & Elevated Breakroom Island ---
      // 14. Book Steps climb: Copy Room floor -> Copy Room Boardroom Conference Table (0 -> 0.76)
      { x: 5.20, z: 4.78, w: 0.96, d: 1.40, lowY: 0.0, highY: 0.76, dir: "-z", visual: "book_steps" },
      // 15. Book Steps climb: Breakroom floor -> West Dining Table #1 (0 -> 0.72)
      { x: 5.00, z: 7.12, w: 0.96, d: 1.70, lowY: 0.0, highY: 0.72, dir: "+z", visual: "book_steps" },
      // 16. Ruler Sky-Bridge: West Dining #1 <-> South Dining #2 (0.72 -> 0.72)
      { x: 5.00, z: 10.00, w: 0.96, d: 1.54, lowY: 0.72, highY: 0.72, dir: "+z", isBridge: true, visual: "ruler" },
      // 17. Binder step-up: West Dining #1 (0.72) -> Central Breakroom Butcher-Block Island (0.86)
      { x: 6.29, z: 8.60, w: 1.32, d: 0.96, lowY: 0.72, highY: 0.86, dir: "+x", visual: "binder" },
      // 18. Ruler Sky-Bridge: Butcher-Block Island <-> Breakroom Counter (0.86 -> 0.86)
      { x: 7.80, z: 10.5225, w: 0.96, d: 2.495, lowY: 0.86, highY: 0.86, dir: "+z", isBridge: true, visual: "ruler" },
      // 19. Skateboard climb: Breakroom floor -> Lounge Coffee Table (0 -> 0.42)
      { x: 10.60, z: 10.00, w: 0.82, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z", visual: "skateboard" },
      // 20. Book Steps step-up: Lounge Coffee Table (0.42) -> Butcher-Block Island (0.86)
      { x: 9.42, z: 8.60, w: 1.54, d: 0.96, lowY: 0.42, highY: 0.86, dir: "-x", visual: "book_steps" },

      // --- Zone 3: CEO Boardroom Conference Table Sky-Highway ---
      // 21. Ironing Board climb: CEO Floor -> Assistant Desk #2 (0 -> 0.76)
      { x: -1.96, z: -3.97, w: 0.90, d: 1.90, lowY: 0.0, highY: 0.76, dir: "+z", visual: "ironing_board" },
      // 22. Ruler Sky-Bridge: Assistant Desk #2 <-> Assistant Desk #1 (0.76 -> 0.76)
      { x: -3.30, z: -2.60, w: 1.40, d: 0.84, lowY: 0.76, highY: 0.76, dir: "-x", isBridge: true, visual: "ruler" },
      // 23. Ruler Sky-Bridge: Assistant Desk #1 <-> West Overlook Desk #5 (0.76 -> 0.76)
      { x: -4.80, z: -3.91, w: 0.84, d: 1.78, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
      // 24. Ruler Sky-Bridge: West Overlook Desk #5 <-> West Overlook Desk #6 (0.76 -> 0.76)
      { x: -4.80, z: -7.20, w: 0.84, d: 1.60, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
      // 25. Ruler Sky-Bridge (West Boardroom Span): West Overlook Desk #5 <-> CEO Boardroom Conference Table (0.76 -> 0.76!)
      { x: -2.89, z: -5.70, w: 2.98, d: 0.90, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 26. Ruler Sky-Bridge (East Boardroom Span): CEO Boardroom Conference Table <-> East Overlook Desk #3 (0.76 -> 0.76!)
      { x: 2.79, z: -5.70, w: 2.78, d: 0.90, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 27. Book Steps climb: West Wing floor -> West Overlook Desk #6 (0 -> 0.76)
      { x: -6.07, z: -8.80, w: 1.70, d: 0.96, lowY: 0.0, highY: 0.76, dir: "+x", visual: "book_steps" },
      // 28. Skateboard climb: CEO East floor -> Executive Coffee Table (0 -> 0.42)
      { x: 7.20, z: -4.80, w: 0.82, d: 1.40, lowY: 0.0, highY: 0.42, dir: "-z", visual: "skateboard" },
      // 29. Binder step-up: Executive Coffee Table (0.42) -> Executive TV Console (0.56)
      { x: 7.20, z: -7.55, w: 0.82, d: 1.30, lowY: 0.42, highY: 0.56, dir: "-z", visual: "binder" },
      // 30. Book Steps step-up: Executive Coffee Table (0.42) -> East Overlook Desk #3 (0.76)
      { x: 5.905, z: -6.00, w: 1.77, d: 0.96, lowY: 0.42, highY: 0.76, dir: "-x", visual: "book_steps" },
      // 31. Ruler Sky-Bridge: East Overlook Desk #3 <-> East Overlook Desk #4 (0.76 -> 0.76)
      { x: 4.60, z: -7.50, w: 0.84, d: 1.80, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },
    ],
    hazards: [
      {
        name: "Micromanager Mail Cart",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -1.4, z: 4.0 },
          { x: 0.8, z: 4.0 },
          { x: 0.8, z: 6.4 },
          { x: -1.4, z: 6.4 },
        ],
        speed: 1.45,
        colliderRadius: 0.34,
        rollableSize: 0.85,
        growthVolume: 0.018,
        quip: "WHERE ARE YOUR TPS REPORTS?!",
      },
    ],
    posters: [
      { x: -6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_vhs", w: 2.5, h: 2.6 },
      { x: 6.5, y: 2.5, z: -12.92, ry: 0, tex: "poster_rent", w: 2.4, h: 2.5 },
      { x: 12.92, y: 2.4, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.4, h: 2.4 },
    ],
    checkpoints: [
      { name: "COPY BOARDROOM & BREAKROOM", x: 6.4, z: 7.0, radius: 2.6, hint: "Dive UNDER the Quad Desks & Drafting Annex, then ride the sky-bridges to ~36 cm and bust Gate 1!" },
      { name: "CEO BOARDROOM SKY-HIGHWAY", x: 0.0, z: -5.6, radius: 2.8, hint: "Sweep the Copy Room Boardroom Table & Breakroom Island to ~62 cm and bust into the CEO Suite!" },
      { name: "EXECUTIVE DESK RAID", x: 0.0, z: -9.6, radius: 3.0, hint: "Roll OVER & UNDER the CEO Boardroom Table past 74 cm Quota (108 cm S-Rank) — devour CEO Desk at 132 cm!" },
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

      // --- Zone 1 Elevated: Waiting Coffee Table + 4-Desk Quad Island + Drafting Annex + Perimeter Desks + File Tops + Counter + Bookshelves ---
      // Waiting Coffee Table (-7.20, 10.60, h=0.42)
      { id: "paperclip_pile", x: -7.58, z: 10.80, yaw: 0.15, surfaceY: 0.42 },
      { id: "tamagotchi", x: -7.20, z: 10.80, yaw: -0.2, surfaceY: 0.42 },
      { id: "penny_coin", x: -6.82, z: 10.80, yaw: 0.1, surfaceY: 0.42 },
      { id: "donut_box", x: -7.56, z: 10.40, yaw: 0.2, surfaceY: 0.42 },
      { id: "coffee_mug", x: -7.16, z: 10.40, yaw: 0.4, surfaceY: 0.42 },
      { id: "cassette_tape", x: -6.80, z: 10.40, yaw: -0.15, surfaceY: 0.42 },
      // Quad SW Desk (-7.20, 8.30, h=0.76)
      { id: "paperclip_pile", x: -7.68, z: 8.48, yaw: 0.1, surfaceY: 0.76 },
      { id: "sticky_note", x: -7.20, z: 8.48, yaw: -0.15, surfaceY: 0.76 },
      { id: "mouse_ball", x: -6.72, z: 8.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "coffee_mug", x: -7.66, z: 8.10, yaw: 0.3, surfaceY: 0.76 },
      { id: "stapler", x: -7.20, z: 8.10, yaw: -0.1, surfaceY: 0.76 },
      { id: "desk_lamp", x: -6.72, z: 8.10, yaw: 0.1, surfaceY: 0.76 },
      // Quad SE Desk (-4.00, 8.30, h=0.76)
      { id: "sticky_note", x: -4.46, z: 8.48, yaw: 0.2, surfaceY: 0.76 },
      { id: "tamagotchi", x: -4.00, z: 8.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "floppy_disk", x: -3.54, z: 8.48, yaw: -0.2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -4.46, z: 8.10, yaw: 0.4, surfaceY: 0.76 },
      { id: "stapler", x: -4.00, z: 8.10, yaw: -0.15, surfaceY: 0.76 },
      { id: "mouse_ball", x: -3.54, z: 8.10, yaw: 0.1, surfaceY: 0.76 },
      // Quad NW Desk (-7.20, 5.30, h=0.76)
      { id: "cassette_tape", x: -7.68, z: 5.48, yaw: -0.2, surfaceY: 0.76 },
      { id: "game_cartridge", x: -7.20, z: 5.48, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: -6.72, z: 5.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -7.30, z: 5.10, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_lamp", x: -6.72, z: 5.10, yaw: -0.1, surfaceY: 0.76 },
      // Quad NE Desk (-4.00, 5.30, h=0.76)
      { id: "battery_pack", x: -4.48, z: 5.48, yaw: 0.2, surfaceY: 0.76 },
      { id: "trial_cd", x: -4.00, z: 5.48, yaw: -0.1, surfaceY: 0.76 },
      { id: "ramen_cup", x: -3.52, z: 5.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "donut_box", x: -4.34, z: 5.10, yaw: 0.15, surfaceY: 0.76 },
      { id: "desk_phone", x: -3.62, z: 5.10, yaw: -0.2, surfaceY: 0.76 },
      // Central Quad Tower File Cabinet (-5.60, 6.80, h=1.24)
      { id: "lava_lamp", x: -5.60, z: 6.80, yaw: 0.1, surfaceY: 1.24 },
      // Perimeter West Desk (-10.60, 5.30, h=0.76)
      { id: "paperclip_pile", x: -11.08, z: 5.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "sticky_note", x: -10.60, z: 5.48, yaw: 0.15, surfaceY: 0.76 },
      { id: "coffee_mug", x: -10.12, z: 5.48, yaw: -0.3, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -10.70, z: 5.10, yaw: 0.0, surfaceY: 0.76 },
      { id: "stapler", x: -10.12, z: 5.10, yaw: 0.1, surfaceY: 0.76 },
      // Perimeter East Desk (-1.00, 8.30, h=0.76)
      { id: "trial_cd", x: -1.46, z: 8.48, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: -1.00, z: 8.48, yaw: 0.0, surfaceY: 0.76 },
      { id: "ramen_cup", x: -0.54, z: 8.48, yaw: -0.2, surfaceY: 0.76 },
      { id: "desk_phone", x: -1.36, z: 8.10, yaw: 0.15, surfaceY: 0.76 },
      { id: "donut_box", x: -0.70, z: 8.10, yaw: -0.1, surfaceY: 0.76 },
      // North Desk #1 (-7.20, 2.35, h=0.76)
      { id: "floppy_disk", x: -7.68, z: 2.54, yaw: -0.2, surfaceY: 0.76 },
      { id: "mouse_ball", x: -7.20, z: 2.54, yaw: 0.1, surfaceY: 0.76 },
      { id: "soda_can", x: -6.72, z: 2.54, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_phone", x: -7.64, z: 2.16, yaw: 0.15, surfaceY: 0.76 },
      { id: "magazine_pile", x: -6.96, z: 2.16, yaw: -0.1, surfaceY: 0.76 },
      // North Desk #2 (-4.00, 2.35, h=0.76)
      { id: "exposure_buck", x: -4.48, z: 2.54, yaw: 0.2, surfaceY: 0.76 },
      { id: "game_cartridge", x: -4.00, z: 2.54, yaw: -0.15, surfaceY: 0.76 },
      { id: "vhs_tape", x: -3.52, z: 2.54, yaw: 0.1, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -4.04, z: 2.16, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_lamp", x: -3.50, z: 2.16, yaw: -0.3, surfaceY: 0.76 },
      // Zone 1 Architect Drafting Table Annex (-10.50, 2.35, x:-11.425..-9.575, z:1.825..2.875, h=0.88!)
      { id: "desk_lamp", x: -11.10, z: 2.08, yaw: 0.15, surfaceY: 0.88 },
      { id: "printer_inkjet", x: -10.50, z: 2.10, yaw: 0.0, surfaceY: 0.88 },
      { id: "lava_lamp", x: -9.88, z: 2.08, yaw: -0.1, surfaceY: 0.88 },
      { id: "paperclip_pile", x: -11.00, z: 2.62, yaw: 0.2, surfaceY: 0.88 },
      { id: "donut_box", x: -10.38, z: 2.60, yaw: -0.1, surfaceY: 0.88 },
      { id: "tamagotchi", x: -9.82, z: 2.62, yaw: 0.15, surfaceY: 0.88 },
      // Climbable 1.24m North File Cabinet Summit (-1.90, 2.35, h=1.24)
      { id: "playdebt_console", x: -1.90, z: 2.35, yaw: 0.1, surfaceY: 1.24 },
      // Reception Counter (0.50, 12.10, h=0.86) + 3 Shakeable Bookshelves
      { id: "desk_phone", x: -0.15, z: 12.05, yaw: Math.PI, surfaceY: 0.86 },
      { id: "stapler", x: 0.50, z: 12.05, yaw: -0.2, surfaceY: 0.86 },
      { id: "paperclip_pile", x: 1.05, z: 12.15, yaw: 0.15, surfaceY: 0.86 },
      { id: "coffee_mug", x: 1.40, z: 11.95, yaw: 0.3, surfaceY: 0.86 },
      { id: "penny_coin", x: -12.60, z: 4.90, yaw: 0.0, surfaceY: 0.65 },
      { id: "cassette_tape", x: -12.60, z: 5.30, yaw: 0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -12.60, z: 5.70, yaw: -0.1, surfaceY: 1.05 },
      { id: "sticky_note", x: -12.60, z: 11.00, yaw: 0.1, surfaceY: 0.65 },
      { id: "trial_cd", x: -12.60, z: 11.40, yaw: -0.2, surfaceY: 0.65 },
      { id: "magazine_pile", x: -12.60, z: 11.80, yaw: 0.15, surfaceY: 1.05 },
      { id: "battery_pack", x: 1.85, z: 2.00, yaw: 0.1, surfaceY: 0.65 },
      { id: "soda_can", x: 1.85, z: 2.40, yaw: 0.0, surfaceY: 0.65 },
      { id: "rent_bill", x: 1.85, z: 2.80, yaw: -0.15, surfaceY: 1.05 },

      // --- Zone 1 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Waiting Coffee Table (-7.20, 10.60, underClearance: 0.34)
      { id: "paperclip_pile", x: -7.56, z: 10.60, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -7.20, z: 10.60, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -6.82, z: 10.60, yaw: 0.15, surfaceY: 0, underHost: true },
      // Under Quad SW Desk (-7.20, 8.30, underClearance: 0.66)
      { id: "pc_tower", x: -7.62, z: 8.30, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -7.18, z: 8.30, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -6.76, z: 8.30, yaw: -0.1, surfaceY: 0, underHost: true },
      // Under Quad SE Desk (-4.00, 8.30, underClearance: 0.66)
      { id: "pc_tower", x: -4.42, z: 8.30, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -3.96, z: 8.30, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -3.56, z: 8.30, yaw: -0.2, surfaceY: 0, underHost: true },
      // Under Quad NW Desk (-7.20, 5.30, underClearance: 0.66)
      { id: "game_cartridge", x: -7.52, z: 5.30, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -6.88, z: 5.30, yaw: -0.15, surfaceY: 0, underHost: true },
      // Under Quad NE Desk (-4.00, 5.30, underClearance: 0.66)
      { id: "donut_box", x: -4.34, z: 5.30, yaw: 0.12, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -3.66, z: 5.30, yaw: -0.2, surfaceY: 0, underHost: true },
      // Under Architect Drafting Table Annex (-10.50, 2.35, underClearance: 0.74)
      { id: "pc_tower", x: -11.00, z: 2.35, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "printer_inkjet", x: -10.00, z: 2.35, yaw: 0.08, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -10.50, z: 2.08, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: -10.50, z: 2.38, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -10.50, z: 2.64, yaw: -0.15, surfaceY: 0, underHost: true },

      // --- Zone 1 Floor Breadcrumbs & Bullpen Clutter ---
      { id: "paperclip_pile", x: -4.85, z: 11.35, yaw: 0.0 },
      { id: "tamagotchi", x: -4.45, z: 11.15, yaw: -0.2 },
      { id: "cassette_tape", x: -4.00, z: 11.00, yaw: 0.15 },
      { id: "penny_coin", x: -3.20, z: 11.35, yaw: 0.1 },
      { id: "sticky_note", x: -2.40, z: 11.35, yaw: -0.2 },
      { id: "floppy_disk", x: -1.60, z: 11.35, yaw: 0.15 },
      { id: "sticky_note", x: 1.05, z: 7.45, yaw: 0.1 },
      { id: "floppy_disk", x: 1.45, z: 7.20, yaw: -0.2 },
      { id: "magazine_pile", x: 1.45, z: 7.80, yaw: 0.15 },
      { id: "coffee_mug", x: 1.82, z: 7.45, yaw: 0.3 },
      { id: "trash_bin", x: -11.40, z: 3.65, yaw: 0.15 },
      { id: "trash_bin", x: -11.40, z: 8.65, yaw: 0.1 },
      { id: "trash_bin", x: 0.60, z: 9.65, yaw: -0.15 },
      { id: "sneaker", x: -8.60, z: 10.60, yaw: -0.2 },
      { id: "sneaker", x: -9.40, z: 9.40, yaw: 0.25 },
      { id: "textbook", x: -9.20, z: 3.45, yaw: -0.3 },
      { id: "textbook", x: -10.60, z: 3.65, yaw: 0.1 },
      { id: "ramen_cup", x: -10.60, z: 8.20, yaw: 0.1 },
      { id: "soda_can", x: 0.80, z: 2.40, yaw: 0.0 },

      // --- Zone 2 Elevated: Copy Boardroom Table (0.76) + Butcher-Block Island (0.86) + 2 Dining (0.72) + Counter (0.86) + Coffee Table (0.42) + Bookshelves ---
      // Copy Room Boardroom Conference Table (5.60, 3.40, x:4.20..7.00, z:2.72..4.08, h=0.76!)
      { id: "donut_box", x: 4.75, z: 3.12, yaw: 0.1, surfaceY: 0.76 },
      { id: "printer_inkjet", x: 5.60, z: 3.12, yaw: 0.0, surfaceY: 0.76 },
      { id: "desk_lamp", x: 6.48, z: 3.12, yaw: -0.2, surfaceY: 0.76 },
      { id: "paperclip_pile", x: 4.70, z: 3.70, yaw: 0.15, surfaceY: 0.76 },
      { id: "coffee_mug", x: 5.25, z: 3.70, yaw: 0.3, surfaceY: 0.76 },
      { id: "desk_phone", x: 5.90, z: 3.70, yaw: -0.1, surfaceY: 0.76 },
      { id: "tamagotchi", x: 6.50, z: 3.70, yaw: 0.2, surfaceY: 0.76 },
      // Butcher-Block Island (7.80, 8.60, x:6.95..8.65, z:7.925..9.275, h=0.86)
      { id: "donut_box", x: 7.46, z: 8.36, yaw: 0.1, surfaceY: 0.86 },
      { id: "microwave", x: 8.16, z: 8.36, yaw: 0.0, surfaceY: 0.86 },
      { id: "coffee_mug", x: 7.26, z: 8.94, yaw: -0.3, surfaceY: 0.86 },
      { id: "soda_can", x: 7.80, z: 8.96, yaw: 0.0, surfaceY: 0.86 },
      { id: "ramen_cup", x: 8.28, z: 8.94, yaw: 0.2, surfaceY: 0.86 },
      // West Dining Table #1 (5.00, 8.60, h=0.72)
      { id: "pizza_box", x: 5.00, z: 8.60, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 4.62, z: 8.24, yaw: 0.0, surfaceY: 0.72 },
      { id: "ramen_cup", x: 5.38, z: 8.94, yaw: 0.3, surfaceY: 0.72 },
      { id: "coffee_mug", x: 4.62, z: 8.94, yaw: -0.2, surfaceY: 0.72 },
      // South Dining Table #2 (5.00, 11.40, h=0.72)
      { id: "donut_box", x: 5.00, z: 11.40, yaw: -0.15, surfaceY: 0.72 },
      { id: "coffee_mug", x: 4.62, z: 11.74, yaw: 0.4, surfaceY: 0.72 },
      { id: "soda_can", x: 5.38, z: 11.06, yaw: -0.2, surfaceY: 0.72 },
      { id: "playdebt_console", x: 5.36, z: 11.72, yaw: 0.1, surfaceY: 0.72 },
      // Breakroom Counter (7.80, 12.20, h=0.86)
      { id: "microwave", x: 7.10, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "microwave", x: 8.40, z: 12.20, yaw: Math.PI, surfaceY: 0.86 },
      { id: "coffee_mug", x: 7.75, z: 12.05, yaw: 0.2, surfaceY: 0.86 },
      // Breakroom Lounge Coffee Table (10.60, 8.60, yaw:PI/2, x:10.19..11.01, z:7.90..9.30, h=0.42)
      { id: "pizza_box", x: 10.60, z: 8.60, yaw: 0.08, surfaceY: 0.42 },
      { id: "soda_can", x: 10.60, z: 8.12, yaw: 0.0, surfaceY: 0.42 },
      { id: "ramen_cup", x: 10.60, z: 9.06, yaw: 0.2, surfaceY: 0.42 },
      // Copy & Breakroom Bookshelves
      { id: "floppy_disk", x: 4.20, z: 1.35, yaw: 0.1, surfaceY: 0.65 },
      { id: "stapler", x: 4.60, z: 1.35, yaw: -0.2, surfaceY: 0.65 },
      { id: "rent_bill", x: 5.00, z: 1.35, yaw: 0.15, surfaceY: 1.05 },
      { id: "coffee_mug", x: 12.60, z: 10.20, yaw: 0.1, surfaceY: 0.65 },
      { id: "ramen_cup", x: 12.60, z: 10.60, yaw: -0.2, surfaceY: 0.65 },
      { id: "magazine_pile", x: 12.60, z: 11.00, yaw: 0.15, surfaceY: 1.05 },

      // --- Zone 2 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Copy Room Boardroom Table (5.60, 3.40, underClearance: 0.64)
      { id: "pc_tower", x: 4.65, z: 3.40, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "printer_inkjet", x: 6.55, z: 3.40, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "donut_box", x: 5.60, z: 3.10, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: 5.20, z: 3.68, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: 5.65, z: 3.68, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: 6.10, z: 3.68, yaw: 0.1, surfaceY: 0, underHost: true },
      // Under West Dining #1 (5.00, 8.60, underClearance: 0.64)
      { id: "donut_box", x: 4.72, z: 8.60, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "shopping_basket", x: 5.28, z: 8.60, yaw: -0.2, surfaceY: 0, underHost: true },
      // Under South Dining #2 (5.00, 11.40, underClearance: 0.64)
      { id: "cassette_tape", x: 4.74, z: 11.40, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: 5.26, z: 11.40, yaw: -0.1, surfaceY: 0, underHost: true },

      // --- Zone 2 Floor Vignettes ---
      { id: "copy_machine", x: 8.60, z: 2.00, yaw: 0.0 },
      { id: "copy_machine", x: 11.80, z: 3.20, yaw: -Math.PI / 2 },
      { id: "cardboard_box", x: 10.40, z: 1.80, yaw: 0.08 },
      { id: "cardboard_box", x: 11.80, z: 1.80, yaw: -0.06 },
      { id: "trash_bin", x: 7.30, z: 1.85, yaw: 0.2 },
      { id: "sticky_note", x: 8.20, z: 3.35, yaw: 0.2 },
      { id: "rent_bill", x: 8.85, z: 3.45, yaw: -0.15 },
      { id: "magazine_pile", x: 7.55, z: 3.35, yaw: 0.1 },
      { id: "vending_machine", x: 12.0, z: 7.4, yaw: -Math.PI / 2 },
      { id: "water_cooler", x: 3.6, z: 6.2, yaw: 0.0 },
      { id: "trash_bin", x: 10.8, z: 12.1, yaw: Math.PI },
      { id: "office_chair", x: 3.6, z: 8.6, yaw: Math.PI / 2 },
      { id: "office_chair", x: 3.6, z: 11.4, yaw: Math.PI / 2 },
      { id: "boombox", x: 9.6, z: 12.0, yaw: -0.3 },

      // --- Zone 3 Elevated: CEO Boardroom Conference Table + Panoramic Skyway (6 Bridged Desks + Coffee Table + TV Console + Bookshelves) ---
      // CEO Boardroom Conference Table (0.00, -5.70, x:-1.40..1.40, z:-6.38..-5.02, h=0.76!)
      { id: "desk_lamp", x: -1.02, z: -5.98, yaw: 0.15, surfaceY: 0.76 },
      { id: "donut_box", x: -0.36, z: -5.98, yaw: -0.1, surfaceY: 0.76 },
      { id: "printer_inkjet", x: 0.36, z: -5.98, yaw: 0.0, surfaceY: 0.76 },
      { id: "lava_lamp", x: 1.04, z: -5.98, yaw: 0.2, surfaceY: 0.76 },
      { id: "paperclip_pile", x: -0.96, z: -5.36, yaw: -0.2, surfaceY: 0.76 },
      { id: "desk_phone", x: -0.32, z: -5.36, yaw: 0.1, surfaceY: 0.76 },
      { id: "coffee_mug", x: 0.34, z: -5.36, yaw: -0.3, surfaceY: 0.76 },
      { id: "tamagotchi", x: 0.96, z: -5.36, yaw: 0.15, surfaceY: 0.76 },
      // Assistant Desk #1 (-4.80, -2.60, h=0.76)
      { id: "crt_monitor", x: -4.95, z: -2.74, yaw: 0, surfaceY: 0.76 },
      { id: "keyboard_90s", x: -4.60, z: -2.38, yaw: 0, surfaceY: 0.76 },
      { id: "desk_lamp", x: -5.40, z: -2.55, yaw: 0.1, surfaceY: 0.76 },
      { id: "coffee_mug", x: -4.20, z: -2.42, yaw: -0.2, surfaceY: 0.76 },
      // Assistant Desk #2 (-1.80, -2.60, h=0.76)
      { id: "crt_monitor", x: -1.95, z: -2.74, yaw: 0, surfaceY: 0.76 },
      { id: "playdebt_console", x: -1.60, z: -2.38, yaw: 0.1, surfaceY: 0.76 },
      { id: "stapler", x: -2.40, z: -2.46, yaw: -0.2, surfaceY: 0.76 },
      { id: "soda_can", x: -1.20, z: -2.44, yaw: 0.0, surfaceY: 0.76 },
      // West Overlook Desk #5 (-4.80, -5.60, yaw:PI/2, x:-5.22..-4.38, z:-6.40..-4.80, h=0.76)
      { id: "boombox", x: -4.80, z: -5.24, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "coffee_mug", x: -4.80, z: -5.80, yaw: 0.2, surfaceY: 0.76 },
      { id: "lava_lamp", x: -4.80, z: -6.16, yaw: -0.1, surfaceY: 0.76 },
      // West Overlook Desk #6 (-4.80, -8.80, yaw:PI/2, x:-5.22..-4.38, z:-9.60..-8.00, h=0.76)
      { id: "printer_inkjet", x: -4.80, z: -8.46, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "desk_phone", x: -4.80, z: -9.04, yaw: Math.PI / 2, surfaceY: 0.76 },
      { id: "stapler", x: -4.80, z: -9.40, yaw: 0.1, surfaceY: 0.76 },
      // East Overlook Desk #3 (4.60, -5.80, yaw:-PI/2, x:4.18..5.02, z:-6.60..-5.00, h=0.76)
      { id: "boombox", x: 4.60, z: -5.44, yaw: -Math.PI / 2, surfaceY: 0.76 },
      { id: "soda_can", x: 4.60, z: -6.00, yaw: 0.0, surfaceY: 0.76 },
      { id: "donut_box", x: 4.60, z: -6.34, yaw: 0.15, surfaceY: 0.76 },
      // East Overlook Desk #4 (4.60, -9.20, yaw:-PI/2, x:4.18..5.02, z:-10.00..-8.40, h=0.76)
      { id: "crt_monitor", x: 4.60, z: -8.84, yaw: -Math.PI / 2, surfaceY: 0.76 },
      { id: "playdebt_console", x: 4.60, z: -9.42, yaw: -Math.PI / 2, surfaceY: 0.76 },
      { id: "desk_lamp", x: 4.60, z: -9.78, yaw: -0.2, surfaceY: 0.76 },
      // Executive Coffee Table (7.20, -6.20, yaw:PI/2, h=0.42) + TV Console (7.20, -8.50, h=0.56)
      { id: "magazine_pile", x: 7.20, z: -6.20, yaw: 0.0, surfaceY: 0.42 },
      { id: "coffee_mug", x: 7.20, z: -5.74, yaw: 0.3, surfaceY: 0.42 },
      { id: "rent_bill", x: 7.20, z: -6.66, yaw: -0.2, surfaceY: 0.42 },
      { id: "crt_monitor", x: 7.20, z: -8.50, yaw: 0, surfaceY: 0.56 },
      { id: "desk_phone", x: 6.74, z: -8.50, yaw: 0.1, surfaceY: 0.56 },
      { id: "lava_lamp", x: 7.66, z: -8.50, yaw: -0.2, surfaceY: 0.56 },
      // CEO Credenza Bookshelves
      { id: "vhs_tape", x: -1.98, z: -12.50, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -1.22, z: -12.50, yaw: -0.1, surfaceY: 1.05 },
      { id: "coffee_mug", x: 1.22, z: -12.50, yaw: 0.2, surfaceY: 0.65 },
      { id: "rent_bill", x: 1.98, z: -12.50, yaw: -0.15, surfaceY: 1.05 },

      // --- Zone 3 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under CEO Boardroom Conference Table (0.00, -5.70, underClearance: 0.64!)
      { id: "pc_tower", x: -0.98, z: -5.94, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "pc_tower", x: 0.98, z: -5.94, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "printer_inkjet", x: 0.00, z: -5.96, yaw: 0.05, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -0.92, z: -5.36, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "lava_lamp", x: 0.94, z: -5.36, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -0.36, z: -5.36, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: 0.06, z: -5.36, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: 0.46, z: -5.36, yaw: 0.1, surfaceY: 0, underHost: true },
      // Under Assistant Desk #1 (-4.80, -2.60, underClearance: 0.66)
      { id: "pc_tower", x: -5.18, z: -2.60, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -4.44, z: -2.60, yaw: 0.2, surfaceY: 0, underHost: true },

      // --- Zone 3 Floor Climax Vignettes ---
      { id: "executive_desk", x: 0.0, z: -9.6, yaw: 0.0 },
      { id: "executive_desk", x: -9.2, z: -8.2, yaw: 0.0 },
      { id: "copy_machine", x: -11.8, z: -2.4, yaw: Math.PI / 2 },
      { id: "water_cooler", x: -11.8, z: -5.2, yaw: Math.PI / 2 },
      { id: "vending_machine", x: -11.8, z: -10.8, yaw: Math.PI / 4 },
      { id: "vending_machine", x: 11.8, z: -2.6, yaw: -Math.PI / 2 },
      { id: "crt_tv", x: 10.6, z: -11.2, yaw: -0.4 },
      { id: "nightstand", x: -2.8, z: -10.8, yaw: 0.0 },
      { id: "nightstand", x: 2.8, z: -10.8, yaw: 0.0 },
      { id: "office_chair", x: 0.0, z: -11.4, yaw: 0.0 },
      { id: "office_chair", x: -9.2, z: -5.6, yaw: 0.0 },
      { id: "trash_bin", x: 2.2, z: -9.6, yaw: 0.15 },
      { id: "desk_phone", x: 0.0, z: -7.6, yaw: 0.0 },
    ],
    zoneSpawns: [
      // Zone 1: Bullpen perimeter micro scatter (128 items)
      { bounds: [-11.8, 1.4, 1.8, 11.8], items: [
        ["sticky_note", 11], ["paperclip_pile", 11], ["penny_coin", 10], ["tamagotchi", 8],
        ["floppy_disk", 9], ["cassette_tape", 8], ["battery_pack", 7], ["game_cartridge", 7],
        ["exposure_buck", 8], ["trial_cd", 7], ["mouse_ball", 6], ["stapler", 6],
        ["coffee_mug", 6], ["soda_can", 5], ["magazine_pile", 5], ["desk_phone", 3],
        ["rent_bill", 4], ["donut_box", 4], ["vhs_tape", 3],
      ]},
      // Zone 2: Copy Room & Breakroom (54 items)
      { bounds: [3.2, 11.0, 2.0, 11.4], items: [
        ["paperclip_pile", 5], ["coffee_mug", 6], ["soda_can", 6], ["ramen_cup", 6],
        ["donut_box", 5], ["desk_lamp", 3], ["magazine_pile", 4], ["shopping_basket", 3],
        ["printer_inkjet", 3], ["pizza_box", 3], ["trash_bin", 3], ["cardboard_box", 3],
        ["crt_monitor", 2], ["playdebt_console", 2],
      ]},
      // Zone 3: CEO Corner Office (62 items)
      { bounds: [-11.2, 11.2, -11.6, -1.4], items: [
        ["paperclip_pile", 4], ["tamagotchi", 4], ["cassette_tape", 4], ["magazine_pile", 4],
        ["rent_bill", 4], ["donut_box", 4], ["desk_lamp", 4], ["lava_lamp", 4],
        ["desk_phone", 3], ["textbook", 3], ["printer_inkjet", 3], ["pc_tower", 3],
        ["cardboard_box", 3], ["crt_monitor", 3], ["boombox", 3], ["office_chair", 4],
        ["water_cooler", 3], ["crt_tv", 2], ["nightstand", 1], ["copy_machine", 1],
      ]},
    ],
  },

  // =========================================================================
  // MAP 3: DEAD STRIP MALL '99 — PYRAMID, CANOPY KIOSK TUNNELS & SKYWAY!
  // (18cm -> 140cm Quota, 200cm S-Rank, 240s — devour Fountain & 1994 Sedans!)
  // =========================================================================
  {
    id: "mall",
    title: "3. DEAD STRIP MALL '99",
    shortTitle: "MALL 18→140cm",
    subtitle: "Roll UNDER the Promo Table & 2 Walk-Under Atrium Canopy Kiosks for hidden stashes -> scale the 3-Tier Pyramid & 148cm Canopy Rooftops -> devour 1994 Lease Sedans!",
    halfSize: 14.0,
    wallHeight: 5.2,
    startRadius: 0.09, // 18 cm start!
    targetDiameter: 1.40,
    sRankDiameter: 2.00,
    durationSec: 240,
    skyColor: 0x1c1828,
    fogColor: 0x201d2e,
    fogNear: 14,
    fogFar: 42,
    baseFloorTex: "mall_floor",
    outerWallTex: "mall_wall",
    spawn: { x: -7.4, z: 10.6 },
    floorPatches: [
      { x: 6.6, z: 7.0, w: 14.6, d: 13.8, tex: "kitchen_floor", rx: 5, ry: 5 },
      { x: 0.0, z: -7.0, w: 27.8, d: 13.8, tex: "office_floor", rx: 8, ry: 4 },
    ],
    rugs: [
      { x: -7.4, z: 6.8, w: 6.6, d: 6.6, tex: "rug_accent" },
      { x: 6.4, z: 6.4, w: 6.6, d: 6.6, tex: "rug_accent" },
      { x: 12.2, z: 6.4, w: 2.8, d: 7.4, tex: "rug_accent" },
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
      // Zone 1 Centerpiece: 3-Tier Octagonal New Releases Pyramid + Promo Boardroom Table + Display Tables + Checkout & 4 VHS Racks (11)
      { type: "display_pyramid", x: -7.40, z: 6.80, yaw: 0 },
      { type: "study_desk", x: -10.80, z: 6.80, yaw: Math.PI / 2 },
      { type: "study_desk", x: -4.00, z: 6.80, yaw: -Math.PI / 2 },
      { type: "conference_table", x: -4.00, z: 9.60, yaw: 0 },
      { type: "kitchen_counter", x: -10.80, z: 10.60, yaw: Math.PI / 2 },
      { type: "coffee_table", x: -4.00, z: 12.20, yaw: 0 },
      { type: "vhs_shelf", x: -10.80, z: 2.40, yaw: 0 },
      { type: "vhs_shelf", x: -4.40, z: 2.40, yaw: 0 },
      { type: "vhs_shelf", x: -12.90, z: 6.80, yaw: Math.PI / 2 },
      { type: "vhs_shelf", x: -7.40, z: 13.20, yaw: 0 },
      { type: "tv_stand", x: -7.40, z: 1.00, yaw: 0 },

      // Zone 2 Centerpiece: Grand Mall Fountain Atrium + Walk-Under Atrium Canopy Kiosk #2 (1.48m Roof / 0.92m Tunnel!) + Food Court Sky-Ring (14)
      { type: "mall_fountain", x: 6.40, z: 6.40, yaw: 0 },
      { type: "mall_arch_kiosk", x: 10.40, z: 11.95, yaw: 0 },
      { type: "mall_bench", x: 6.40, z: 4.15, yaw: 0 },
      { type: "mall_bench", x: 6.40, z: 8.65, yaw: Math.PI },
      { type: "potted_plant", x: 4.50, z: 4.50, yaw: 0 },
      { type: "potted_plant", x: 8.30, z: 8.30, yaw: 0 },
      { type: "dining_table", x: 2.40, z: 3.80, yaw: 0 },
      { type: "dining_table", x: 2.40, z: 8.80, yaw: 0 },
      { type: "coffee_table", x: 2.40, z: 11.40, yaw: 0 },
      { type: "dining_table", x: 6.40, z: 11.20, yaw: 0 },
      { type: "kitchen_counter", x: 6.40, z: 13.10, yaw: Math.PI },
      { type: "dining_table", x: 10.40, z: 8.80, yaw: 0 },
      { type: "dining_table", x: 10.40, z: 3.80, yaw: 0 },
      { type: "coffee_table", x: 10.40, z: 1.40, yaw: 0 },

      // Zone 3 Centerpiece: Continuous 18m Storefront Over-and-Under Skyway (Walk-Under Atrium Canopy Kiosk #1 + Drafting Table + Loading Dock + Terraces) (10 — total 35)
      { type: "mall_arch_kiosk", x: 2.40, z: -2.40, yaw: 0 },
      { type: "drafting_table", x: 6.00, z: -2.40, yaw: 0 },
      { type: "kitchen_counter", x: -1.60, z: -2.40, yaw: 0 },
      { type: "dining_table", x: -4.80, z: -2.40, yaw: 0 },
      { type: "dining_table", x: -8.40, z: -2.40, yaw: 0 },
      { type: "dining_table", x: 8.60, z: -2.40, yaw: 0 },
      { type: "mall_bench", x: -11.40, z: -1.10, yaw: 0 },
      { type: "mall_bench", x: 11.60, z: -1.10, yaw: 0 },
      { type: "potted_plant", x: 0.00, z: -1.10, yaw: 0 },
      { type: "potted_plant", x: 6.20, z: -1.10, yaw: 0 },
    ],
    ramps: [
      // --- Zone 1: 3-Tier NEW RELEASES Pyramid Shrine, Promo Boardroom & Display Bridges ---
      // 1. Skateboard climb: Spawn floor -> Display Pyramid Tier 1 (0 -> 0.38)
      { x: -7.40, z: 8.55, w: 0.90, d: 1.40, lowY: 0.0, highY: 0.38, dir: "-z", visual: "skateboard" },
      // 2. Book Steps climb: Back Aisle floor -> Display Pyramid Tier 1 (0 -> 0.38)
      { x: -7.40, z: 5.05, w: 0.96, d: 1.40, lowY: 0.0, highY: 0.38, dir: "+z", visual: "book_steps" },
      // 3. Ruler Sky-Bridge: Pyramid Tier 2 (0.76) <-> West Promo Display Table (0.76)
      { x: -9.25, z: 6.80, w: 2.26, d: 0.90, lowY: 0.76, highY: 0.76, dir: "-x", isBridge: true, visual: "ruler" },
      // 4. Ruler Sky-Bridge: Pyramid Tier 2 (0.76) <-> East New Releases Display Table (0.76)
      { x: -5.55, z: 6.80, w: 2.26, d: 0.90, lowY: 0.76, highY: 0.76, dir: "+x", isBridge: true, visual: "ruler" },
      // 5. Binder step-up: West Display Table (0.76) -> POS Checkout Counter (0.86)
      { x: -10.80, z: 8.50, w: 0.84, d: 1.80, lowY: 0.76, highY: 0.86, dir: "+z", visual: "binder" },
      // 6. Ironing Board climb: Video Store floor -> POS Checkout Counter (0 -> 0.86)
      { x: -9.42, z: 11.10, w: 1.90, d: 0.90, lowY: 0.0, highY: 0.86, dir: "-x", visual: "ironing_board" },
      // 7. Skateboard climb: Video Store floor -> Bargain Coffee Table (0 -> 0.42)
      { x: -5.40, z: 12.20, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x", visual: "skateboard" },
      // 8. Book Steps step-up: Bargain Coffee Table (0.42) -> Video Promo Conference Table (0.76!)
      { x: -4.00, z: 11.035, w: 0.96, d: 1.51, lowY: 0.42, highY: 0.76, dir: "-z", visual: "book_steps" },
      // 9. Ruler Sky-Bridge: Promo Conference Table (0.76) <-> East Display Table (0.76!)
      { x: -4.00, z: 8.26, w: 0.84, d: 1.32, lowY: 0.76, highY: 0.76, dir: "-z", isBridge: true, visual: "ruler" },

      // --- Zone 2: Elevated Food Court Sky-Ring + 148cm Atrium Canopy Kiosk Summit ---
      // 10. Skateboard climb: Atrium floor -> SW Food Court Coffee Table (0 -> 0.42)
      { x: 1.00, z: 11.40, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x", visual: "skateboard" },
      // 11. Book Steps step-up: SW Coffee Table (0.42) -> West Dining Table #2 (0.72)
      { x: 2.40, z: 10.21, w: 0.96, d: 1.56, lowY: 0.42, highY: 0.72, dir: "-z", visual: "book_steps" },
      // 12. Ruler Sky-Bridge (West Ring): West Dining #1 <-> West Dining #2 (0.72 -> 0.72)
      { x: 2.40, z: 6.30, w: 0.96, d: 3.74, lowY: 0.72, highY: 0.72, dir: "+z", isBridge: true, visual: "ruler" },
      // 13. Book Steps climb: Food Court floor -> South Dining Table #3 (0 -> 0.72)
      { x: 4.92, z: 11.20, w: 1.70, d: 0.96, lowY: 0.0, highY: 0.72, dir: "+x", visual: "book_steps" },
      // 14. Binder step-up: South Dining #3 (0.72) -> Food Court Service Counter (0.86)
      { x: 6.40, z: 12.25, w: 0.96, d: 0.84, lowY: 0.72, highY: 0.86, dir: "+z", visual: "binder" },
      // 15. Skateboard climb: North Arcade floor -> NE Arcade Coffee Table (0 -> 0.42)
      { x: 9.00, z: 1.40, w: 1.40, d: 0.82, lowY: 0.0, highY: 0.42, dir: "+x", visual: "skateboard" },
      // 16. Book Steps step-up: NE Arcade Coffee Table (0.42) -> East Dining #5 (0.72)
      { x: 10.40, z: 2.49, w: 0.96, d: 1.36, lowY: 0.42, highY: 0.72, dir: "+z", visual: "book_steps" },
      // 17. Ruler Sky-Bridge (East Ring): East Dining #5 <-> East Dining #4 (0.72 -> 0.72)
      { x: 10.40, z: 6.30, w: 0.96, d: 3.74, lowY: 0.72, highY: 0.72, dir: "+z", isBridge: true, visual: "ruler" },
      // 18. Ironing Board summit climb: East Dining #4 (0.72) -> Atrium Canopy Kiosk #2 Rooftop (1.48!)
      { x: 10.40, z: 10.24, w: 0.90, d: 1.62, lowY: 0.72, highY: 1.48, dir: "+z", visual: "ironing_board" },

      // --- Zone 3: Continuous Storefront Over-and-Under Canopy Skyway & Pallet Docks ---
      // 19. Pallet ramp: Parking Lot -> Central Loading Dock (0 -> 0.86)
      { x: -1.60, z: -3.655, w: 1.15, d: 1.65, lowY: 0.0, highY: 0.86, dir: "+z", visual: "pallet" },
      // 20. Pallet ramp: Parking Lot -> West Storefront Terrace Platform (0 -> 0.72)
      { x: -4.80, z: -3.755, w: 1.15, d: 1.45, lowY: 0.0, highY: 0.72, dir: "+z", visual: "pallet" },
      // 21. Binder step-up: West Terrace Platform (0.72) -> Central Loading Dock (0.86)
      { x: -3.485, z: -2.40, w: 1.37, d: 0.86, lowY: 0.72, highY: 0.86, dir: "+x", visual: "binder" },
      // 22. Ruler Sky-Bridge: West Terrace Platform <-> Far-West Terrace Platform (0.72 -> 0.72)
      { x: -6.60, z: -2.40, w: 2.34, d: 0.96, lowY: 0.72, highY: 0.72, dir: "-x", isBridge: true, visual: "ruler" },
      // 23. Ironing Board summit climb: Central Loading Dock (0.86) -> Plaza Atrium Canopy Kiosk #1 Rooftop (1.48!)
      { x: 0.375, z: -2.40, w: 1.55, d: 0.84, lowY: 0.86, highY: 1.48, dir: "+x", visual: "ironing_board" },
      // 24. Pallet ramp: Parking Lot -> East Storefront Terrace Platform (0 -> 0.72)
      { x: 8.60, z: -3.755, w: 1.15, d: 1.45, lowY: 0.0, highY: 0.72, dir: "+z", visual: "pallet" },
      // 25. Binder step-up: East Storefront Terrace (0.72) -> Plaza Drafting Worktable (0.88!)
      { x: 7.4475, z: -2.40, w: 1.045, d: 0.96, lowY: 0.72, highY: 0.88, dir: "-x", visual: "binder" },
      // 26. Ironing Board summit climb: Plaza Drafting Worktable (0.88) -> Plaza Atrium Canopy Kiosk #1 Rooftop (1.48!)
      { x: 4.3625, z: -2.40, w: 1.425, d: 0.96, lowY: 0.88, highY: 1.48, dir: "-x", visual: "ironing_board" },
    ],
    hazards: [
      {
        name: "Mall Security Bot (Fountain Promenade)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: 3.65, z: 2.90 },
          { x: 9.15, z: 2.90 },
          { x: 9.15, z: 9.80 },
          { x: 3.65, z: 9.80 },
        ],
        speed: 1.45,
        colliderRadius: 0.34,
        rollableSize: 1.05,
        growthVolume: 0.030,
        quip: "NO LOITERING WITHOUT PURCHASING!",
      },
      {
        name: "Mall Security Bot (Parking Lot Lane)",
        model: "./assets/models/patrol_hazard.glb",
        texture: "./assets/textures/prop_patrol_bot.png",
        waypoints: [
          { x: -8.0, z: -5.8 },
          { x: 8.0, z: -5.8 },
          { x: 8.0, z: -7.5 },
          { x: -8.0, z: -7.5 },
        ],
        speed: 1.55,
        colliderRadius: 0.34,
        rollableSize: 1.05,
        growthVolume: 0.030,
        quip: "UNAUTHORIZED CART REMOVAL DETECTED!",
      },
    ],
    posters: [
      { x: -7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_vhs", w: 2.8, h: 2.8 },
      { x: 7.5, y: 2.6, z: 13.92, ry: Math.PI, tex: "poster_soda", w: 2.8, h: 2.6 },
      { x: 13.92, y: 2.6, z: 7.0, ry: -Math.PI / 2, tex: "poster_pizza", w: 2.8, h: 2.6 },
    ],
    checkpoints: [
      { name: "FOUNTAIN & CANOPY ATRIUM", x: 6.4, z: 9.8, radius: 2.8, hint: "Dive UNDER the Promo Table & scale the 3-Tier Pyramid to hit ~57 cm and bust Gate 1!" },
      { name: "PLAZA CANOPY SKYWAY", x: 3.0, z: -4.2, radius: 3.0, hint: "Raid under & atop the Atrium Canopy Kiosk to ~92 cm and crash north through the Glass Storefront Exit!" },
      { name: "ROLL UP A 1994 SEDAN!", x: 0.0, z: -10.8, radius: 3.4, hint: "Pass 140 cm Quota -> devour the Mall Fountain (196 cm) & 1994 Lease Sedans (207 cm) for 200 cm S-Rank!" },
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

      // --- Zone 1 Elevated: 3-Tier Pyramid + Promo Boardroom Table + Display Tables + Checkout + Bargain Table + TV + 4 VHS Racks ---
      // Display Pyramid Tier 1 Terrace (-7.40, 6.80, half=1.05, surfaceY: 0.38)
      { id: "arcade_token", x: -8.24, z: 7.62, yaw: 0.1, surfaceY: 0.38 },
      { id: "tamagotchi", x: -6.56, z: 7.62, yaw: -0.1, surfaceY: 0.38 },
      { id: "game_cartridge", x: -8.24, z: 5.98, yaw: 0.2, surfaceY: 0.38 },
      { id: "cassette_tape", x: -6.56, z: 5.98, yaw: -0.2, surfaceY: 0.38 },
      // Display Pyramid Tier 2 Terrace (half=0.72, surfaceY: 0.76)
      { id: "vhs_tape", x: -7.40, z: 7.36, yaw: 0.0, surfaceY: 0.76 },
      { id: "vhs_tape", x: -7.40, z: 6.24, yaw: 0.0, surfaceY: 0.76 },
      { id: "soda_can", x: -7.96, z: 6.80, yaw: 0.1, surfaceY: 0.76 },
      { id: "lava_lamp", x: -6.84, z: 6.80, yaw: -0.1, surfaceY: 0.76 },
      // Display Pyramid Tier 3 CROWN PODIUM (half=0.41, surfaceY: 1.14!)
      { id: "playdebt_console", x: -7.40, z: 6.80, yaw: 0.0, surfaceY: 1.14 },
      // Video Promo Conference Table (-4.00, 9.60, x:-5.40..-2.60, z:8.92..10.28, h=0.76!)
      { id: "lava_lamp", x: -4.96, z: 9.30, yaw: 0.1, surfaceY: 0.76 },
      { id: "playdebt_console", x: -4.26, z: 9.30, yaw: 0.0, surfaceY: 0.76 },
      { id: "donut_box", x: -3.54, z: 9.30, yaw: -0.1, surfaceY: 0.76 },
      { id: "desk_lamp", x: -2.96, z: 9.30, yaw: 0.2, surfaceY: 0.76 },
      { id: "game_cartridge", x: -4.88, z: 9.90, yaw: -0.15, surfaceY: 0.76 },
      { id: "tamagotchi", x: -4.26, z: 9.90, yaw: 0.2, surfaceY: 0.76 },
      { id: "cassette_tape", x: -3.64, z: 9.90, yaw: -0.1, surfaceY: 0.76 },
      { id: "arcade_token", x: -3.04, z: 9.90, yaw: 0.15, surfaceY: 0.76 },
      // West Promo Display Table (-10.80, 6.80, yaw:PI/2, x:-11.22..-10.38, z:6.00..7.60, h=0.76)
      { id: "vhs_tape", x: -10.80, z: 6.26, yaw: 0.1, surfaceY: 0.76 },
      { id: "magazine_pile", x: -10.80, z: 6.80, yaw: 0.0, surfaceY: 0.76 },
      { id: "game_cartridge", x: -10.80, z: 7.32, yaw: -0.2, surfaceY: 0.76 },
      // East New Releases Display Table (-4.00, 6.80, yaw:-PI/2, x:-4.42..-3.58, z:6.00..7.60, h=0.76)
      { id: "vhs_tape", x: -4.00, z: 6.26, yaw: -0.1, surfaceY: 0.76 },
      { id: "playdebt_console", x: -4.00, z: 6.80, yaw: 0.0, surfaceY: 0.76 },
      { id: "soda_can", x: -4.00, z: 7.32, yaw: 0.2, surfaceY: 0.76 },
      // POS Checkout Counter (-10.80, 10.60, yaw:PI/2, x:-11.23..-10.37, z:9.40..11.80, h=0.86)
      { id: "cash_register", x: -10.80, z: 10.60, yaw: Math.PI / 2, surfaceY: 0.86 },
      { id: "desk_phone", x: -10.80, z: 9.85, yaw: Math.PI / 2, surfaceY: 0.86 },
      { id: "vhs_tape", x: -10.80, z: 11.25, yaw: 0.2, surfaceY: 0.86 },
      { id: "paperclip_pile", x: -10.65, z: 11.60, yaw: -0.1, surfaceY: 0.86 },
      // Bargain Coffee Table (-4.00, 12.20, h=0.42)
      { id: "arcade_token", x: -4.42, z: 12.20, yaw: 0.1, surfaceY: 0.42 },
      { id: "game_cartridge", x: -4.14, z: 12.40, yaw: -0.2, surfaceY: 0.42 },
      { id: "cassette_tape", x: -4.14, z: 12.00, yaw: 0.15, surfaceY: 0.42 },
      { id: "playdebt_console", x: -3.62, z: 12.20, yaw: 0.05, surfaceY: 0.42 },
      // Preview TV Stand (-7.40, 1.00, h=0.56)
      { id: "crt_monitor", x: -7.40, z: 1.00, yaw: 0.0, surfaceY: 0.56 },
      { id: "vhs_tape", x: -7.86, z: 1.00, yaw: 0.15, surfaceY: 0.56 },
      { id: "magazine_pile", x: -6.94, z: 1.00, yaw: -0.2, surfaceY: 0.56 },
      // 4 Shakeable VHS Racks (surfaceY: 0.65 & 1.05)
      { id: "vhs_tape", x: -11.50, z: 2.40, yaw: 0.05, surfaceY: 0.65 },
      { id: "trial_cd", x: -10.80, z: 2.40, yaw: -0.1, surfaceY: 0.65 },
      { id: "vhs_tape", x: -10.10, z: 2.40, yaw: 0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -5.10, z: 2.40, yaw: -0.05, surfaceY: 0.65 },
      { id: "arcade_token", x: -4.40, z: 2.40, yaw: 0.2, surfaceY: 0.65 },
      { id: "vhs_tape", x: -3.70, z: 2.40, yaw: -0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -12.90, z: 6.10, yaw: 0.1, surfaceY: 0.65 },
      { id: "magazine_pile", x: -12.90, z: 6.80, yaw: -0.1, surfaceY: 1.05 },
      { id: "vhs_tape", x: -12.90, z: 7.50, yaw: 0.05, surfaceY: 0.65 },
      { id: "vhs_tape", x: -8.10, z: 13.20, yaw: -0.1, surfaceY: 0.65 },
      { id: "cassette_tape", x: -7.40, z: 13.20, yaw: 0.1, surfaceY: 1.05 },
      { id: "arcade_token", x: -6.70, z: 13.20, yaw: -0.15, surfaceY: 0.65 },

      // --- Zone 1 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Video Promo Conference Table (-4.00, 9.60, underClearance: 0.64!)
      { id: "shopping_basket", x: -4.85, z: 9.60, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "donut_box", x: -3.15, z: 9.60, yaw: -0.12, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: -4.26, z: 9.30, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: -3.74, z: 9.30, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -4.26, z: 9.90, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: -3.74, z: 9.90, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -4.00, z: 9.60, yaw: 0.0, surfaceY: 0, underHost: true },
      // Under West Display Table (-10.80, 6.80, underClearance: 0.66)
      { id: "game_cartridge", x: -10.80, z: 6.46, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: -10.80, z: 7.14, yaw: -0.15, surfaceY: 0, underHost: true },
      // Under East Display Table (-4.00, 6.80, underClearance: 0.66)
      { id: "tamagotchi", x: -4.00, z: 6.46, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: -4.00, z: 7.14, yaw: -0.1, surfaceY: 0, underHost: true },
      // Under Bargain Coffee Table (-4.00, 12.20, underClearance: 0.34)
      { id: "arcade_token", x: -4.34, z: 12.20, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "paperclip_pile", x: -3.66, z: 12.20, yaw: -0.15, surfaceY: 0, underHost: true },

      // --- Zone 1 Floor Trails & Clutter ---
      // Trail straight from Spawn (-7.4, 10.6) up Skateboard onto Pyramid Tier 1!
      { id: "arcade_token", x: -7.40, z: 9.85, yaw: 0.0 },
      { id: "tamagotchi", x: -7.15, z: 9.55, yaw: 0.15 },
      { id: "paperclip_pile", x: -7.65, z: 9.55, yaw: -0.2 },
      // East trail toward Gate 1 (-0.8, 7.0)
      { id: "arcade_token", x: -3.05, z: 7.00, yaw: 0.0 },
      { id: "vhs_tape", x: -2.45, z: 7.00, yaw: 0.12 },
      { id: "magazine_pile", x: -1.75, z: 7.00, yaw: -0.18 },
      // Aisle VHS stacks & promo clutter
      { id: "vhs_tape", x: -11.4, z: 3.5, yaw: 0.05 },
      { id: "vhs_tape", x: -10.8, z: 3.5, yaw: -0.08 },
      { id: "vhs_tape", x: -10.2, z: 3.5, yaw: 0.1 },
      { id: "vhs_tape", x: -5.0, z: 3.5, yaw: -0.05 },
      { id: "vhs_tape", x: -4.4, z: 3.5, yaw: 0.12 },
      { id: "vhs_tape", x: -3.8, z: 3.5, yaw: -0.1 },
      { id: "magazine_pile", x: -12.4, z: 9.65, yaw: 0.15 },
      { id: "soda_can", x: -9.5, z: 9.65, yaw: 0.0 },
      { id: "pizza_box", x: -2.4, z: 3.8, yaw: 0.15 },
      { id: "pizza_box", x: -2.0, z: 10.9, yaw: -0.2 },
      { id: "cardboard_box", x: -2.4, z: 5.5, yaw: 0.08 },
      { id: "cardboard_box", x: -2.0, z: 8.4, yaw: -0.1 },
      { id: "shopping_basket", x: -2.4, z: 4.5, yaw: 0.1 },
      { id: "sneaker", x: -12.6, z: 4.0, yaw: 0.25 },
      { id: "textbook", x: -12.6, z: 10.6, yaw: 0.1 },
      { id: "trash_bin", x: -1.8, z: 4.6, yaw: 0.15 },
      { id: "trash_bin", x: -1.8, z: 9.4, yaw: -0.15 },
      { id: "crt_monitor", x: -12.6, z: 1.6, yaw: 0.3 },
      { id: "crt_monitor", x: -2.4, z: 1.6, yaw: -0.2 },

      // --- Zone 2 Elevated: 148cm Atrium Canopy Kiosk #2 + Food Court Sky-Ring (5 Dining + 2 Coffee + Service Counter) ---
      // Atrium Canopy Kiosk #2 Rooftop (10.40, 11.95, x:9.15..11.65, z:11.05..12.85, h=1.48!)
      { id: "boombox", x: 9.68, z: 11.50, yaw: 0.1, surfaceY: 1.48 },
      { id: "lava_lamp", x: 10.40, z: 11.50, yaw: 0.0, surfaceY: 1.48 },
      { id: "playdebt_console", x: 11.12, z: 11.50, yaw: -0.1, surfaceY: 1.48 },
      { id: "donut_box", x: 9.76, z: 12.38, yaw: 0.15, surfaceY: 1.48 },
      { id: "game_cartridge", x: 10.40, z: 12.38, yaw: -0.2, surfaceY: 1.48 },
      { id: "tamagotchi", x: 11.02, z: 12.38, yaw: 0.2, surfaceY: 1.48 },
      { id: "arcade_token", x: 10.40, z: 11.95, yaw: 0.0, surfaceY: 1.48 },
      // West Dining #1 (2.40, 3.80, h=0.72)
      { id: "donut_box", x: 2.40, z: 3.80, yaw: 0.1, surfaceY: 0.72 },
      { id: "soda_can", x: 2.02, z: 3.46, yaw: 0.0, surfaceY: 0.72 },
      { id: "ramen_cup", x: 2.78, z: 4.12, yaw: 0.2, surfaceY: 0.72 },
      { id: "desk_lamp", x: 2.02, z: 4.14, yaw: -0.1, surfaceY: 0.72 },
      { id: "boombox", x: 2.76, z: 3.44, yaw: 0.15, surfaceY: 0.72 },
      // West Dining #2 (2.40, 8.80, h=0.72)
      { id: "pizza_box", x: 2.40, z: 8.80, yaw: -0.12, surfaceY: 0.72 },
      { id: "coffee_mug", x: 2.78, z: 9.12, yaw: 0.4, surfaceY: 0.72 },
      { id: "soda_can", x: 2.02, z: 8.46, yaw: 0.0, surfaceY: 0.72 },
      { id: "lava_lamp", x: 2.78, z: 8.46, yaw: 0.2, surfaceY: 0.72 },
      { id: "desk_lamp", x: 2.02, z: 9.14, yaw: -0.15, surfaceY: 0.72 },
      // SW Coffee Table (2.40, 11.40, h=0.42)
      { id: "ramen_cup", x: 2.02, z: 11.40, yaw: 0.1, surfaceY: 0.42 },
      { id: "soda_can", x: 2.40, z: 11.40, yaw: 0.0, surfaceY: 0.42 },
      { id: "donut_box", x: 2.82, z: 11.40, yaw: -0.15, surfaceY: 0.42 },
      // South Dining #3 (6.40, 11.20, h=0.72)
      { id: "pizza_box", x: 6.40, z: 11.20, yaw: 0.2, surfaceY: 0.72 },
      { id: "ramen_cup", x: 6.02, z: 10.86, yaw: -0.1, surfaceY: 0.72 },
      { id: "coffee_mug", x: 6.78, z: 11.54, yaw: 0.3, surfaceY: 0.72 },
      { id: "lava_lamp", x: 6.80, z: 10.84, yaw: -0.2, surfaceY: 0.72 },
      { id: "desk_lamp", x: 6.00, z: 11.56, yaw: 0.15, surfaceY: 0.72 },
      // Food Court Service Counter (6.40, 13.10, h=0.86)
      { id: "cash_register", x: 6.40, z: 13.10, yaw: Math.PI, surfaceY: 0.86 },
      { id: "microwave", x: 5.55, z: 13.10, yaw: Math.PI, surfaceY: 0.86 },
      { id: "donut_box", x: 7.20, z: 13.10, yaw: 0.1, surfaceY: 0.86 },
      // East Dining #4 (10.40, 8.80, h=0.72)
      { id: "boombox", x: 10.40, z: 8.80, yaw: -Math.PI / 2, surfaceY: 0.72 },
      { id: "arcade_token", x: 10.02, z: 8.46, yaw: 0.0, surfaceY: 0.72 },
      { id: "lava_lamp", x: 10.78, z: 9.14, yaw: 0.2, surfaceY: 0.72 },
      // East Dining #5 (10.40, 3.80, h=0.72)
      { id: "playdebt_console", x: 10.40, z: 3.80, yaw: -Math.PI / 2, surfaceY: 0.72 },
      { id: "ramen_cup", x: 10.02, z: 4.14, yaw: 0.1, surfaceY: 0.72 },
      { id: "arcade_token", x: 10.78, z: 3.46, yaw: -0.2, surfaceY: 0.72 },
      { id: "boombox", x: 10.04, z: 3.44, yaw: 0.1, surfaceY: 0.72 },
      { id: "crt_monitor", x: 10.76, z: 4.16, yaw: -Math.PI / 2, surfaceY: 0.72 },
      // NE Arcade Coffee Table (10.40, 1.40, h=0.42)
      { id: "arcade_token", x: 9.96, z: 1.40, yaw: 0.0, surfaceY: 0.42 },
      { id: "game_cartridge", x: 10.40, z: 1.40, yaw: 0.2, surfaceY: 0.42 },
      { id: "soda_can", x: 10.84, z: 1.40, yaw: -0.1, surfaceY: 0.42 },

      // --- Zone 2 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Atrium Canopy Kiosk #2 Tunnel (10.40, 11.95, underClearance: 0.92!)
      { id: "shopping_basket", x: 9.68, z: 11.52, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "shopping_basket", x: 11.12, z: 11.52, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "lava_lamp", x: 10.40, z: 11.52, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "playdebt_console", x: 9.74, z: 12.38, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "donut_box", x: 11.06, z: 12.38, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: 10.40, z: 12.38, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: 10.04, z: 11.95, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: 10.76, z: 11.95, yaw: 0.1, surfaceY: 0, underHost: true },
      // Under Food Court Dining Tables (underClearance: 0.64)
      { id: "shopping_basket", x: 2.12, z: 3.80, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: 2.70, z: 3.80, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "donut_box", x: 2.12, z: 8.80, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: 2.70, z: 8.80, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "shopping_basket", x: 6.12, z: 11.20, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: 6.70, z: 11.20, yaw: -0.2, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: 10.12, z: 8.80, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: 10.70, z: 8.80, yaw: -0.1, surfaceY: 0, underHost: true },

      // --- Zone 2 Floor: Fountain Penny Ring & Arcade Row ---
      { id: "penny_coin", x: 5.45, z: 4.92, yaw: 0.0 },
      { id: "penny_coin", x: 6.40, z: 4.86, yaw: 0.2 },
      { id: "penny_coin", x: 7.35, z: 4.92, yaw: -0.1 },
      { id: "penny_coin", x: 7.98, z: 6.40, yaw: 0.1 },
      { id: "penny_coin", x: 7.35, z: 7.88, yaw: -0.2 },
      { id: "penny_coin", x: 6.40, z: 7.94, yaw: 0.0 },
      { id: "penny_coin", x: 5.45, z: 7.88, yaw: 0.3 },
      { id: "penny_coin", x: 4.82, z: 6.40, yaw: -0.15 },
      { id: "arcade_cabinet", x: 12.8, z: 2.8, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 5.0, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 7.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.8, z: 9.4, yaw: -Math.PI / 2 },
      { id: "vending_machine", x: 4.1, z: 13.0, yaw: Math.PI },
      { id: "vending_machine", x: 12.9, z: 11.6, yaw: -Math.PI / 2 },
      { id: "trash_bin", x: 8.4, z: 12.8, yaw: -0.1 },
      { id: "crt_tv", x: 12.6, z: 1.1, yaw: 0.0 },
      { id: "water_cooler", x: 0.8, z: 12.8, yaw: Math.PI },
      { id: "shopping_cart", x: 0.8, z: 1.3, yaw: 0.35 },
      { id: "shopping_cart", x: 0.8, z: 9.4, yaw: -0.25 },

      // --- Zone 3 Elevated: 148cm Plaza Canopy Kiosk #1 + Drafting Table + Loading Dock + 3 Storefront Terraces ---
      // Plaza Atrium Canopy Kiosk #1 Rooftop (2.40, -2.40, x:1.15..3.65, z:-3.30..-1.50, h=1.48!)
      { id: "boombox", x: 1.68, z: -2.85, yaw: 0.1, surfaceY: 1.48 },
      { id: "lava_lamp", x: 2.40, z: -2.85, yaw: 0.0, surfaceY: 1.48 },
      { id: "printer_inkjet", x: 3.12, z: -2.85, yaw: -0.1, surfaceY: 1.48 },
      { id: "playdebt_console", x: 1.74, z: -1.96, yaw: 0.15, surfaceY: 1.48 },
      { id: "donut_box", x: 2.40, z: -1.96, yaw: -0.1, surfaceY: 1.48 },
      { id: "desk_lamp", x: 3.08, z: -1.96, yaw: 0.2, surfaceY: 1.48 },
      { id: "game_cartridge", x: 2.40, z: -2.40, yaw: 0.0, surfaceY: 1.48 },
      // Plaza Architect Drafting Table (6.00, -2.40, x:5.075..6.925, z:-2.925..-1.875, h=0.88)
      { id: "desk_lamp", x: 5.46, z: -2.62, yaw: 0.1, surfaceY: 0.88 },
      { id: "donut_box", x: 6.00, z: -2.62, yaw: -0.05, surfaceY: 0.88 },
      { id: "lava_lamp", x: 6.56, z: -2.62, yaw: 0.15, surfaceY: 0.88 },
      { id: "game_cartridge", x: 5.54, z: -2.14, yaw: -0.2, surfaceY: 0.88 },
      { id: "cassette_tape", x: 6.46, z: -2.14, yaw: 0.1, surfaceY: 0.88 },
      // Central Loading Dock (-1.60, -2.40, h=0.86)
      { id: "microwave", x: -2.20, z: -2.40, yaw: 0.0, surfaceY: 0.86 },
      { id: "boombox", x: -1.40, z: -2.40, yaw: 0.1, surfaceY: 0.86 },
      { id: "pizza_box", x: -0.78, z: -2.40, yaw: -0.15, surfaceY: 0.86 },
      // West Storefront Terrace (-4.80, -2.40, h=0.72)
      { id: "crt_monitor", x: -4.80, z: -2.40, yaw: 0.0, surfaceY: 0.72 },
      { id: "soda_can", x: -4.38, z: -2.06, yaw: 0.0, surfaceY: 0.72 },
      // Far-West Storefront Terrace (-8.40, -2.40, h=0.72)
      { id: "boombox", x: -8.40, z: -2.40, yaw: 0.1, surfaceY: 0.72 },
      { id: "playdebt_console", x: -8.02, z: -2.06, yaw: -0.2, surfaceY: 0.72 },
      // East Storefront Terrace (8.60, -2.40, h=0.72)
      { id: "microwave", x: 8.60, z: -2.40, yaw: 0.0, surfaceY: 0.72 },
      { id: "pizza_box", x: 8.20, z: -2.04, yaw: 0.15, surfaceY: 0.72 },

      // --- Zone 3 Secret UNDER-FURNITURE Stashes (`underHost: true`, `surfaceY: 0`) ---
      // Under Plaza Atrium Canopy Kiosk #1 Tunnel (2.40, -2.40, underClearance: 0.92!)
      { id: "shopping_basket", x: 1.68, z: -2.82, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "pc_tower", x: 3.12, z: -2.82, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "printer_inkjet", x: 2.40, z: -2.82, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "lava_lamp", x: 1.72, z: -1.96, yaw: 0.15, surfaceY: 0, underHost: true },
      { id: "game_cartridge", x: 2.40, z: -1.96, yaw: -0.15, surfaceY: 0, underHost: true },
      { id: "arcade_token", x: 3.08, z: -1.96, yaw: 0.2, surfaceY: 0, underHost: true },
      { id: "tamagotchi", x: 2.40, z: -2.40, yaw: 0.0, surfaceY: 0, underHost: true },
      // Under Plaza Drafting Worktable (6.00, -2.40, underClearance: 0.74)
      { id: "pc_tower", x: 5.50, z: -2.40, yaw: 0.0, surfaceY: 0, underHost: true },
      { id: "shopping_basket", x: 6.50, z: -2.40, yaw: 0.1, surfaceY: 0, underHost: true },
      { id: "donut_box", x: 6.00, z: -2.66, yaw: -0.1, surfaceY: 0, underHost: true },
      { id: "cassette_tape", x: 6.00, z: -2.14, yaw: 0.15, surfaceY: 0, underHost: true },

      // --- Zone 3 Floor: Shopping Cart Corral & 4 Boxy 1994 Lease Sedans! ---
      { id: "shopping_cart", x: 10.6, z: -2.6, yaw: 0.05 },
      { id: "shopping_cart", x: 11.8, z: -2.6, yaw: -0.05 },
      { id: "shopping_cart", x: 12.9, z: -2.6, yaw: 0.08 },
      { id: "shopping_cart", x: -6.4, z: -8.9, yaw: 0.45 },
      { id: "shopping_cart", x: 0.0, z: -8.9, yaw: -0.30 },
      { id: "shopping_cart", x: 6.4, z: -8.9, yaw: 0.25 },
      { id: "shopping_cart", x: -10.8, z: -5.4, yaw: 1.2 },
      { id: "shopping_cart", x: 10.8, z: -5.4, yaw: -1.1 },
      { id: "retro_sedan", x: -9.5, z: -11.2, yaw: 0.0 },
      { id: "retro_sedan", x: -3.2, z: -11.2, yaw: 0.0 },
      { id: "retro_sedan", x: 3.2, z: -11.2, yaw: 0.0 },
      { id: "retro_sedan", x: 9.5, z: -11.2, yaw: 0.0 },
      { id: "vending_machine", x: -10.4, z: -2.8, yaw: 0.0 },
      { id: "vending_machine", x: -12.4, z: -4.2, yaw: Math.PI / 2 },
      { id: "vending_machine", x: 12.4, z: -4.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: -12.4, z: -7.2, yaw: Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.4, z: -7.2, yaw: -Math.PI / 2 },
      { id: "arcade_cabinet", x: -12.4, z: -10.8, yaw: Math.PI / 2 },
      { id: "arcade_cabinet", x: 12.4, z: -10.8, yaw: -Math.PI / 2 },
      { id: "cardboard_box", x: -10.2, z: -4.2, yaw: 0.1 },
      { id: "cardboard_box", x: 10.4, z: -4.0, yaw: -0.1 },
    ],
    zoneSpawns: [
      // Zone 1: Anchor Video Store scatter (125 items)
      { bounds: [-12.8, -1.8, 1.2, 12.4], items: [
        ["arcade_token", 10], ["penny_coin", 9], ["paperclip_pile", 7], ["tamagotchi", 8],
        ["cassette_tape", 8], ["game_cartridge", 8], ["trial_cd", 8], ["floppy_disk", 7],
        ["exposure_buck", 6], ["battery_pack", 6], ["soda_can", 6], ["ramen_cup", 5],
        ["magazine_pile", 6], ["rent_bill", 4], ["donut_box", 4], ["vhs_tape", 8],
        ["desk_lamp", 2], ["sneaker", 3], ["textbook", 3], ["trash_bin", 3],
        ["shopping_basket", 3], ["playdebt_console", 2], ["pizza_box", 2], ["cardboard_box", 2],
      ]},
      // Zone 2: Mall Fountain Atrium & Food Court Sky-Ring (78 items)
      { bounds: [0.4, 11.8, 1.2, 12.0], items: [
        ["arcade_token", 7], ["penny_coin", 5], ["tamagotchi", 5], ["cassette_tape", 4],
        ["game_cartridge", 5], ["soda_can", 6], ["ramen_cup", 5], ["donut_box", 5],
        ["magazine_pile", 4], ["lava_lamp", 4], ["shopping_basket", 5], ["printer_inkjet", 2],
        ["pizza_box", 3], ["cardboard_box", 3], ["crt_monitor", 4], ["microwave", 3],
        ["boombox", 4], ["office_chair", 5], ["water_cooler", 4],
      ]},
      // Zone 3: Outdoor Canopy Plaza, Loading Dock & Asphalt Parking Lot (56 items)
      { bounds: [-11.8, 11.8, -12.4, -2.2], items: [
        ["arcade_token", 4], ["tamagotchi", 4], ["game_cartridge", 4], ["soda_can", 4],
        ["donut_box", 3], ["magazine_pile", 4], ["lava_lamp", 3], ["shopping_basket", 4],
        ["pc_tower", 3], ["printer_inkjet", 2], ["cardboard_box", 3], ["boombox", 3],
        ["water_cooler", 3], ["shopping_cart", 5], ["crt_tv", 3], ["vending_machine", 4],
        ["arcade_cabinet", 4],
      ]},
    ],
  },
];
