# Late-Stage Katamari '95 — Studio Research Bible
**Author:** `@research-lead` (World Architecture & Katamari Prop Research Director)  
**Audience:** `@art-lead-v2`, `@level-lead-v2`, `@gameplay-lead-v2`, `@audio-lead`, `@coordinator`

This reference grounds **Late-Stage Katamari '95** in two core *Katamari Damacy* design pillars:
1. **Tight, legible scale ladders** where every tier has recognizable everyday silhouettes and humorous natural groupings.
2. **Believable 1990s architectural floorplans** where walls, zones, and clutter tell a spatial story instead of feeling like arbitrary game arenas.

---

## 1. Authentic Katamari Scale Ladder & Curated Prop Audit

### Pickup Formula (Reference from `docs/game.js`)
- Pickup threshold: `itemSize <= ballDiameter * 0.88` (furniture: `rollableSize <= ballDiameter * 0.88`)
- Growth rule: `newRadius = cbrt(currentRadius³ + growthVolume)`
- Starting diameter: **18 cm** (Studio / Office), **20 cm** (Mall). Ratio target between adjacent tiers: **~1.35×–1.65×** so growth feels continuous with zero dead zones.

### Audit of Existing 34 Props + 12 Furniture Pieces
| Tier | Unlock Ø | Existing Props / Furniture | Gap / Real-World Critique |
| :--- | :--- | :--- | :--- |
| **T0 Micro** | 10–15 cm | `penny_coin`, `arcade_token`, `battery_pack`, `sticky_note`, `floppy_disk` | Strong immediate start cluster. Keep grouped in logical trails (desk spills, entryway mail, arcade floor). |
| **T1 Desktop** | 18–32 cm | `exposure_buck`, `trial_cd`, `mouse_ball`, `coffee_mug`, `stapler`, `soda_can`, `ramen_cup`, `magazine_pile`, `rent_bill`, `vhs_tape` | Office desks & reception counters miss an unmistakable 90s **corded office telephone** (`desk_phone`). |
| **T2 Clutter & Gate 1** | 39–69 cm | `sneaker`, `textbook`, `keyboard_90s`, `playdebt_console`, `trash_bin`, `pizza_box`, `cardboard_box` | Video Store & Food Court counters currently fake a POS with a PC monitor—need a real **90s `cash_register`**. |
| **T3 Appliances & Gate 2** | 75–132 cm | `crt_monitor`, `microwave`, `boombox`, `office_chair`, `water_cooler`, `crt_tv`, `nightstand` + `potted_plant` (131 cm), `floor_lamp` (136 cm) | Mall Parking Lot lacks authentic outdoor Tier 3–4 stepping stones (currently uses indoor beds/bookshelves!). Need **`shopping_cart`**. |
| **T4 Big Fixtures** | 141–199 cm | `arcade_cabinet`, `vending_machine`, `futon_bed` + `file_cabinet` (153 cm), `coffee_table` (165 cm), `tv_stand` (170 cm), `dining_table` (188 cm), `study_desk`/`bookshelf` (199 cm) | Office lacks a signature **90s Xerox `copy_machine`** for the Copy Room; Mall atrium needs iconic slatted **`mall_bench`es**. |
| **T5 Climax Landmarks** | 210–262 cm | `executive_desk` (218 cm), `retro_sedan` (262 cm) + `couch_sofa` (210 cm), `vhs_shelf` (256 cm), `kitchen_counter` (273 cm) | Mall Atrium needs its crowning 90s centerpiece—an octagonal **`mall_fountain`** (239 cm) bridging T4 straight to the 1994 Sedans! |

---

### 6 New High-Impact Sculpted Props & Landmarks

> **Catalog Placement:** Add 4 props (`desk_phone`, `cash_register`, `shopping_cart`, `copy_machine`) to `PROP_CATALOG` (34 → 38 props) and 2 solid architectural landmarks (`mall_bench`, `mall_fountain`) to `FURNITURE_CATALOG` (12 → 14 furniture set-pieces) so wide/octagonal footprints get accurate box collision while small and still roll up cleanly once large!

