# Forensic QA & Game-Feel Audit Report — Late-Stage Katamari '95

**Auditor:** `qa-lead` (Principal QA & Game-Feel Auditor)  
**Target Build:** Sprint 5 (`docs/game.js`, `docs/maps.js`, `docs/assets/models/*.glb` — 75 GLBs audited via binary vertex AABB parsing + exact JS physics simulation)  
**User Bug Report Under Investigation:**
> *"Run with a testing team — there are illogical things: the ball is big and picks up big things, while things that visually look like you SHOULD be able to pick up, it DOESN'T pick up! It's still too hard, and there isn't enough difference between the stages — the mall doesn't feel like a mall, etc."*

---

## Executive Verdict

Every single symptom in the user's bug report is **100% confirmed and reproducible** by forensic measurement of the 75 `.glb` meshes and line-by-line simulation of `docs/game.js` and `docs/maps.js`. The root causes break down into **4 systemic defects**:

1. **Broken Visual-Size vs. Pickup-Threshold Math (19 Strict Prop-vs-Prop Inversions + 7 Furniture-vs-Furniture Inversions + 49 Cross-Catalog Prop-vs-Furniture Inversions):**
   - `docs/game.js` applies a hidden **`0.88` penalty multiplier** (`itemSize <= diam * 0.88` / `diam * 0.88 >= rollableSize`), forcing the Katamari to be **13.6% larger** than catalog sizes that were already inflated.
   - Flat/thin props (`trial_cd`, `rent_bill`, `vhs_tape`, `keyboard_90s`, `playdebt_console`, `pizza_box`, `boombox`) were priced near `maxDim` (`2.0×–3.0×` their volume `geomMean`), whereas Tier 4–5 giant props (`futon_bed`, `vending_machine`, `executive_desk`, `retro_sedan`) were priced at `0.88×–1.01× geomMean`, and **18 of 19 furniture pieces** were priced at **`1.57×–2.25× geomMean`**!
   - **Result:** A 150–210 cm Katamari effortlessly devours a **2.15 m Futon Bed** (116 cm), **2.02 m Vending Machine** (123 cm), **2.25 m CEO Mahogany Desk** (132 cm), **2.50 m Mall Fountain** (195 cm), and **3.65 m 1994 Lease Sedan** (207 cm) — yet **BOUNCES OFF** a tiny **0.52 m Potted Plant** (until 131 cm), **0.42 m Floor Lamp** (136 cm), **0.54 m File Cabinet** (153 cm), **1.40 m Coffee Table** (165 cm), **1.30 m TV Stand** (170 cm), **1.60 m Study Desk** (199 cm), **1.70 m Kitchen Island** (222 cm), **1.85 m Drafting Table** (233 cm), and **2.40 m Kitchen Counter** (250 cm)!
2. **8 Concrete Pickup & Collision Bugs in `docs/game.js`:**
   - **Giant ball blocked by ankle-high furniture:** A 100–164 cm Katamari (up to 3.9× taller than a 42 cm `coffee_table`) cannot roll over, step onto, absorb, OR reach small tabletop props on top of the table (`game.js:2449`, `2401`, `3119`).
   - **114/114 `underHost` secret stashes become visible-but-unreachable dead zones** as soon as the ball outgrows `underClearance + 0.02` (e.g., locked out from `36 cm → 165 cm` under `coffee_table`, `68 cm → 199 cm` under `study_desk`, `66 cm → 273 cm` under `conference_table`!).
   - **Ghost collisions & through-tabletop vacuuming while under furniture (`game.js:3126-3128`):** Rolling underneath a coffee table, dining table, study desk, conference table, or drafting table triggers solid **ghost wall bounces** (and item scatter!) against `pizza_box`/`donut_box`/`boombox` sitting **on top of the table**, or vacuums tabletop props straight through the solid wood tabletop!
   - **45/45 shelf props (`bookshelf`, `vhs_shelf`) are unreachable from the floor at ANY ball size** without slamming to shake (`halfD = 0.21–0.26 m > rad * 0.85`), AND all 45 lack `shelfHost: true` in `docs/maps.js`.
   - **Stale `diam`, `ballX`, `ballY`, `ballZ` hoisted outside the 500-prop sweep loop (`game.js:3065-3145`)**, **visual-vs-core radius mismatch** (attached props protrude 15–30% beyond `currentRadius` while `reach` uses core `r`), and **6 isolated elevated furniture pieces** with props but zero direct ramp/bridge.
3. **Punishing Kinematics, Grind-Heavy Gate Curves & Fall-Off Traps:**
   - Standstill acceleration is only **`1.14–1.39 m/s²`**, taking **`2.04 s` (12 cm) → `4.74 s` (160 cm) → `6.07 s` (220 cm)** just to reach 95% speed! Combined with `pow(mag, 1.55)` stick curve, moving feels sluggish and recovering from bumps wastes seconds.
   - Typical players must collect **70–180 items just to bust Gate 1** (`180 items` in Mall Zone 1 before Gate 1!), **182–288 items for Gate 2**, and **283–426 items for Quota** (out of ~488–518 total props!).
   - **14 narrow bridges (`0.84–0.90 m` wide)** and **10 steep climbs (`23°–28.5°`)** cause frequent fall-offs as soon as the Katamari grows past 60 cm.
4. **Copy-Pasted 3-Stage Architecture ("Mall Doesn't Feel Like a Mall"):**
   - **All 3 maps use the exact same T-shaped 3-box split** (SW Zone 1 → East Doorway Gate 1 → SE Zone 2 → North Doorway Gate 2 → North Zone 3), identical dark navy-violet sky/fog, identical hardcoded lighting (`game.js:187-192`), and identical `rug_accent` patches.
   - **34 of 40–42 props (~85%)** and **7 of 13 furniture types (54%)** are shared across ALL 3 stages. **Office has ZERO unique furniture.** **Mall contains 2 `study_desk`, 3 `coffee_table`, 3 `kitchen_counter`, 1 `conference_table`, 1 `drafting_table`, 1 `tv_stand`, 4 `ironing_board` ramps, `kitchen_floor`, and `office_floor`** — and ZERO escalators, ZERO 2nd-floor mezzanine balconies, ZERO neon storefront marquee arches, and ZERO mall palm planters.

---

## 1. Forensic Visual Size vs. Pickup Threshold Audit (All 75 `.glb` Meshes)

*Methodology:* Every `.glb` binary in `docs/assets/models/` was parsed directly from its `POSITION` vertex buffers (`0` models had non-identity node transforms, so `loadGlbGeometries` renders vertices 1:1). Metrics computed per mesh:
- `W × H × D`: exact vertex AABB extents (meters)
- `maxDim = max(W, H, D)`
- `geomMean = cbrt(W * H * D)` (sphere-equivalent visual volume diameter — the gold-standard metric for Katamari readability)
- `bsDiam = 2 * boundingSphereRadius`
- `reqDiam (0.88) = itemSize / 0.88` (or `rollableSize / 0.88`): actual Katamari diameter required in `docs/game.js` today.

### 1A. Worst "Visual Lies" — Inflated Ratios (`reqDiam / geomMean`)