| ID | Catalog | Tier | Stylized Dim (W×H×D m) | `itemSize` / `rollableSize` | Unlock Ø | `colliderRadius` / `yOffset` | `growthVolume` | Foley Tag | Texture Name |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`desk_phone`** | `PROP` | 1 | `0.24 × 0.14 × 0.22` | `0.26` | ~30 cm | `r: 0.11`, `y: 0.068` | `0.00090` | `"plastic"` | `prop_desk_phone.png` |
| **`cash_register`** | `PROP` | 2 | `0.46 × 0.34 × 0.42` | `0.50` | ~57 cm | `r: 0.21`, `y: 0.17` | `0.0046` | `"metal"` | `prop_cash_register.png` |
| **`shopping_cart`** | `PROP` | 3 | `0.62 × 0.96 × 0.98` | `1.02` | ~116 cm | `r: 0.42`, `y: 0.48` | `0.044` | `"metal"` | `prop_shopping_cart.png` |
| **`copy_machine`** | `PROP` | 4 | `1.08 × 1.18 × 0.78` | `1.48` | ~168 cm | `r: 0.50`, `y: 0.59` | `0.135` | `"heavy"` | `prop_copy_machine.png` |
| **`mall_bench`** | `FURNITURE` | 4 | `1.80 × 0.78 × 0.66` | `rollableSize: 1.35` | ~154 cm | Box (`climbable: false`) | `0.13` | `"heavy"` | `prop_mall_bench.png` |
| **`mall_fountain`** | `FURNITURE` | 5 | `2.50 × 1.35 × 2.50` | `rollableSize: 2.10` | ~239 cm | Box (`climbable: false`) | `0.38` | `"heavy"` | `prop_mall_fountain.png` |

**Satirical Display Names & Sample Quips:**
- `desk_phone`: **"1996 Hold-Music Phone"** — *"Caller #47 in queue (since Tuesday)." / "Coiled cord permanently knotted."*
- `cash_register`: **"Beige Retail POS '98"** — *"PRICE CHECK ON AISLE 4!" / "No cash refunds, store credit only."*
- `shopping_cart`: **"Squeaky Strip-Mall Cart"** — *"One front wheel aggressively pulls left." / "Quarter deposit confiscated!"*
- `copy_machine`: **"PC LOAD LETTER Copier"** — *"Toner low (still prints 400 memos)." / "Jam in Tray 3 — please call IT."*
- `mall_bench`: **"90s Mall Atrium Bench"** — *"Dedicated to shoppers waiting on Sears." / "Gum fossilized underneath since '94."*
- `mall_fountain`: **"Wishing-Well Mall Fountain"** — *"Contains $4.12 in corroded pennies!" / "Smells strongly of chlorine & Auntie Anne's."*

### Natural Real-World Prop Groupings (What Belongs ON / NEXT TO What)
- **90s Study / Cubicle Workstation (`study_desk`, `surfaceY: 0.76`)**: `crt_monitor` back-center + `keyboard_90s` front-center + `mouse_ball` right + `desk_phone` left-back + `coffee_mug` / `stapler` / `sticky_note` corners; `office_chair` directly in front; `trash_bin` & `file_cabinet` tucked beside one leg.
- **Living Room Entertainment Hub**: `couch_sofa` facing `tv_stand` (`crt_tv` or `crt_monitor` + `vhs_tape` stack) across an area rug; `coffee_table` centered between them holding `playdebt_console`, `soda_can`, `magazine_pile`, `pizza_box`.
- **Entryway Shoe & Mail Drop**: `sneaker` pair angled by door mat + `rent_bill` ("FINAL NOTICE") + `penny_coin` + `magazine_pile` + `cardboard_box` (unpacked moving boxes).
- **Kitchenette / Breakroom Counter (`kitchen_counter`, `surfaceY: 0.86`)**: `microwave` + `ramen_cup` + `coffee_mug` + `soda_can` cluster; `trash_bin` beside counter end; `water_cooler` next to breakroom door.
- **Office Copy Nook**: 1–2 `copy_machine`s along wall + `cardboard_box` (paper ream boxes) + `file_cabinet` + `trash_bin` + spilled `sticky_note`/`rent_bill` sheets.
- **Retail Checkout Counter (`kitchen_counter`, `surfaceY: 0.86`)**: `cash_register` centered + `desk_phone` + `vhs_tape` returns stack + `stapler`; `trash_bin` behind end.
- **Mall Atrium Centerpiece**: `mall_fountain` at center, ringed radially by 4 `mall_bench`es + 4 `potted_plant` palms + `penny_coin` wishes scattered around the basin rim!
- **Strip Mall Curb & Parking Lot**: `shopping_cart` corral (3–4 carts nested/clustered by curb) + stray carts between painted stalls + `mall_bench` & `potted_plant` on storefront sidewalk + `retro_sedan`s neatly parked in stalls.

---

## 2. Natural Real-World Architectural Floorplan Blueprints

### Core Architectural Rule (Fixing "Arbitrary Dividing Walls")
Every interior wall must represent a **real architectural partition** (galley kitchen wall, bedroom alcove stub-wall, office cubicle partitions, glass storefront bulkhead) with realistic **sightlines**, **dedicated floor materials per room**, and **no surreal out-of-place props** (e.g., no arcade cabinets inside the studio kitchen or CEO office, no futons/bookshelves sitting on parking-lot asphalt).

---

### Map 1 — 1995 Studio Apartment (`halfSize: 12.0`, `24m × 24m`)
**Real-World Archetype:** Overpriced late-90s open-plan studio with Entryway Foyer, L-Shaped Galley Kitchenette, Study Corner, TV Lounge, and recessed Sleeping Alcove.

```text
          N (z = -12)  [Large Sunlit Apartment Windows]
  ┌─────────────────────────┬─────────────────────────┐
  │  SLEEPING ALCOVE (NW)   │   TV & LOUNGE ZONE (NE) │
  │  futon_bed + nightstands│   tv_stand + crt_tv     │
  │  bookshelf + floor_lamp │   couch_sofa + rug      │
  │  (partial stub wall)    │   coffee_table (Ramp 3) │
  │         [Gate 2 Arch: z = 0.0, x = -2.4..2.4]     │
  ├─────────────────────    ┴───┬─────────────────────┤
  │  STUDY CORNER (W)           │  GALLEY KITCHEN (E) │
  │  study_desk + monitor/phone │  L-shaped counters  │
  │  office_chair + bookshelf   │  microwave, ramen   │
  │  file_cabinet + floor_lamp  │  trash_bin, mugs    │
  │                             │                     │
  │  ENTRYWAY & FOYER (SW)    [G1]  BREAKFAST NOOK    │
  │  Spawn (-6.0, 8.8)       x=1.5  dining_table +    │
  │  shoe mat, sneakers,      door  2 chairs + island │
  │  mail pile, coffee_table  way   coffee_table (R2) │
  │  (Ramp 1) + sofa            │                     │
  └─────────────────────────────┴─────────────────────┘
          S (z = +12)  [Front Door Entry + South Windows]
```

**Key Spatial Upgrades for `@level-lead-v2`:**
- **Entryway Foyer (`x: -10..0, z: 7..11.5`)**: Spawn on a small foyer entry mat with a neat pair of `sneaker`s, scattered `rent_bill`s / `penny_coin`s (mail drop), and a penny trail leading straight onto **Ramp 1 -> Living/Entry Coffee Table** (with `playdebt_console`, `soda_can`, `floppy_disk`).
- **West Study Corner (`x: -11.5..-8, z: 1..6.5`)**: Single coherent `study_desk` against the west window (`crt_monitor`, `keyboard_90s`, `mouse_ball`, **`desk_phone`**, `coffee_mug`, `stapler`) + `office_chair` + `trash_bin` + `bookshelf` + `file_cabinet` + `floor_lamp`.
- **Galley Kitchenette (`x: 1.5..12, z: 0..12`, linoleum `kitchen_floor`)**: Partitioned by a realistic kitchen wall at `x = 1.5` (with **Gate 1** moving boxes across the `3.4m` doorway). Arrange the two `kitchen_counter`s in a **real L-shape** along the East & SE walls (`microwave`, `ramen_cup`, `coffee_mug`, `pizza_box`, `trash_bin`), plus `dining_table` with 2 chairs + Ramp 2 low island. **Remove** the out-of-place `arcade_cabinet`, `crt_monitor`, and `water_cooler` from the kitchenette (keep a `boombox` on the breakfast counter!).
- **North Living & Sleeping Suite (`z < 0`, past Gate 2 arch)**: Replace the two symmetric futons + vending machine with an authentic **NW Bedroom Alcove** (`futon_bed`, 2 flanking `nightstand`s, `floor_lamp`, `bookshelf`, `sneaker`s) + **NE Entertainment Lounge** (`couch_sofa` facing `tv_stand` with `crt_tv`, Ramp 3 `coffee_table`, `boombox`, `playdebt_console`) + a second daybed `futon_bed` tucked in the far NE corner if needed for target growth, with the **Landlord Robo-Vac** patrolling the open living rug loop.