#### Top 15 Most Inflated Props (`PROP_CATALOG`)
| Prop ID | GLB `W × H × D` (m) | `geomMean` | `maxDim` | Current `itemSize` | Current `reqDiam` (`÷0.88`) | `req / geom` | Visual Lie Experienced by Player |
|---|---:|---:|---:|---:|---:|---:|---|
| `trial_cd` | `0.136×0.008×0.136` | `5.3 cm` | `13.6 cm` | `0.140` | **`15.9 cm`** | **`3.01×`** | Thin CD bounces a 15 cm ball that already eats chunkier `game_cartridge` (14.2 cm)! |
| `rent_bill` | `0.210×0.016×0.260` | `9.6 cm` | `26.0 cm` | `0.250` | **`28.4 cm`** | **`2.97×`** | A single paper bill blocks a 28 cm ball that already eats a thick `magazine_pile` (25.9 cm) & `desk_phone` (27.3 cm)! |
| `exposure_buck` | `0.150×0.010×0.080` | `4.9 cm` | `15.0 cm` | `0.128` | **`14.5 cm`** | **`2.95×`** | Flat paper dollar bounces a 14 cm starter ball! |
| `vhs_tape` | `0.140×0.038×0.240` | `10.8 cm` | `24.0 cm` | `0.260` | **`29.5 cm`** | **`2.72×`** | Slim VHS cassette is harder to eat than a huge `donut_box` (28.4 cm), `desk_phone` (27.3 cm), & `magazine_pile` (25.9 cm)! |
| `keyboard_90s` | `0.440×0.045×0.180` | `15.3 cm` | `44.0 cm` | `0.355` | **`40.3 cm`** | **`2.64×`** | Flat keyboard rejects a 40 cm ball that already devoured a 44 cm-tall `trash_bin` (32.4 cm) & `desk_lamp` (31.8 cm)! |
| `floppy_disk` | `0.110×0.012×0.115` | `5.3 cm` | `11.5 cm` | `0.110` | **`12.5 cm`** | **`2.34×`** | Unpickable at Studio 12 cm start despite being tiny & flat! |
| `stapler` | `0.060×0.070×0.180` | `9.1 cm` | `18.0 cm` | `0.180` | **`20.5 cm`** | **`2.25×`** | Tiny stapler requires >20 cm ball (`2.25×` its bulk)! |
| `playdebt_console` | `0.360×0.085×0.280` | `20.5 cm` | `36.0 cm` | `0.395` | **`44.9 cm`** | **`2.19×`** | Strictly smaller than `trash_bin` (32.4 cm), `lava_lamp` (38.6 cm), & `shopping_basket` (43.2 cm), yet harder than ALL THREE! |
| `boombox` | `0.620×0.300×0.220` | `34.5 cm` | `62.0 cm` | `0.660` | **`75.0 cm`** | **`2.18×`** | Needs 75 cm — harder than bulkier `cardboard_box` (54.5 cm), `cash_register` (56.8 cm), `crt_monitor` (61.4 cm), & `microwave` (68.2 cm)! |
| `mouse_ball` | `0.090×0.045×0.140` | `8.3 cm` | `14.0 cm` | `0.152` | **`17.3 cm`** | **`2.09×`** | Tiny mouse needs 17.3 cm ball (`1.23×` its longest dimension)! |
| `pizza_box` | `0.460×0.075×0.460` | `25.1 cm` | `46.0 cm` | `0.445` | **`50.6 cm`** | **`2.01×`** | Flat cardboard box demands a half-meter Katamari (+18.2 cm harder than `trash_bin`)! |
| `textbook` | `0.260×0.085×0.340` | `19.6 cm` | `34.0 cm` | `0.310` | **`35.2 cm`** | **`1.80×`** | Strictly smaller than `desk_lamp` (31.8 cm) & `trash_bin` (32.4 cm), yet harder! |
| `soda_can` | `0.110×0.165×0.110` | `12.6 cm` | `16.5 cm` | `0.198` | **`22.5 cm`** | **`1.79×`** | 16.5 cm tall can rejects a 22 cm Katamari (`1.36×` taller than the can)! |
| `lava_lamp` | `0.160×0.440×0.160` | `22.4 cm` | `44.0 cm` | `0.340` | **`38.6 cm`** | **`1.72×`** | Skinny 16 cm-wide lamp rejects a 38 cm ball that eats 44 cm-tall `trash_bin` (32.4 cm)! |
| `ramen_cup` | `0.150×0.160×0.150` | `15.3 cm` | `16.0 cm` | `0.212` | **`24.1 cm`** | **`1.57×`** | **`1.51× maxDim`!** A 23 cm ball visually dwarfs a 16 cm cup yet bounces off! |

#### The Furniture Inflation Catastrophe (`FURNITURE_CATALOG` vs `PROP_CATALOG`)
While Tier 4–5 props sit at `0.88×–1.01× geomMean` (`futon_bed` 0.88×, `vending_machine` 0.98×, `executive_desk` 1.00×, `retro_sedan` 1.01×), **18 of 19 rollable furniture pieces sit at `1.43×–2.25× geomMean`!**

| Furniture ID | GLB `W × H × D` (m) | `geomMean` | `maxDim` | Current `rollableSize` | Current `reqDiam` (`÷0.88`) | `req / geom` | Cross-Catalog Absurdity |
|---|---:|---:|---:|---:|---:|---:|---|
| `tv_stand` | `1.30×0.56×0.60` | `76 cm` | `130 cm` | `1.50` | **`170 cm`** | **`2.25×`** | Harder than `futon_bed` (116 cm), `vending_machine` (123 cm), `executive_desk` (132 cm), `arcade_cabinet` (141 cm)! |
| `coffee_table` | `1.40×0.42×0.82` | `78 cm` | `140 cm` | `1.45` | **`165 cm`** | **`2.10×`** | Knee-high table rejects a 160 cm ball that eats whole futons & vending machines! |
| `floor_lamp` | `0.42×1.62×0.42` | `66 cm` | `162 cm` | `1.20` | **`136 cm`** | **`2.07×`** | Skinny lamp post blocks a 135 cm ball that already ate a 2.25 m CEO Desk (132 cm)! |
| `kitchen_counter` | `2.40×0.86×0.86` | `121 cm` | `240 cm` | `2.20` | **`250 cm`** | **`2.06×`** | **+43 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `file_cabinet` | `0.54×1.24×0.62` | `75 cm` | `124 cm` | `1.35` | **`153 cm`** | **`2.06×`** | Narrow cabinet blocks a 150 cm ball eating `arcade_cabinet` (141 cm) & `executive_desk` (132 cm)! |
| `bookshelf` | `1.30×1.72×0.42` | `98 cm` | `172 cm` | `1.75` | **`199 cm`** | **`2.03×`** | Harder than the giant 2.50 m `mall_fountain` (195 cm)! |
| `study_desk` | `1.60×0.76×0.84` | `101 cm` | `160 cm` | `1.75` | **`199 cm`** | **`1.97×`** | **+67 cm harder than the LARGER `executive_desk` (2.25 m wide, 132 cm)!** |
| `drafting_table` | `1.85×0.88×1.05` | `120 cm` | `185 cm` | `2.05` | **`233 cm`** | **`1.95×`** | **+26 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `potted_plant` | `0.52×1.15×0.52` | `68 cm` | `115 cm` | `1.15` | **`131 cm`** | **`1.93×`** | Small plastic ficus resists a 130 cm ball eating `vending_machine` (123 cm) & `futon_bed` (116 cm)! |
| `conference_table` | `2.80×0.76×1.36` | `143 cm` | `280 cm` | `2.40` | **`273 cm`** | **`1.91×`** | **+66 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `vhs_shelf` | `2.60×1.52×0.52` | `127 cm` | `260 cm` | `2.05` | **`233 cm`** | **`1.83×`** | **+26 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `dining_table` | `1.26×0.72×1.26` | `105 cm` | `126 cm` | `1.65` | **`188 cm`** | **`1.79×`** | **+56 cm harder than `executive_desk` (132 cm) and +72 cm harder than `futon_bed` (116 cm)!** |
| `kitchen_island` | `1.70×0.86×1.35` | `125 cm` | `170 cm` | `1.95` | **`222 cm`** | **`1.77×`** | **+15 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `couch_sofa` | `2.10×0.92×0.98` | `124 cm` | `210 cm` | `1.85` | **`210 cm`** | **`1.70×`** | **+94 cm harder than the LARGER `futon_bed` (116 cm) and harder than a CAR (207 cm)!** |
| `loft_bed` | `2.20×1.38×1.30` | `158 cm` | `220 cm` | `2.35` | **`267 cm`** | **`1.69×`** | **+60 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `mall_arch_kiosk` | `2.50×1.48×1.80` | `188 cm` | `250 cm` | `2.60` | **`295 cm`** | **`1.57×`** | **+88 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `display_pyramid` | `2.10×1.14×2.10` | `171 cm` | `210 cm` | `2.15` | **`244 cm`** | **`1.43×`** | **+37 cm harder than a 3.65 m SEDAN CAR (207 cm)!** |
| `mall_fountain` | `2.50×1.35×2.50` | `204 cm` | `250 cm` | `1.72` | **`195 cm`** | **`0.96×`** | Giant 2.5 m stone fountain is EASIER to eat than a `bookshelf` (199 cm), `study_desk` (199 cm), or `couch_sofa` (210 cm)! |