---

### Map 2 — 1997 Corporate Office Floor (`halfSize: 13.0`, `26m × 26m`)
**Real-World Archetype:** Mid-tier 1997 downtown corporate suite: Front Reception -> Open Cubicle Bullpen -> Copy Room & Breakroom -> Glass-Door CEO Corner Office.

```text
          N (z = -13)  [Panoramic Skyscraper Windows]
  ┌───────────────────────────────────────────────────┐
  │            CEO CORNER SUITE (z < 0.8)             │
  │  Conference/VP Wing    Hero CEO Mahogany Desk     │
  │  (executive_desk +     (centered z=-9.5 + phone)  │
  │   bookshelf + lamp)    Exec Sofa + Coffee Tbl(R3) │
  │  [Executive Carpet + Accent Rug + Credenzas]      │
  ├─────────────────────[Gate 2: z=0.8]───────────────┤
  │  CUBICLE BULLPEN (W)    │   COPY ROOM (NE-Mid)    │
  │  4 L-partitioned bays   │   2x copy_machine       │
  │  (each: desk, CRT, KB,  │   file_cabinet + boxes  │
  │   mouse, desk_phone,    ├─────────────────────────┤
  │   chair, bin, cabinet)  │   BREAKROOM (SE)        │
  │  [Mail Cart corridor]  [G1] kitchen_counter       │
  │  RECEPTION & WAITING   x=2.4 (2x microwave, mugs) │
  │  Spawn (-6.0, 11.2)     │   2x dining_table       │
  │  Reception counter+phone│   water_cooler, 2x vend │
  │  Waiting sofa + R1 tbl  │   lounge sofa + R2 tbl  │
  └─────────────────────────┴─────────────────────────┘
          S (z = +13)  [Elevator Lobby / Reception Entry]
```

**Key Spatial Upgrades for `@level-lead-v2`:**
- **Front Reception & Waiting Area (`x: -12..2, z: 9..12.5`)**: Place a dedicated Reception Desk (`study_desk` or `kitchen_counter` near `(-2.5, 11.4)` with `crt_monitor`, **`desk_phone`**, `stapler`, `sticky_note`, flanked by 2 `potted_plant`s) and a **Waiting Nook** (`couch_sofa` + Ramp 1 `coffee_table` with `magazine_pile`s) right ahead of spawn!
- **Cubicle Bullpen (`x: -12..2, z: 1.5..9.0`)**: 4 crisp L-partitioned cubicle bays (`h: 1.65m`) flanking straight corridors. Equip EVERY bay with a complete real workstation (`study_desk`, `crt_monitor`, `keyboard_90s`, `mouse_ball`, **`desk_phone`**, `stapler`/`coffee_mug`, `office_chair`, `trash_bin`, `file_cabinet`). Keep the **Micromanager Mail Cart** patrolling cleanly down the main east-west cubicle spine!
- **Copy Room & Breakroom (`x: 2.4..13, z: 0.8..13`, past Gate 1 Archive Boxes)**:
  - **North half (`z: 1.2..5.5`) = Copy & Mail Nook**: **2× `copy_machine`** along the north/east wall, `file_cabinet`, stacked `cardboard_box` paper reams, `trash_bin`, and loose memo clutter.
  - **South half (`z: 5.5..12.5`) = Breakroom**: `kitchen_counter` with 2 `microwave`s, `ramen_cup`, `coffee_mug`s; `water_cooler`; 2 `dining_table`s + chairs; 2 `vending_machine`s flush against the east wall; lounge `couch_sofa` + Ramp 2 `coffee_table`.
- **CEO Corner Suite (`z < 0.8`, past Gate 2 Swivel-Chair / Water-Cooler double doors)**:
  - Command-center **Hero `executive_desk`** centered at `(0, -9.6)` with **`desk_phone`**, `crt_monitor`, `coffee_mug`, backed by twin `bookshelf` credenzas against the panoramic window wall.
  - **East Executive Lounge**: `couch_sofa` + Ramp 3 `coffee_table` + `tv_stand` (`crt_tv` stock ticker) + `potted_plant` + `floor_lamp`.
  - **West Mini-Conference / VP Alcove**: Secondary `executive_desk` + `office_chair`s + `water_cooler` + `copy_machine` (replaces the surreal `arcade_cabinet`s and `futon_bed` previously sitting in the CEO suite while preserving plenty of Tier 4–5 growth volume!).

---

### Map 3 — 1999 American Strip Mall (`halfSize: 14.0`, `28m × 28m`)
**Real-World Archetype:** Classic 1999 indoor/outdoor strip mall: Anchor Video Rental Store -> Central Fountain Atrium, Food Court & Neon Arcade -> Storefront Sidewalk & Asphalt Parking Lot.

```text
          N (z = -14)  [Parking Lot Perimeter Curb]
  ┌───────────────────────────────────────────────────┐
  │       STRIP MALL ASPHALT PARKING LOT (z < -2.6)   │
  │   [Stall 1]   [Stall 2]   [Stall 3]   [Stall 4]   │
  │   retro_sedan retro_sedan retro_sedan  cart corral│
  │   (-9,-10.2)  (-1.5,-10.2) (6.0,-10.2) (3x carts) │
  │        [Security Bot 2 Patrols Lane z=-4..-6.5]   │
  │=== SIDEWALK & PLANTER STRIP (z=-0.5..-2.6) =======│
  │  mall_bench, potted_plant, shopping_cart, vending │
  ├─────────────────────[Gate 2 Exit: x=0.5..5.5]─────┤
  │  ANCHOR VIDEO STORE  │  CENTRAL ATRIUM & FOOD CT  │
  │  (W: x=-14..-0.8)    │  (E: x=-0.8..14)           │
  │  3 parallel VHS      │       ┌──────────┐  NEON   │
  │  aisles (6 racks)    │  Food │  MALL    │ ARCADE  │
  │  preview tv_stand   [G1] Ct  │ FOUNTAIN │ (4-5x   │
  │  Checkout Counter +  │  Tbls │ +4xBench │ arcade  │
  │  cash_register +     │  +Cntr│ +Palms   │ cabs +  │
  │  desk_phone + Ramp 1 │  +Reg └──────────┘  R2)    │
  │  Spawn (-7.7, 11.4)  │  [Security Bot 1 Loop]     │
  └──────────────────────┴────────────────────────────┘
          S (z = +14)  [Storefront Posters & Windows]
```

**Key Spatial Upgrades for `@level-lead-v2`:**
- **Anchor Video Store (`x: -14..-0.8, z: 0..14`)**:
  - Real **Checkout Counter** (`kitchen_counter` near `(-10.8, 12.2)`) topped with **`cash_register`** + **`desk_phone`** + `vhs_tape` return stack + `stapler`, plus `trash_bin` at the end.
  - 3 neat parallel double-sided VHS aisles (`vhs_shelf`), central preview `tv_stand`, and Bargain Bin `coffee_table` (Ramp 1!) with `arcade_token`s, `trial_cd`s, `vhs_tape`s, `playdebt_console`.
- **Central Mall Atrium, Food Court & Neon Arcade (`x: -0.8..14, z: 0..14`, past Gate 1)**:
  - **Atrium Centerpiece**: Place **`mall_fountain`** at `(6.2, 6.4)` surrounded symmetrically by **4 slatted `mall_bench`es** (facing outward/inward) and **4 `potted_plant` palms**, plus a ring of `penny_coin`s tossed around the fountain rim!
  - **Food Court Strip (`x: 0.8..4.5` & South counter `z: 12.8`)**: Food service `kitchen_counter` with **`cash_register`**, `microwave`, `pizza_box`, `soda_can`s; 3–4 `dining_table`s with snack trays & `trash_bin`s.
  - **Neon Arcade Alcove (`x: 11.0..13.5`, East wall)**: 4–5 aligned `arcade_cabinet`s + 2 `vending_machine`s + Ramp 2 Prize Counter (`coffee_table` with `arcade_token`, `playdebt_console`, `boombox`).
  - Route **Mall Security Bot 1** cleanly around the Food Court / Fountain promenade without clipping the fountain or benches!