### 1B. Complete Strict Rank Inversion Count
- **19 strict Prop-vs-Prop inversions** (Prop A has BOTH smaller `geomMean` AND smaller `maxDim` than Prop B, yet `A.itemSize > B.itemSize`):
  - Worst: `arcade_cabinet` (`140.9 cm`) > `futon_bed` (`115.9 cm`, **+25.0 cm**), `arcade_cabinet` > `vending_machine` (`122.7 cm`, **+18.2 cm**), `playdebt_console` (`44.9 cm`) > `trash_bin` (`32.4 cm`, **+12.5 cm**), `arcade_cabinet` > `executive_desk` (`131.8 cm`, **+9.1 cm**), `nightstand` (`105.7 cm`) > `shopping_cart` (`97.7 cm`, **+8.0 cm**), `crt_monitor` (`61.4 cm`) > `cardboard_box` (`54.5 cm`, **+6.8 cm**), `vending_machine` > `futon_bed` (**+6.8 cm**), `playdebt_console` > `lava_lamp` (**+6.3 cm**), `vhs_tape` > `magazine_pile` (**+3.6 cm**), `crt_tv` > `shopping_cart` (**+3.4 cm**), `textbook` > `desk_lamp` (**+3.4 cm**), `textbook` > `trash_bin` (**+2.8 cm**), `rent_bill` > `magazine_pile` (**+2.5 cm**), `cash_register` > `cardboard_box` (**+2.3 cm**), `playdebt_console` > `shopping_basket` (**+1.7 cm**), `trial_cd` > `game_cartridge` (**+1.7 cm**), `vhs_tape` > `donut_box` (**+1.1 cm**), `floppy_disk` > `cassette_tape` (**+0.6 cm**), `arcade_token` > `paperclip_pile` (**+0.3 cm**).
- **55 strong volume (`geomMean`) Prop-vs-Prop inversions** (>10% smaller volume yet harder to eat).
- **7 strict Furniture-vs-Furniture inversions** (`coffee_table`/`tv_stand` > `mall_bench`; `kitchen_island`/`loft_bed`/`drafting_table`/`display_pyramid`/`couch_sofa` > `mall_fountain`).
- **49 Cross-Catalog Furniture-vs-Prop inversions** (listed above — the #1 direct cause of the user's bug report!).

### 1C. Recommended Visually Honest Unified Formula & Complete 68-Item Sizing Table

**Unified Formula (applies identically to BOTH `PROP_CATALOG.itemSize` AND `FURNITURE_CATALOG.rollableSize`):**
```text
visualSize = 0.72 * geomMean + 0.18 * maxDim
```
- Round props to nearest `0.005 m` (`5 mm`), furniture to nearest `0.02 m` (`2 cm`).
- Replace the punishing `0.88` pickup multiplier in `docs/game.js` with **`PICKUP_RATIO = 1.02`** (`itemSize <= diam * 1.02` and `rollableSize <= diam * 1.02`).
- **Mathematical Proof:** Script-verified across all **67 rollable objects (48 props + 19 furniture combined)** → **`0` strict inversions** (down from **75**)! Every single prop and furniture piece unlocks in exact, intuitive visual order from a `3.9 cm` penny up to a `209.3 cm` sedan!

#### Complete Recommended `PROP_CATALOG` Table (All 48 Props, Sorted by Proposed `itemSize`)
| # | Prop ID | GLB `geomMean` | GLB `maxDim` | Old `itemSize` (req @0.88) | **New `itemSize`** | **New `reqDiam` (@1.02)** | Delta |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `penny_coin` | 4.0 cm | 7.4 cm | 0.070 (8.0 cm) | **`0.040`** | **3.9 cm** | -4.1 cm |
| 2 | `arcade_token` | 4.4 cm | 8.0 cm | 0.075 (8.5 cm) | **`0.045`** | **4.4 cm** | -4.1 cm |
| 3 | `sticky_note` | 5.1 cm | 10.5 cm | 0.092 (10.5 cm) | **`0.055`** | **5.4 cm** | -5.1 cm |
| 4 | `paperclip_pile` | 5.6 cm | 9.5 cm | 0.072 (8.2 cm) | **`0.060`** | **5.9 cm** | -2.3 cm |
| 5 | `battery_pack` | 6.2 cm | 9.5 cm | 0.085 (9.7 cm) | **`0.060`** | **5.9 cm** | -3.8 cm |
| 6 | `floppy_disk` | 5.3 cm | 11.5 cm | 0.110 (12.5 cm) | **`0.060`** | **5.9 cm** | -6.6 cm |
| 7 | `tamagotchi` | 6.3 cm | 9.6 cm | 0.082 (9.3 cm) | **`0.065`** | **6.4 cm** | -2.9 cm |
| 8 | `cassette_tape` | 6.0 cm | 12.5 cm | 0.105 (11.9 cm) | **`0.065`** | **6.4 cm** | -5.5 cm |
| 9 | `exposure_buck` | 4.9 cm | 15.0 cm | 0.128 (14.5 cm) | **`0.065`** | **6.4 cm** | -8.1 cm |
| 10 | `trial_cd` | 5.3 cm | 13.6 cm | 0.140 (15.9 cm) | **`0.065`** | **6.4 cm** | -9.5 cm |
| 11 | `game_cartridge` | 8.3 cm | 15.0 cm | 0.125 (14.2 cm) | **`0.085`** | **8.3 cm** | -5.9 cm |
| 12 | `mouse_ball` | 8.3 cm | 14.0 cm | 0.152 (17.3 cm) | **`0.085`** | **8.3 cm** | -9.0 cm |
| 13 | `stapler` | 9.1 cm | 18.0 cm | 0.180 (20.5 cm) | **`0.100`** | **9.8 cm** | -10.7 cm |
| 14 | `rent_bill` | 9.6 cm | 26.0 cm | 0.250 (28.4 cm) | **`0.115`** | **11.3 cm** | -17.1 cm |
| 15 | `coffee_mug` | 12.7 cm | 14.9 cm | 0.165 (18.8 cm) | **`0.120`** | **11.8 cm** | -7.0 cm |
| 16 | `soda_can` | 12.6 cm | 16.5 cm | 0.198 (22.5 cm) | **`0.120`** | **11.8 cm** | -10.7 cm |
| 17 | `vhs_tape` | 10.8 cm | 24.0 cm | 0.260 (29.5 cm) | **`0.120`** | **11.8 cm** | -17.7 cm |
| 18 | `ramen_cup` | 15.3 cm | 16.0 cm | 0.212 (24.1 cm) | **`0.140`** | **13.7 cm** | -10.4 cm |
| 19 | `desk_phone` | 19.5 cm | 24.0 cm | 0.240 (27.3 cm) | **`0.185`** | **18.1 cm** | -9.2 cm |
| 20 | `sneaker` | 18.5 cm | 30.0 cm | 0.275 (31.3 cm) | **`0.185`** | **18.1 cm** | -13.2 cm |
| 21 | `keyboard_90s` | 15.3 cm | 44.0 cm | 0.355 (40.3 cm) | **`0.190`** | **18.6 cm** | -21.7 cm |
| 22 | `magazine_pile` | 18.8 cm | 32.0 cm | 0.228 (25.9 cm) | **`0.195`** | **19.1 cm** | -6.8 cm |
| 23 | `donut_box` | 20.0 cm | 30.0 cm | 0.250 (28.4 cm) | **`0.200`** | **19.6 cm** | -8.8 cm |
| 24 | `textbook` | 19.6 cm | 34.0 cm | 0.310 (35.2 cm) | **`0.200`** | **19.6 cm** | -15.6 cm |
| 25 | `playdebt_console` | 20.5 cm | 36.0 cm | 0.395 (44.9 cm) | **`0.210`** | **20.6 cm** | -24.3 cm |
| 26 | `lava_lamp` | 22.4 cm | 44.0 cm | 0.340 (38.6 cm) | **`0.240`** | **23.5 cm** | -15.1 cm |
| 27 | `desk_lamp` | 25.9 cm | 36.0 cm | 0.280 (31.8 cm) | **`0.250`** | **24.5 cm** | -7.3 cm |
| 28 | `pizza_box` | 25.1 cm | 46.0 cm | 0.445 (50.6 cm) | **`0.265`** | **26.0 cm** | -24.6 cm |
| 29 | `shopping_basket` | 32.8 cm | 44.0 cm | 0.380 (43.2 cm) | **`0.315`** | **30.9 cm** | -12.3 cm |
| 30 | `printer_inkjet` | 34.1 cm | 46.0 cm | 0.440 (50.0 cm) | **`0.330`** | **32.4 cm** | -17.6 cm |
| 31 | `trash_bin` | 37.1 cm | 44.0 cm | 0.285 (32.4 cm) | **`0.345`** | **33.8 cm** | +1.4 cm |
| 32 | `pc_tower` | 37.6 cm | 48.0 cm | 0.460 (52.3 cm) | **`0.355`** | **34.8 cm** | -17.5 cm |
| 33 | `boombox` | 34.5 cm | 62.0 cm | 0.660 (75.0 cm) | **`0.360`** | **35.3 cm** | -39.7 cm |
| 34 | `cash_register` | 40.3 cm | 46.0 cm | 0.500 (56.8 cm) | **`0.375`** | **36.8 cm** | -20.0 cm |
| 35 | `crt_monitor` | 46.7 cm | 48.0 cm | 0.540 (61.4 cm) | **`0.420`** | **41.2 cm** | -20.2 cm |
| 36 | `microwave` | 44.4 cm | 58.0 cm | 0.600 (68.2 cm) | **`0.425`** | **41.7 cm** | -26.5 cm |
| 37 | `cardboard_box` | 47.9 cm | 50.0 cm | 0.480 (54.5 cm) | **`0.435`** | **42.6 cm** | -11.9 cm |
| 38 | `water_cooler` | 63.0 cm | 118.0 cm | 0.800 (90.9 cm) | **`0.665`** | **65.2 cm** | -25.7 cm |
| 39 | `office_chair` | 72.7 cm | 94.0 cm | 0.740 (84.1 cm) | **`0.695`** | **68.1 cm** | -16.0 cm |
| 40 | `nightstand` | 75.6 cm | 84.0 cm | 0.930 (105.7 cm) | **`0.695`** | **68.1 cm** | -37.6 cm |
| 41 | `crt_tv` | 77.2 cm | 82.0 cm | 0.890 (101.1 cm) | **`0.705`** | **69.1 cm** | -32.0 cm |
| 42 | `shopping_cart` | 83.6 cm | 98.0 cm | 0.860 (97.7 cm) | **`0.780`** | **76.5 cm** | -21.2 cm |
| 43 | `copy_machine` | 99.8 cm | 118.0 cm | 0.980 (111.4 cm) | **`0.930`** | **91.2 cm** | -20.2 cm |
| 44 | `arcade_cabinet` | 110.4 cm | 182.0 cm | 1.240 (140.9 cm) | **`1.120`** | **109.8 cm** | -31.1 cm |
| 45 | `vending_machine` | 125.8 cm | 202.0 cm | 1.080 (122.7 cm) | **`1.270`** | **124.5 cm** | +1.8 cm |
| 46 | `futon_bed` | 132.2 cm | 215.0 cm | 1.020 (115.9 cm) | **`1.340`** | **131.4 cm** | +15.5 cm |
| 47 | `executive_desk` | 131.6 cm | 225.0 cm | 1.160 (131.8 cm) | **`1.350`** | **132.4 cm** | +0.6 cm |
| 48 | `retro_sedan` | 205.2 cm | 365.0 cm | 1.820 (206.8 cm) | **`2.135`** | **209.3 cm** | +2.5 cm |

#### Complete Recommended `FURNITURE_CATALOG` Table (All 20 Pieces, Sorted by Proposed `rollableSize`)
| # | Furniture ID | GLB `geomMean` | GLB `maxDim` | Old `rollableSize` (req @0.88) | **New `rollableSize`** | **New `reqDiam` (@1.02)** | Delta |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `potted_plant` | 68 cm | 115 cm | 1.15 (131 cm) | **`0.70`** | **68.6 cm** | -62 cm |
| 2 | `file_cabinet` | 75 cm | 124 cm | 1.35 (153 cm) | **`0.76`** | **74.5 cm** | -79 cm |
| 3 | `floor_lamp` | 66 cm | 162 cm | 1.20 (136 cm) | **`0.76`** | **74.5 cm** | -62 cm |
| 4 | `tv_stand` | 76 cm | 130 cm | 1.50 (170 cm) | **`0.78`** | **76.5 cm** | -94 cm |
| 5 | `coffee_table` | 78 cm | 140 cm | 1.45 (165 cm) | **`0.82`** | **80.4 cm** | -84 cm |
| 6 | `dining_table` | 105 cm | 126 cm | 1.65 (188 cm) | **`0.98`** | **96.1 cm** | -91 cm |
| 7 | `study_desk` | 101 cm | 160 cm | 1.75 (199 cm) | **`1.02`** | **100.0 cm** | -99 cm |
| 8 | `bookshelf` | 98 cm | 172 cm | 1.75 (199 cm) | **`1.02`** | **100.0 cm** | -99 cm |
| 9 | `mall_bench` | 97 cm | 180 cm | 1.35 (153 cm) | **`1.02`** | **100.0 cm** | -53 cm |
| 10 | `kitchen_island` | 125 cm | 170 cm | 1.95 (222 cm) | **`1.20`** | **117.6 cm** | -104 cm |
| 11 | `drafting_table` | 120 cm | 185 cm | 2.05 (233 cm) | **`1.20`** | **117.6 cm** | -115 cm |
| 12 | `couch_sofa` | 124 cm | 210 cm | 1.85 (210 cm) | **`1.26`** | **123.5 cm** | -87 cm |
| 13 | `kitchen_counter` | 121 cm | 240 cm | 2.20 (250 cm) | **`1.30`** | **127.5 cm** | -123 cm |
| 14 | `vhs_shelf` | 127 cm | 260 cm | 2.05 (233 cm) | **`1.38`** | **135.3 cm** | -98 cm |
| 15 | `loft_bed` | 158 cm | 220 cm | 2.35 (267 cm) | **`1.54`** | **151.0 cm** | -116 cm |
| 16 | `conference_table` | 143 cm | 280 cm | 2.40 (273 cm) | **`1.54`** | **151.0 cm** | -122 cm |
| 17 | `display_pyramid` | 171 cm | 210 cm | 2.15 (244 cm) | **`1.62`** | **158.8 cm** | -85 cm |
| 18 | `mall_arch_kiosk` | 188 cm | 250 cm | 2.60 (295 cm) | **`1.80`** | **176.5 cm** | -119 cm |
| 19 | `mall_fountain` | 204 cm | 250 cm | 1.72 (195 cm) | **`1.92`** | **188.2 cm** | -7 cm |
| 20 | `ramp_wedge` | 86 cm | 140 cm | `Infinity` | **`Infinity`** | N/A | Structural ramp |

*Note on Gate Barricades after Resizing:* Because `pizza_box` drops from 50.6 cm → 26.0 cm and `boombox` drops from 75.0 cm → 35.3 cm, update Gate 2 barricades so they stay properly tiered above Gate 1:
- **Studio Gate 2:** replace `pizza_box` with `crt_monitor` (`41.2 cm`) + `cardboard_box` (`42.6 cm`).
- **Office Gate 2:** `crt_monitor` (`41.2 cm`) + `cardboard_box` (`42.6 cm`) works cleanly (or `water_cooler` `65.2 cm` if larger gate desired).
- **Mall Gate 2:** replace `boombox` with `water_cooler` (`65.2 cm`) + `office_chair` (`68.1 cm`).
- **Patrol Hazards (`patrol_hazard.glb`, `0.64×0.40×0.72 m`, `geomMean 56.9 cm`):** lower `rollableSize` from `0.85–1.05` (req 97–119 cm) → **`0.56`** (req **55 cm** on Studio/Office) and **`0.68`** (req **67 cm** on Mall).

---

## 2. Pickup Detection & Collision Bug Hunt in `docs/game.js`

Line-by-line code inspection + Node simulation across ball radii `r = 0.06, 0.15, 0.25, 0.45, 0.70, 1.00, 1.25 m` revealed **8 concrete bugs**:

### Bug 2.1 — CRITICAL: Ghost Wall Collisions & Through-Tabletop Vacuuming While Rolling Under Furniture (`docs/game.js:3126-3128`)
- **Code:**
  ```js
  // docs/game.js:3126-3128
  const dy = ballY - pos.y;
  const maxDy = currentRadius + rad + 0.13;
  if (dy > maxDy || dy < -maxDy) continue;
  ```
- **Failure Mechanism:** When the ball is rolling underneath open-leg furniture (`isUnderFurniture === true`, `ballBottom = 0`, `ballY = r`), the sweep loop does NOT check whether a tabletop (`p.surfaceY >= 0.35`) sits between the ball and `p`.
- **Simulated Proof:**
  - Under `coffee_table` (`h = 0.42 m`, `uc = 0.34 m`) at **24 cm diameter** (`r = 0.12 m`): a `donut_box` sitting ON TOP (`y = 0.468 m`) has `|dy| = 0.348 m <= maxDy = 0.12 + 0.15 + 0.13 = 0.40 m`. Since `donut_box` isn't edible yet, the player rolling under the table hits an **invisible mid-air brick wall** and scatters items! At **32 cm**, the ball **vacuums** `penny_coin` and `donut_box` straight through the wood tabletop from underneath while still slamming into `pizza_box`/`playdebt_console`/`crt_monitor` ghost walls above!
  - Same ghost-collision / through-tabletop bug triggers under `dining_table` (50–66 cm), `study_desk` (50–68 cm), `conference_table` (50–66 cm), and `drafting_table` (64–76 cm).
- **Fix:** If `isUnderFurniture` and `p.surfaceY >= Math.max(0.25, underFurnitureClearance - 0.05)` (i.e. `p` sits on top of the ceiling above you while you are underneath), `continue`! Also tighten overhead reach: `if (pos.y - rad > ballY + currentRadius + 0.04 && currentSupportY + 0.12 < p.surfaceY) continue;`.

### Bug 2.2 — CRITICAL: Big Ball Blocked by Low Furniture & Unable to Reach Tabletop Props (`docs/game.js:2401, 2449, 2452, 3119`)
- **Code:**
  - `docs/game.js:2401`: `if (roundActive && diam * 0.88 >= f.rollableSize && ballBottom < f.topY + 0.35)`
  - `docs/game.js:2449`: `if (ballBottom >= f.topY - climbMargin) continue;` (`climbMargin = 0.24` without ramp)
  - `docs/game.js:3119`: `const reach = currentRadius + rad * 0.85;`
- **Failure Mechanism:**
  1. When a **100–164 cm Katamari** (`r = 0.50–0.82 m`, up to **3.9× taller** than a 42 cm `coffee_table`!) rolls up to a `coffee_table` (`h = 0.42 m`) or `tv_stand` (`h = 0.56 m`) on the floor, `ballBottom = 0 < f.topY - 0.24`, so it CANNOT step up onto the table from the floor and CANNOT absorb it (needs 165–170 cm) — it slams into a knee-high table like an impassable concrete wall!
  2. Even worse, because the furniture OBB holds the ball's surface flush outside the table edge (`dist = halfD + r`), ANY prop sitting even `0.15 m` inside the tabletop edge with `colliderRadius < 0.176 m` (all Tier 0 & Tier 1 props: coins, notes, mugs, cans, ramen, phones, VHS tapes, donut boxes, desk lamps, lava lamps) has `reach = r + rad * 0.85 < r + 0.15` — **mathematically unreachable** even while the 1.4 m Katamari visually towers over and clips into the tabletop!
- **Fix:**
  1. Adopt the unified `rollableSize` table (Section 1C) so `tv_stand` eats at **76.5 cm** and `coffee_table` at **80.4 cm**.
  2. Scale natural step-up tolerance with ball radius (`climbMargin = Math.max(0.24, currentRadius * 0.72)` in BOTH `getGroundY` line 1985 and `resolveFurnitureCollisions` line 2448) so a large ball (`r >= 0.58 m`) naturally rolls straight up onto a 42 cm coffee table without needing a tiny skateboard ramp!
  3. Allow large balls whose upper hemisphere towers over a table (`ballY + currentRadius > p.surfaceY + 0.05` AND `currentRadius >= f.topY * 0.65`) slightly generous horizontal sweep (`reach = currentRadius * 1.12 + rad`) for small edible props (`canEat === true`).

### Bug 2.3 — CRITICAL: 114/114 `underHost` Secret Stashes Become Permanently Visible-Yet-Unreachable Once Outgrowing `underClearance` (`docs/game.js:2411-2419`)
- **Code:** `docs/game.js:2412`: `if (uc > 0 && ballTop <= uc + 0.02 && ballBottom < 0.14)`
- **Simulation Proof (All 3 Maps):**
  - Studio (`36/36` stashes), Office (`38/38` stashes), Mall (`40/40` stashes) — **100% of `underHost` stashes** sit in a massive **locked-out dead zone** once the ball outgrows `underClearance + 2 cm`:
    - Under `coffee_table`: locked out from **`36 cm → 165 cm`** (`129 cm` dead zone!).
    - Under `study_desk`: locked out from **`68 cm → 199 cm`** (`131 cm` dead zone — and `pc_tower` underneath only has a **`15.7 cm` pickup window** from `52.3 cm → 68 cm`!).
    - Under `conference_table`: `pc_tower` has a razor-thin **`13.7 cm` window** (`52.3 cm → 66 cm`), then locked out for **`207 cm`** (`66 cm → 273 cm`)!
    - Under `mall_arch_kiosk`: locked out for **`201 cm`** (`94 cm → 295 cm`)!
  - Players visibly see shiny loot sitting right under the table on the floor, roll right up with a giant 120 cm Katamari, and bounce off the table unable to pick up tiny items underneath!
- **Fix:**
  1. Lowering `rollableSize` per Section 1C cuts every dead zone in half (`coffee_table` eats at 80 cm, `study_desk` at 100 cm, `conference_table` at 151 cm).
  2. When a player bumps/shakes a furniture piece (`shakeFurniture`, `game.js:2238`) while too big to fit underneath (`diam > uc`), **also flush `underHost` props outward** from under the table toward the player! Currently line 2238 (`if (p.surfaceY <= 0.1 && !p.shelfHost) continue;`) explicitly skips `underHost` props!

### Bug 2.4 — HIGH: Hidden `0.88` Penalty Multiplier Everywhere (`docs/game.js:2401, 2464, 2594, 3132`)
- **Code:**
  - `docs/game.js:2401` & `2464`: `diam * 0.88 >= f.rollableSize`
  - `docs/game.js:2594`: `diam * 0.88 >= h.rollableSize`
  - `docs/game.js:3132`: `p.spec.itemSize <= diam * 0.88`
- **Impact:** Forces the ball to look visibly **larger than the object** (up to `1.51× maxDim` on `ramen_cup`, `1.36×` on `soda_can`, `1.28×` on `crt_monitor`) while still bouncing off!
- **Fix:** Replace `0.88` with a single `const PICKUP_RATIO = 1.02;` constant across all 4 call sites (and update hazard hint text at line 2638 `h.rollableSize / PICKUP_RATIO`).

### Bug 2.5 — HIGH: 45/45 Shelf Props Unpickable Directly From Floor & Unflagged `shelfHost` (`docs/game.js:1399, 2238, 3119` + `docs/maps.js`)
- **Findings:** Across Studio (14), Office (19), and Mall (12), **45 of 45** props placed on `bookshelf` (`d = 0.42 m`, `halfD = 0.21 m`) and `vhs_shelf` (`d = 0.52 m`, `halfD = 0.26 m`) sit at local `lz = 0` on non-climbable shelves AND omit `shelfHost: true` in `docs/maps.js`. Because the shelf OBB holds the ball at `halfD + r` (`0.21–0.26 m` from the prop), while `reach = r + rad * 0.85` (`rad * 0.85 = 0.04–0.12 m`), **zero shelf props can ever be picked up directly from the floor at ANY ball size** (even at 195 cm!) unless the player happens to slam hard enough (`>= 1.45 m/s`) to shake them down.
- **Fix:** When `p` sits on a `shelfHost` furniture piece and `canEat` is true and the ball's vertical span covers `p.surfaceY` (`ballBottom <= p.surfaceY && ballTop >= p.surfaceY + 0.05`), expand horizontal reach by `+0.22 m` so brushing against a bookshelf/VHS rack smoothly sweeps edible items right off the shelf! Also stamp `shelfHost: true` on all shelf props in `docs/maps.js`.

### Bug 2.6 — MEDIUM: Stale `diam`, `ballX`, `ballY`, `ballZ` Inside the 500-Prop Loop (`docs/game.js:3065-3145`)
- **Code:** Lines 3065–3069 hoist `const diam = currentRadius * 2; const ballX = ballRoot.position.x; ...` BEFORE the `for` loop.
- **Impact:** If `absorbProp(p)` grows `currentRadius`, `diam` remains stale for remaining props in the same frame; if a non-eatable prop pushes `ballRoot.position.x/z` at lines 3139–3140, remaining props still test against pre-push `ballX/ballZ`, causing multi-hit bounces or missed pickups in tight prop clusters (like Gate barricades).
- **Fix:** Re-read `ballX/ballY/ballZ/diam` after `absorbProp(p)` or push-out (or use `let` variables updated in-place).

### Bug 2.7 — MEDIUM: Lumpy Visual Katamari Silhouette Exceeds Physics `reach` (`docs/game.js:2679, 3119`)
- **Code:** Attached props embed at `currentRadius * 0.84` (line 2679) so large attached props stick out **`+15% to +30%`** beyond `currentRadius`, making the ball look much wider on screen than its core sphere. Meanwhile, small flat floor props (`penny_coin`, `sticky_note`, `paperclip_pile`) have tiny `colliderRadius` (`0.042–0.056 m`), giving `reach = currentRadius + 0.036 m`. When the ball is large (`r >= 0.45 m`), its visibly lumpy outer rim rolls right over small floor props without collecting them!
- **Fix:** For edible props (`canEat === true`), use `const eatReach = currentRadius * 1.12 + Math.max(rad, 0.08);` (while keeping `solidReach = currentRadius + rad * 0.85` for non-edible obstacle push-out so you don't snag on unpickable items!).

### Bug 2.8 — MEDIUM: Redundant Furniture Absorption Check + 6 Isolated Elevated Props Without Direct Ramps (`docs/game.js:2401, 2464` + `docs/maps.js`)
- `resolveFurnitureCollisions` checks `diam * 0.88 >= f.rollableSize` at line 2401 AND repeats the exact same check at line 2464 with zero extra reach margin (`distSq < r * r`), whereas props get `+rad * 0.85`. Adding `+0.08` reach for edible furniture makes sweeping skinny `floor_lamp`/`potted_plant`/`file_cabinet` feel crisp instead of glancing off.
- **6 elevated furniture pieces host props with NO ramp/bridge leading to them:**
  - Studio: `file_cabinet@(-11.45, 8.2)` (1 prop: `lava_lamp`), `kitchen_counter@(9.2, 11.4)` (3 props).
  - Office: `file_cabinet@(-5.6, 6.8)` (1 prop: `lava_lamp`), `kitchen_counter@(0.5, 12.1)` (4 props).
  - Mall: `tv_stand@(-7.4, 1.0)` (3 props). *(Plus `display_pyramid` has 9 props reached via Tier 1 skateboard/book_steps ramp.)*

---

## 3. Difficulty & Pacing Forensic Audit

### 3A. Sluggish Acceleration & Slow Map Traversal (`docs/game.js:18-22, 676-678, 2867-2885`)
Simulated exact kinematics from `docs/game.js` (`BASE_MAX_SPEED = 4.35`, `BASE_ACCEL = 2.05`, `MASS_ACCEL_DROP = 0.57`, `initMult = 0.68`, `DECEL = 1.45`, analog curve `pow(mag, 1.55)`):

| Ball Diameter | Current Max Speed | Current Init Accel | **Time to 80% Spd** | **Time to 95% Spd** | **Time to Cross 24 m** | Proposed Max Speed | **Proposed Time to 95% Spd** | **Proposed 24 m Cross** |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 cm | 3.61 m/s | 1.39 m/s² | 1.76 s | **2.04 s** | 7.78 s | 4.40 m/s | **1.12 s** | 6.06 s |
| 30 cm | 4.06 m/s | 1.37 m/s² | 2.01 s | **2.33 s** | 7.21 s | 4.88 m/s | **1.26 s** | 5.60 s |
| 60 cm | 4.81 m/s | 1.34 m/s² | 2.45 s | **2.83 s** | 6.56 s | 5.69 m/s | **1.50 s** | 5.03 s |
| 100 cm | 5.81 m/s | 1.29 m/s² | 3.07 s | **3.55 s** | 6.10 s | 6.76 m/s | **1.83 s** | 4.54 s |
| 160 cm | 7.31 m/s | 1.21 m/s² | 4.10 s | **4.74 s** | 5.91 s | 8.36 m/s | **2.36 s** | 4.15 s |
| 220 cm | 8.81 m/s | 1.14 m/s² | 5.25 s | **6.07 s** | 6.09 s | 9.97 m/s | **2.95 s** | 4.01 s |

**Why it feels "too hard" / sluggish:**
- Every time the player bumps a table or turns around at 100–160 cm, it takes **3.5–4.7 seconds** just to get back up to speed!
- `pow(rawMag, 1.55)` cuts half-stick thumbstick deflection (`0.5`) down to **`0.34` speed**, making portrait mobile play feel agonizingly slow.

### 3B. Grind-Heavy Progression & Gate Clearance Counts (All 3 Maps)
Simulated full seeded spawns (`populateMapProps`) with exact `growthVolume` & `0.88` pickup math:

| Map | Start → Quota (S-Rank) | Total Spawned | Zone 1 Cap (All / Floor-Only) | Gate 1 Req (`items` typical / greedy) | Gate 2 Req (`items` typical) | Quota (`items` typical) | S-Rank (`items` typical) |
|---|---|---:|---:|---:|---:|---:|---:|
| **1. Studio '95** | 12 → 65 cm (95 cm) | 518 | 61.8 cm / 52.7 cm | 32.4 cm (**74** / 38) | 50.6 cm (**182**) | 65 cm (**283**) | 95 cm (**449** = 87% of map!) |
| **2. Office '97** | 14 → 74 cm (108 cm) | 488 | 64.6 cm / 45.8 cm | 32.4 cm (**70** / 35) | 54.5 cm (**212**) | 74 cm (**330**) | 108 cm (**439** = 90% of map!) |
| **3. Mall '99** | 18 → 140 cm (200 cm) | 501 | 69.7 cm / 59.0 cm | 54.5 cm (**180** / 67) | 75.0 cm (**288**) | 140 cm (**426** = 85%!) | 200 cm (**473** = 94% of map!) |

**Key Pacing Failures:**
1. **Mall Gate 1 is a brutal brick wall:** A typical player must collect **180 out of 223 items (81% of the entire starting Video Store!)** just to break through Gate 1 (`cardboard_box`, 54.5 cm)! And reaching the 140 cm Quota requires **426 of 501 items (85% of the entire map)**!
2. **S-Rank requires 87%–94% map completion** of props (because furniture `rollableSize` was inflated to 165–295 cm, players couldn't eat furniture until AFTER S-Rank!). Fixing furniture `rollableSize` (Section 1C) immediately unlocks joyful late-game furniture snowballing!
3. **Bump Scatter Friction (`game.js:2039-2090`):** `SLAM_IMPACT_MIN = 4.4 m/s` is LOWER than cruising speed once the ball reaches `50 cm` (`maxSpd = 4.55 m/s`)! So simply **driving at normal top speed** into an unpickable chair, wall, or inflated coffee table triggers hitstop + item scatter!
4. **Narrow Bridges & Steep Climbs (`docs/maps.js`):**
   - **14 bridges are only `0.84–0.90 m` wide** (Studio: 4, Office: 9, Mall: 1) — as soon as the Katamari grows past `60 cm`, any tiny thumbstick wobble drops you off the sky-bridge!
   - **10 climbs exceed `23°` slope** (up to **`28.5°`** on Office Ramp #14 `book_steps`, **`27.5°`** on Mall Ramp #19 `pallet`, **`26.4°`** on Mall Ramps #20/#24, **`25.1°`** on Mall Ramp #18 `ironing_board`, **`25.0°`** on Office Ramp #13 narrow `0.62 m`-wide `binder`!).

### 3C. Concrete Difficulty & Game-Feel Tuning Numbers
| Parameter | Current Value | **Recommended Value** | Rationale |
|---|---:|---:|---|
| `PICKUP_RATIO` (lines 2401, 2464, 2594, 3132) | `0.88` | **`1.02`** | Visual honesty — if the ball looks big enough, it eats it! |
| `BASE_MAX_SPEED` (line 18) | `4.35` | **`5.10`** | Snappier traversal across 20–28 m arenas (~1.5–2 s faster crossing). |
| `getMaxSpeed(r)` formula (line 677) | `BASE * (0.76 + r * 1.15)` | **`BASE * (0.80 + r * 1.05)`** | Nimbler starter speed (`4.4 m/s` at 12 cm). |
| `BASE_ACCEL` / `MASS_ACCEL_DROP` (lines 19–20) | `2.05` / `0.57` | **`4.20` / `0.90`** | Cuts 0→95% ramp-up from `2.0–6.1 s` to **`1.1–2.9 s`**! |
| Standstill accel floor (line 2885) | `0.68 + 0.32 * ratio` | **`0.80 + 0.20 * ratio`** | Instant tactile launch off the line. |
| `DECEL` / `BRAKE_DECEL` (lines 21–22) | `1.45` / `4.60` | **`2.40` / `7.20`** | Tighter, cleaner cornering without sliding off ramps/bridges. |
| Analog curve exponent (line 2867) | `pow(rawMag, 1.55)` | **`pow(rawMag, 1.20)`** | Responsive mobile thumbstick without dead sluggishness. |
| `SLAM_IMPACT_MIN` (line 25) | `4.4 m/s` | **`Math.max(5.8, getMaxSpeed() * 1.18)`** | Normal cruising NEVER scatters your items — only reckless high-speed Dash rams or Patrol Bots do! |
| Prop `growthVolume` multiplier | `1.0×` | **`1.28×` across Tier 0–3** | Cuts Gate 1 grind from 70–180 items down to a breezy **30–55 items** (~30–45 s)! |
| Stage Quotas / S-Rank / Timers | Studio 65/95 (210s)<br>Office 74/108 (225s)<br>Mall 140/200 (240s) | **Studio 60 / 90 cm (210s)**<br>**Office 70 / 105 cm (225s)**<br>**Mall 125 / 185 cm (240s)** | Achievable on a first casual run while still rewarding mastery & furniture rampages! |
| Minimum Bridge Width / Max Ramp Slope | `0.84 m` / `28.5°` | **`>= 1.15 m` wide** / **`<= 19°` slope** | Eliminates frustrating mid-bridge fall-offs and steep ramp snags; boost centering assist to `0.95 m/s` on bridges. |

---

## 4. Stage Identity & "Mall Doesn't Feel Like a Mall" Audit

### 4A. Forensic Proof of Copy-Paste Homogeneity Across All 3 Stages
| Structural Dimension | Map 1: Studio '95 | Map 2: Office '97 | Map 3: Mall '99 | Homogeneity Problem |
|---|---|---|---|---|
| **Arena Footprint** | `24×24 m` square | `26×26 m` square | `28×28 m` square | Nearly identical square boxes |
| **Zone Split Geometry** | SW → East Door (`x=1.5`) → SE → North Door (`z=0`) → North | SW → East Door (`x=2.4`) → SE → North Door (`z=0.8`) → North | SW → East Door (`x=-0.8`) → SE → North Door (`z=0`) → North | **Literally the exact same T-shaped 3-box template on all 3 maps!** |
| **Sky / Fog / Lighting** | `#221d2e` / `#262234` + hardcoded warm light | `#1d232b` / `#222933` + **same hardcoded light** | `#1c1828` / `#201d2e` + **same hardcoded light** | All 3 feel like dim night-time purple/grey boxes! |
| **Floor / Rug Reuse** | `carpet`, `kitchen_floor`, `4× rug_accent` | `office_floor`, `kitchen_floor`, `carpet`, `3× rug_accent` | `mall_floor`, **`kitchen_floor`**, **`office_floor`**, `3× rug_accent` | Mall Food Court uses apartment `kitchen_floor`; Parking Lot uses `office_floor`! |
| **Prop Overlap** | 40 prop types | 42 prop types | 40 prop types | **34 props (~85%) are shared across ALL 3 maps!** (`ramen_cup`, `textbook`, `sneaker`, `playdebt_console`, `lava_lamp`, `desk_lamp`, `pc_tower`, `printer_inkjet` everywhere!) |
| **Furniture Overlap** | 13 types (1 unique: `loft_bed`) | 13 types (**0 unique!!**) | 13 types (5 unique + **8 apartment/office clones!**) | **7 furniture types shared across ALL 3 maps** (`study_desk`, `coffee_table`, `kitchen_counter`, `drafting_table`, `tv_stand`, `dining_table`, `potted_plant`)! |
| **Climb Visual Reuse** | `skateboard`, `book_steps`, `binder`, `ruler`, `ironing_board` | **Exact same 5 climbs** (incl. `2× ironing_board` & `3× skateboard`!) | **Exact same 5 climbs** (incl. **`4× ironing_board`**, `4× skateboard`, `5× book_steps`!) + `3× pallet` | **Why are there 4 leaning apartment ironing boards inside a 1999 shopping mall?!** |

### 4B. Concrete 3-Stage Differentiation Spec

#### Stage 1: STUDIO APARTMENT '95 — *Warm Golden-Hour Cozy Micro-Loft*
- **Footprint & Layout:** Tight, intimate **`20×20 m`** (`halfSize: 10.0`) open-concept L-loft (warm living/gaming pit + raised sleeping loft + kitchenette nook — NO rigid corporate cross-wall box split!).
- **Atmosphere & Lighting:** Golden-hour warm sunset! `skyColor: 0x3a2538`, `fogColor: 0x452b3b`, warm golden sun `DirectionalLight(0xffcf96, 1.55)` + cozy peach-indigo `HemisphereLight(0xffe6cc, 0x4a3552, 1.15)` + sunlit window beams.
- **Exclusive/Authentic Furniture ONLY:** `loft_bed`, `couch_sofa`, `coffee_table`, `tv_stand`, `study_desk`, `bookshelf`, `kitchen_counter`, `kitchen_island`, `dining_table`, `floor_lamp`, `potted_plant`. *(ZERO `conference_table`, ZERO `file_cabinet`, ZERO `mall_*`, ZERO `vhs_shelf`.)*
- **Authentic Climbs ONLY:** `skateboard`, `book_steps`, `ironing_board`, `ruler`. *(ZERO `pallet`, ZERO `binder`, ZERO escalators.)*
- **Curated Apartment Props ONLY:** `penny_coin`, `battery_pack`, `cassette_tape`, `tamagotchi`, `game_cartridge`, `floppy_disk`, `coffee_mug`, `soda_can`, `ramen_cup`, `magazine_pile`, `rent_bill`, `vhs_tape`, `sneaker`, `textbook`, `lava_lamp`, `keyboard_90s`, `playdebt_console`, `pizza_box`, `pc_tower`, `cardboard_box`, `crt_monitor`, `microwave`, `boombox`, `crt_tv`, `nightstand`, `futon_bed`. *(Remove `shopping_basket`, `shopping_cart`, `cash_register`, `arcade_token`, `copy_machine`, `water_cooler`, `executive_desk`.)*

#### Stage 2: CORPORATE OFFICE '97 — *Bright Cool-Fluorescent Cubicle Bullpen & Glass Boardroom*
- **Footprint & Layout:** **`26×26 m`** (`halfSize: 13.0`) **asymmetric corporate floorplan** — a **long central fluorescent corridor** (`x = -2..+2`) flanked by a **modular 4-pod Cubicle Bullpen** (low fabric partitions with real desk clusters + wheeled chairs), a **Glass-Walled Boardroom** (with translucent blue-tinted glass partition panels), a dedicated **Copy/Mail Room** (wall of copiers & file cabinets), and the **North Executive Corner Office**!
- **Atmosphere & Lighting:** Stark, crisp **4500K office-fluorescent daylight**! `skyColor: 0x263442`, `fogColor: 0x2c3b4a`, crisp cool-white `DirectionalLight(0xdff2ff, 1.45)` + sterile blue-grey `HemisphereLight(0xeef8ff, 0x3b4a5e, 1.25)`. Ceiling fluorescent light strips overhead!
- **Exclusive/Authentic Office Furniture ONLY:** `study_desk` (cubicle desks), `conference_table`, `file_cabinet` (rows & towers), `drafting_table`, `bookshelf` (binders/manuals), `couch_sofa` (reception waiting area), `potted_plant` (corporate ficus). *(ZERO `loft_bed`, ZERO `kitchen_island`, ZERO `tv_stand`, ZERO `ironing_board` ramps, ZERO `skateboard` ramps, ZERO `rug_accent` bedroom rugs!)*
- **Authentic Office Climbs ONLY:** `binder` (3-ring binder ramps), `book_steps` (manual/archive stacks), `ruler` (metal/wood desk bridges). *(ZERO `ironing_board`, ZERO `skateboard`, ZERO `pallet`!)*
- **Curated Office Props ONLY:** `paperclip_pile`, `sticky_note`, `floppy_disk`, `exposure_buck`, `trial_cd`, `mouse_ball`, `coffee_mug`, `stapler`, `soda_can`, `desk_phone`, `rent_bill` (invoices), `donut_box`, `desk_lamp`, `trash_bin`, `keyboard_90s`, `printer_inkjet`, `pizza_box` (corporate pizza party!), `pc_tower`, `cardboard_box` (banker's boxes), `crt_monitor`, `microwave` (breakroom), `office_chair`, `water_cooler`, `copy_machine`, `vending_machine`, `executive_desk`. *(Remove `tamagotchi`, `game_cartridge`, `cassette_tape`, `vhs_tape`, `sneaker`, `lava_lamp`, `playdebt_console`, `boombox`, `shopping_basket`, `shopping_cart`, `arcade_token`!)*

#### Stage 3: DEAD STRIP MALL '99 — *Unmistakable 2-Story 1990s Neon Shopping Mall Concourse*
- **Footprint & Layout (BREAK THE T-BOX TEMPLATE COMPLETELY!):**
  - **`30×30 m`** (`halfSize: 15.0`) **Grand Open-Atrium 2-Story Concourse** running **North–South** down a wide checkered terrazzo promenade (NOT a 2-room wall box!):
    - **Center Spine (Ground Floor, `y = 0`):** Huge **Central Atrium Fountain** surrounded by **Mall Palm Planters (`mall_planter.glb`)**, **Mall Benches**, and **Atrium Canopy Kiosks** (`mall_arch_kiosk`), flanked left and right by **Glowing Neon Storefront Marquee Arches (`storefront_arch.glb`)** clearly branding **3 unmistakable mall wings**:
      - **West Wing:** **`VIDEO`** (Blockbuster-style VHS Rental Store with `display_pyramid` & `vhs_shelf` aisles)
      - **East Wing:** **`ARCADE`** (row of glowing `arcade_cabinet` machines, neon carpet patch, tokens, boomboxes)
      - **South Wing:** **`FOOD COURT`** (pedestal `dining_table` cluster + food counter + `vending_machine` wall — on bright terrazzo/food-court tile, NOT apartment `kitchen_floor`!)
    - **2nd-Floor Mezzanine Balconies (`mall_balcony.glb`, `y = 1.60 m`)** wrapping the East & West upper concourse with **wide `1.6 m` Motorized-Style Escalator Ramps (`escalator_ramp.glb`, gentle `18°` slope)** climbing smoothly from the ground concourse right up onto the 2nd-floor promenade overlooking the fountain!
    - **North Exit:** Wide open glass mall entrance leading directly onto a **Real Asphalt Parking Lot** (dark asphalt texture — NOT `office_floor`! — with yellow parking stripes, shopping cart corrals, light poles, and 4 `retro_sedan` cars!).
- **Atmosphere & Lighting:** Vibrant **1990s Vaporwave Mall Neon + Skylight Daylight**! `skyColor: 0x261d3a`, `fogColor: 0x2d2144`, bright turquoise-skylight `HemisphereLight(0xdff8ff, 0x5c366b, 1.25)` + warm-magenta accent `DirectionalLight(0xffe0f5, 1.38)` + glowing cyan/magenta neon marquee signage!
- **4 Mandatory New `.glb` Architectural Assets for Mall '99:**
  1. `escalator_ramp.glb` — Wide (`1.5–1.6 m`), gentle (`~18°`), metallic-ribbed 90s mall escalator with glowing teal side glass handrails! Replaces all `ironing_board` / `book_steps` / `skateboard` climbs inside the mall.
  2. `mall_balcony.glb` — Elevated 2nd-floor mezzanine concourse walkway (`h = 1.60 m`, `underClearance = 1.15 m` so players can roll both UNDER the arcade overhang and UP onto the 2nd floor!).
  3. `mall_planter.glb` — Iconic 90s tiered pastel-tile atrium planter with sculptural potted palm tree (replaces generic apartment `potted_plant`).
  4. `storefront_arch.glb` — Bold glowing neon-tube 90s mall storefront header arch (`VIDEO` cyan/yellow, `ARCADE` hot-pink/violet, `FOOD COURT` coral/teal) framing each mall wing!
- **STRICTLY BANNED FROM MALL '99:**
  - **ZERO** `study_desk`, **ZERO** `coffee_table`, **ZERO** `kitchen_counter`, **ZERO** `kitchen_island`, **ZERO** `conference_table`, **ZERO** `drafting_table`, **ZERO** `loft_bed`, **ZERO** `tv_stand`, **ZERO** `ironing_board`, **ZERO** `book_steps`, **ZERO** `binder`, **ZERO** `ruler`, **ZERO** `kitchen_floor`, **ZERO** `office_floor`, **ZERO** `rug_accent`!
- **Curated Mall Props ONLY:** `arcade_token`, `penny_coin`, `tamagotchi`, `cassette_tape`, `game_cartridge`, `trial_cd`, `soda_can`, `ramen_cup` (food court noodles), `donut_box` (pretzel/donut box), `vhs_tape`, `magazine_pile`, `sneaker` (shoe store!), `lava_lamp` (Spencer's novelty!), `playdebt_console` (electronics kiosk!), `pizza_box` (Sbarro slice box!), `shopping_basket`, `trash_bin`, `cardboard_box`, `cash_register`, `boombox`, `crt_tv` (electronics window), `water_cooler`, `shopping_cart`, `vending_machine`, `arcade_cabinet`, `retro_sedan`. *(Remove `paperclip_pile`, `sticky_note`, `stapler`, `mouse_ball`, `desk_phone`, `desk_lamp`, `printer_inkjet`, `pc_tower`, `keyboard_90s`, `office_chair`, `copy_machine`, `executive_desk`, `futon_bed`!)*

---

## 5. Actionable Fix Priority Checklist for Engineering

1. **P0 — Sizing & Multiplier Unification (`docs/maps.js` + `docs/game.js` + Godot mirror):**
   - Replace `0.88` with `PICKUP_RATIO = 1.02` at `docs/game.js:2401, 2464, 2594, 3132` (and hint at `2638`).
   - Apply the complete 68-item unified `itemSize` / `rollableSize` table from **Section 1C** (`0.72 * geomMean + 0.18 * maxDim` → **0 inversions**).
   - Update Gate 2 barricades (Studio: `crt_monitor` + `cardboard_box`; Mall: `water_cooler` + `office_chair`) and Patrol Hazard `rollableSize` (`0.56` / `0.68`).
2. **P0 — Physics & Pickup Bug Fixes (`docs/game.js`):**
   - Fix **Bug 2.1** (through-tabletop ghost collisions/vacuuming when `isUnderFurniture`, line `3126`).
   - Fix **Bug 2.2** (scale natural step-up `climbMargin = Math.max(0.24, currentRadius * 0.72)` at lines `1985` & `2448`, plus generous sweep for edible props on low furniture).
   - Fix **Bug 2.3** (allow `shakeFurniture` at line `2238` to flush `underHost` stashes out from under tables when ball > `underClearance`).
   - Fix **Bug 2.5** (allow direct sweeping of edible shelf props from the floor at line `3119`, plus `shelfHost: true` in `docs/maps.js`).
   - Fix **Bug 2.6 & 2.7** (keep `ballX/ballY/ballZ/diam` fresh inside the prop loop; use `eatReach = currentRadius * 1.12 + Math.max(rad, 0.08)` for edible props and `+0.08` reach for edible furniture).
3. **P1 — Kinematics, Difficulty & Ramp Polish (`docs/game.js` + `docs/maps.js`):**
   - Apply Section 3C tuning (`BASE_MAX_SPEED = 5.10`, `BASE_ACCEL = 4.20`, `MASS_ACCEL_DROP = 0.90`, `DECEL = 2.40`, `BRAKE_DECEL = 7.20`, `pow(mag, 1.20)`, `SLAM_IMPACT_MIN = Math.max(5.8, getMaxSpeed() * 1.18)`, `1.28×` Tier 0–3 `growthVolume`).
   - Widen all sky-bridges to `>= 1.15 m` and flatten all climbs to `<= 19°`.
4. **P1 — True 3-Stage Identity & Mall Architecture Overhaul (`tools/` + `docs/assets/` + `docs/maps.js` + `docs/game.js`):**
   - Sculpt & export the 4 new Mall `.glb` landmarks (`escalator_ramp.glb`, `mall_balcony.glb`, `mall_planter.glb`, `storefront_arch.glb`) + real Mall asphalt parking texture & per-map lighting/sky presets in `buildMapEnvironment`.
   - Rebuild Studio '95 (`20×20 m` warm sunset loft), Office '97 (`26×26 m` bright fluorescent corridor/bullpen/glass boardroom), and Mall '99 (`30×30 m` 2-story neon concourse + escalators + mezzanine + parking lot) with strict per-stage furniture/prop/climb curation!