- **Glass Storefront Exit, Sidewalk & Parking Lot (`z < 0`, past Gate 2)**:
  - **Storefront Sidewalk Strip (`z = -0.5 to -2.6`)**: `mall_bench`es, `potted_plant` planters, outdoor `vending_machine`s, Ramp 3 curb table, and a **Shopping Cart Corral** (`3× shopping_cart` at `x = 8.5..11.5, z = -2.2` + `2–3×` stray `shopping_cart`s out in the lot!).
  - **Asphalt Parking Lot (`z = -3.0 to -13.8`)**: 3–4 parked **1994 `retro_sedan`s** cleanly aligned in stalls (`z = -10.5`), supplemented with authentic outdoor stepping-stones (`shopping_cart`, `mall_bench`, `vending_machine`, `trash_bin`, `cardboard_box` loading-dock pallets, `arcade_cabinet` liquidation pallets by the curb). **Remove** indoor `futon_bed`, `executive_desk`, `bookshelf`, `couch_sofa`, and `nightstand` from the asphalt lot!

---

## 3. Sculpted Silhouette Guide for `@art-lead-v2`

**Goal:** Banish "primitive boxes & cylinders" in `tools/blender/export_starter_glbs.py` while staying crisp, low-poly Neo-PS1 (target **60–280 tris** per prop, flat-shaded with clean beveled silhouettes that read unmistakably at 3/4 camera height).

### Recommended Shared Mesh Helpers to Add to `LowPolyMeshBuilder`
1. `add_beveled_box(cx, cy, cz, sx, sy, sz, bevel)` — 45° chamfered top/vertical edges so cushions, monitors, copiers, and appliances catch highlights instead of razor-sharp 90° slabs.
2. `add_lathe(cx, cy, cz, profile_pts, segments=10)` — Revolves a `(radius, y)` polyline to sculpt ceramic mugs, lamp bases, tapered fountain tiers, chair pedestals, and potted planters.
3. `add_sloped_prism(cx, cy, cz, sx, sy_back, sy_front, sz)` — Angled top/front wedges for CRT backs, arcade bezels, desk phones, cash registers, car hoods/windshields, and keyboards.
4. `add_curved_strip(pts, width, thickness)` — Sweeps a 3D polyline into a curved ribbon/tube for mug C-handles, sneaker collars, shopping cart push-bars, coiled phone cords, and arched palm fronds.
5. `add_octagonal_basin(cx, cy, cz, r_outer, r_inner, h_wall)` — Hollow 8-sided stone rim + depressed turquoise water plane for `mall_fountain`.

### Hero Prop & Furniture Sculpt Checklist (Priority Order)
- **6 New Props & Landmarks:**
  - `desk_phone`: Sloped wedge base (`add_sloped_prism`), recessed angled keypad face, raised cradle ears, sculpted barbell handset (flared ear/mouth cups + curved bridge), and 4-segment zig-zag/coiled cord loop on the left side.
  - `cash_register`: Lower cash-drawer plinth with recessed front drawer seam & key lock, sloped keypad console (`add_sloped_prism`), elevated swiveled LED display turret on a short neck, and top receipt slot with curled paper stub.
  - `shopping_cart`: Tapered open trapezoidal wire basket (top rim rail + corner struts + ribbed side/bottom bars so it reads hollow & airy!), hinged rear baby-seat flap, colored curved push-handle, lower tubular A-frame rack, and 4 small offset caster wheels.
  - `copy_machine`: Two-tone rolling cabinet base with caster feet + recessed front drawer handles, beveled mid-body copier chassis, protruding side multi-sheet paper input trays (2 stepped trays), angled front control panel bezel, and raised hinged ADF scanner lid on top with paper output lip.
  - `mall_bench`: Twin sculpted cast-iron/black-metal curved S-profile end frames + armrests, bridged by 3–4 separate angled wooden seat slats and 2–3 backrest slats (visible air gaps between slats = instant realism!).
  - `mall_fountain`: Wide **octagonal stone outer basin** (`add_octagonal_basin`) with wide chamfered sitting ledge, turquoise water surface inside, stepped octagonal central pedestal rising to a scalloped upper bowl + bubbling crown water-jet cone!
- **Existing Hero Props to Upgrade from Primitives:**
  - `retro_sedan`: Tapered sloped hood, angled front windshield + rear fastback glass, beveled roofline, protruding front/rear bumpers, sculpted wheel-arch fenders over 4 recessed cylinder tires with hubcaps, side mirrors, and glowing headlight/taillight insets.
  - `sneaker`: Curved forefoot sole with slight toe-spring, rounded rubber toe-cap, stepped tongue & lace-ridge slope, scooped U-shaped ankle collar opening, and raised heel tab.
  - `coffee_mug`: Lathe-turned tapered ceramic body with recessed dark-coffee rim inside + true curved C-shaped handle (`add_curved_strip`), NOT a stuck-on rectangle.
  - `crt_tv` & `crt_monitor`: Beveled front bezel framing a subtly bowed/recessed CRT screen face, tapered stepped rear cathode housing (`add_sloped_prism` / truncated pyramid), swivel tilt-pedestal base (monitor) or chunky V-rabbit-ear antennas + channel dials (TV).
  - `arcade_cabinet`: Iconic stepped S-profile side panels (kickplate -> sloped control deck with ball-top joystick & buttons -> deeply recessed angled CRT screen -> overhanging backlit marquee hood!).
  - `office_chair`: 5-star spoked wheel base with caster cylinders, central pneumatic gas piston, beveled contoured seat cushion, twin curved L-armrests, and curved ergonomic lumbar backrest on a rear spine bracket.
  - `couch_sofa`: Chamfered base frame with short wooden feet, 3 distinct beveled seat cushions (visible seams!), 3 tilted plush back cushions, and rolled/rounded armrests.
  - `potted_plant`: Lathe-turned terracotta/ceramic tapered planter with top lip + recessed dark soil, twisting multi-branch trunk, and 7–9 **arched layered palm/ficus fronds** (`add_curved_strip` / tapered diamond blades drooping naturally outward).
  - `floor_lamp`: Lathe-turned weighted round base, slender brass pole with mid-ring collar, and a true **flared pleated tapered lampshade** (hollow cone frustum with glowing underside!).
  - `keyboard_90s`, `mouse_ball`, `stapler`, `boombox`, `futon_bed`, `water_cooler`: Wedge-angled keyboard profile with raised F-key/numpad clusters; domed ergonomic 2-button mouse shell; hinged angled stapler jaw + base anvil; boombox with recessed twin cone woofers, cassette deck door, & arched carry handle; futon with visible slatted wooden frame + tufted folded mattress; water cooler with lathe-turned translucent blue 5-gal jug neck & recessed dual spigots.

---

## 4. Audio Foley Tagging Hint (For `@gameplay-lead-v2` & `@audio-lead`)
Ensure `StudioAudio.playPickup(tier, materialTag, combo)` receives accurate material tags for both existing and new items:
- `"metal"`: `penny_coin`, `arcade_token`, `battery_pack`, `soda_can`, `stapler`, `cash_register`, `shopping_cart`, `file_cabinet`
- `"paper"`: `sticky_note`, `exposure_buck`, `magazine_pile`, `rent_bill`, `textbook`, `pizza_box`, `cardboard_box`, `bookshelf`
- `"plastic"`: `floppy_disk`, `trial_cd`, `mouse_ball`, `coffee_mug`, `ramen_cup`, `vhs_tape`, `sneaker`, `keyboard_90s`, `playdebt_console`, `trash_bin`, `desk_phone`, `crt_monitor`, `microwave`, `boombox`, `water_cooler`, `potted_plant`, `floor_lamp`
- `"heavy"`: `office_chair`, `crt_tv`, `nightstand`, `arcade_cabinet`, `vending_machine`, `futon_bed`, `executive_desk`, `retro_sedan`, `copy_machine`, `mall_bench`, `mall_fountain`, `couch_sofa`, `study_desk`, `coffee_table`, `kitchen_counter`, `vhs_shelf`, `dining_table`, `tv_stand`
