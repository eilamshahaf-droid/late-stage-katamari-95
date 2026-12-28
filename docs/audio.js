/**
 * StudioAudio — Zero-External-Asset Web Audio & Adaptive Music Engine for Late-Stage Katamari '95
 *
 * Features:
 * - 4 distinct looping 128-step (A -> B -> C Chorus -> Hook) procedural 90s Shibuya-kei /
 *   lounge / vapor-funk soundtracks driven by a drift-free Web Audio lookahead scheduler:
 *     1. "studio" (112 BPM, F Major)  — Warm 90s Shibuya-kei / lo-fi bedroom funk + vocaloid chorus
 *     2. "office" (118 BPM, C Major)  — Satirical 90s corporate elevator bossa-nova + scat vocaloid
 *     3. "mall"   (126 BPM, G Major)  — High-energy 90s Shibuya mall-pop / vapor-funk + choir hook
 *     4. "review" ( 96 BPM, F Major)  — Chill lounge-jazz epilogue chords for the round-end screen
 * - Playful Katamari-style dual-bandpass formant synth-choir ("la-la-la") vocaloid lead in C/Hook
 *   sections + crisp drum fills every 32 steps
 * - Dynamic Adaptive Music Layers via `setEnvironmentState({ elevated, underFurniture, progress })`:
 *     * `underFurniture`: smooth low-pass muffle sweep (9500 Hz -> 780 Hz -> 9500 Hz)
 *     * `elevated`: sparkling high-octave glockenspiel / celesta counter-accents on off-beats
 *     * `progress > 0.55`: extra upbeat 16th hi-hat shimmer + punchier bass energy
 *     * `progress >= 1.0`: joyful celebratory brass & choir harmonies unlocked!
 * - Rich Material-Specific Foley ("metal", "paper", "plastic", "glass", "heavy") with
 *   key-synced pentatonic combo climbing (combo 0..12)
 * - Tactile bumps, furniture bump-to-shake rattle, cozy under-furniture whoosh,
 *   high-landmark summit celesta chime, hidden-stash discovery sparkle, turbo dash,
 *   brake skid, landing thump, zone/quota fanfares, win/loss jingles, and smooth roll hum
 * - Safe mobile iOS Safari & Android Chrome AudioContext unlock + gentle master compressor
 */

const LOOKAHEAD_MS = 25;
const SCHEDULE_AHEAD_SEC = 0.115;
const MAX_STEPS_PER_TICK = 6;
const DEFAULT_MUSIC_GAIN = 0.165;
const DEFAULT_SFX_GAIN = 0.88;
const OPEN_MUSIC_CUTOFF = 9500;
const UNDER_MUSIC_CUTOFF = 780;
const STEPS_PER_LOOP = 128;

const PENTATONIC_OFFSETS = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28];

// Dual-bandpass resonant vowel formants [F1 Hz, F2 Hz, Q1, Q2] for Katamari "la-la-la" choir
const FORMANT_VOWELS = {
  la: [740, 1220, 4.8, 5.8],
  ah: [760, 1180, 4.6, 5.5],
  oh: [500, 960, 5.0, 6.0],
  oo: [360, 860, 5.2, 6.2],
  ee: [330, 2240, 5.0, 6.4],
};

function midiToHz(midi) {
  return 440 * Math.pow(2, (midi - 69) / 12);
}

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

/**
 * Pure helper to map any Late-Stage Katamari '95 prop/furniture ID + tier
 * onto one of StudioAudio's 5 foley material tags:
 *   "metal" | "paper" | "plastic" | "glass" | "heavy"
 *
 * Covers all 48 props (including the 10 Sprint 5 props) and all 20 furniture landmarks
 * (including loft_bed, conference_table, mall_arch_kiosk, drafting_table).
 */
export function inferMaterialTag(propId = "", tier = 0) {
  const id = String(propId || "").toLowerCase();

  // Sparkling ceramic / glass items (checked before tier/heavy so CRT TV/monitor & lamps sparkle)
  if (
    id.includes("lava_lamp") ||
    id.includes("desk_lamp") ||
    id.includes("coffee_mug") ||
    id.includes("crt_tv") ||
    id.includes("crt_monitor") ||
    id.includes("lamp") ||
    id.includes("mug") ||
    id.includes("glass")
  ) {
    return "glass";
  }

  // Tier 4+ macro items and big architectural landmarks
  if (tier >= 4) return "heavy";
  if (
    id.includes("loft_bed") ||
    id.includes("conference_table") ||
    id.includes("mall_arch_kiosk") ||
    id.includes("drafting_table") ||
    id.includes("kitchen_island") ||
    id.includes("display_pyramid") ||
    id.includes("futon") ||
    id.includes("bed") ||
    id.includes("desk") ||
    id.includes("table") ||
    id.includes("kiosk") ||
    id.includes("couch") ||
    id.includes("sofa") ||
    id.includes("bookshelf") ||
    id.includes("stand") ||
    id.includes("bench") ||
    id.includes("counter") ||
    id.includes("planter") ||
    id.includes("cubicle") ||
    id.includes("copy_machine") ||
    id.includes("vending") ||
    id.includes("sedan") ||
    id.includes("arcade_cabinet") ||
    id.includes("file_cabinet")
  ) {
    return "heavy";
  }

  // Explicit plastic Sprint 5 + classic props (checked before metal so shopping_basket != cart)
  if (
    id.includes("tamagotchi") ||
    id.includes("cassette") ||
    id.includes("game_cartridge") ||
    id.includes("shopping_basket") ||
    id.includes("printer_inkjet") ||
    id.includes("printer") ||
    id.includes("phone") ||
    id.includes("floppy") ||
    id.includes("trial_cd") ||
    id.includes("mouse") ||
    id.includes("vhs") ||
    id.includes("keyboard") ||
    id.includes("console") ||
    id.includes("boombox") ||
    id.includes("chair") ||
    id.includes("cooler") ||
    id.includes("sneaker") ||
    id.includes("trash")
  ) {
    return "plastic";
  }

  // Metallic coins, clips, cans, PC towers, carts, appliances
  if (
    id.includes("paperclip") ||
    id.includes("pc_tower") ||
    id.includes("penny") ||
    id.includes("coin") ||
    id.includes("token") ||
    id.includes("can") ||
    id.includes("battery") ||
    id.includes("stapler") ||
    id.includes("microwave") ||
    id.includes("cart") ||
    id.includes("register") ||
    id.includes("cabinet") ||
    id.includes("fountain")
  ) {
    return tier >= 3 && (id.includes("vending") || id.includes("sedan") || id.includes("cabinet"))
      ? "heavy"
      : "metal";
  }

  // Paper / cardboard / bakery boxes / zines
  if (
    id.includes("donut_box") ||
    id.includes("note") ||
    id.includes("buck") ||
    id.includes("bill") ||
    id.includes("magazine") ||
    id.includes("textbook") ||
    id.includes("book") ||
    id.includes("pizza") ||
    id.includes("cardboard") ||
    id.includes("box") ||
    id.includes("ramen")
  ) {
    return "paper";
  }

  return "plastic";
}

// ---------------------------------------------------------------------------
// 4 Procedural 128-Step Multi-Section Soundtracks (A -> B -> C Chorus -> Hook)
// Each section is 32 steps (2 bars of 16th notes):
//   Section 0 (steps  0.. 31): A — Groove / Verse
//   Section 1 (steps 32.. 63): B — Pre-Chorus Lift
//   Section 2 (steps 64.. 95): C — Joyful Katamari "La-La-La" Vocaloid Chorus!
//   Section 3 (steps 96..127): D — Call-and-Response Hook + Turnaround
// ---------------------------------------------------------------------------

const TRACKS = {
  // 1. Studio Apartment '95 — 112 BPM, F Major Shibuya-kei / bedroom funk + Katamari choir
  studio: {
    id: "studio",
    bpm: 112,
    swing: 0.15,
    scaleRoot: 65, // F4
    chords: [
      // Section A (0..31): Fmaj9 -> Dm9 -> Gm9 -> C13
      {
        0: { notes: [53, 57, 60, 64, 67], dur: 0.44, vel: 0.84 },
        6: { notes: [57, 60, 64, 67], dur: 0.22, vel: 0.56 },
        8: { notes: [50, 53, 57, 60, 64], dur: 0.44, vel: 0.82 },
        14: { notes: [53, 57, 60, 64], dur: 0.22, vel: 0.58 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.44, vel: 0.84 },
        22: { notes: [58, 62, 65, 69], dur: 0.22, vel: 0.58 },
        24: { notes: [48, 52, 55, 58, 62, 69], dur: 0.42, vel: 0.86 },
        30: { notes: [52, 58, 62, 67], dur: 0.24, vel: 0.70 },
      },
      // Section B (32..63): Bbmaj9 -> Am7 -> Gm9 -> C13 lift
      {
        0: { notes: [58, 62, 65, 69, 72], dur: 0.44, vel: 0.86 },
        6: { notes: [62, 65, 69, 72], dur: 0.22, vel: 0.60 },
        8: { notes: [57, 60, 64, 67], dur: 0.42, vel: 0.82 },
        14: { notes: [57, 60, 64, 69], dur: 0.22, vel: 0.60 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.44, vel: 0.86 },
        22: { notes: [58, 62, 65, 69], dur: 0.22, vel: 0.62 },
        24: { notes: [48, 52, 58, 62, 69], dur: 0.40, vel: 0.88 },
        28: { notes: [52, 58, 62, 67], dur: 0.30, vel: 0.78 },
      },
      // Section C (64..95) CHORUS: Fmaj9 -> A7 -> Dm9 -> C7 -> Bbmaj9 -> Am7 -> Gm9 -> C13
      {
        0: { notes: [53, 57, 60, 64, 67], dur: 0.38, vel: 0.90 },
        4: { notes: [57, 61, 64, 67], dur: 0.36, vel: 0.84 },
        8: { notes: [50, 53, 57, 60, 64], dur: 0.38, vel: 0.88 },
        12: { notes: [48, 52, 55, 58, 64], dur: 0.36, vel: 0.82 },
        16: { notes: [58, 62, 65, 69, 72], dur: 0.38, vel: 0.92 },
        20: { notes: [57, 60, 64, 67], dur: 0.36, vel: 0.84 },
        24: { notes: [55, 58, 62, 65, 69], dur: 0.38, vel: 0.88 },
        28: { notes: [48, 52, 58, 62, 69], dur: 0.36, vel: 0.90 },
      },
      // Section D (96..127) HOOK: Bbmaj9 -> C13 -> Am7 -> Dm9 -> Gm9 -> C13 -> Fmaj9 -> C13
      {
        0: { notes: [58, 62, 65, 69, 72], dur: 0.38, vel: 0.90 },
        6: { notes: [52, 58, 62, 69], dur: 0.24, vel: 0.74 },
        8: { notes: [57, 60, 64, 67], dur: 0.36, vel: 0.86 },
        12: { notes: [50, 53, 57, 60, 64], dur: 0.36, vel: 0.84 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.38, vel: 0.88 },
        20: { notes: [48, 52, 58, 62, 69], dur: 0.36, vel: 0.88 },
        24: { notes: [53, 57, 60, 64, 67], dur: 0.34, vel: 0.90 },
        28: { notes: [48, 52, 58, 62, 67], dur: 0.32, vel: 0.84 },
      },
    ],
    bass: [
      // Section A
      {
        0: [41, 0.20, 0.95], 3: [41, 0.12, 0.66], 6: [53, 0.14, 0.82],
        8: [38, 0.20, 0.95], 11: [38, 0.12, 0.66], 14: [50, 0.14, 0.82],
        16: [43, 0.20, 0.95], 19: [43, 0.12, 0.68], 22: [55, 0.14, 0.84],
        24: [36, 0.20, 0.96], 27: [43, 0.12, 0.72], 29: [48, 0.12, 0.84], 30: [45, 0.14, 0.78],
      },
      // Section B
      {
        0: [46, 0.20, 0.95], 3: [46, 0.12, 0.68], 6: [58, 0.14, 0.82],
        8: [45, 0.20, 0.92], 11: [45, 0.12, 0.68], 14: [57, 0.14, 0.80],
        16: [43, 0.20, 0.95], 19: [43, 0.12, 0.70], 22: [55, 0.14, 0.84],
        24: [36, 0.20, 0.96], 26: [48, 0.12, 0.80], 28: [43, 0.14, 0.84], 30: [40, 0.14, 0.80],
      },
      // Section C (Chorus pumping bouncy bass)
      {
        0: [41, 0.16, 0.96], 2: [53, 0.12, 0.82], 4: [45, 0.16, 0.92], 6: [52, 0.12, 0.80],
        8: [38, 0.16, 0.96], 10: [50, 0.12, 0.84], 12: [36, 0.16, 0.92], 14: [48, 0.12, 0.82],
        16: [46, 0.16, 0.96], 18: [58, 0.12, 0.84], 20: [45, 0.16, 0.92], 22: [57, 0.12, 0.82],
        24: [43, 0.16, 0.96], 26: [55, 0.12, 0.84], 28: [36, 0.16, 0.96], 30: [48, 0.14, 0.88],
      },
      // Section D (Hook)
      {
        0: [46, 0.18, 0.96], 3: [46, 0.12, 0.72], 6: [48, 0.14, 0.86],
        8: [45, 0.16, 0.94], 10: [52, 0.12, 0.80], 12: [38, 0.16, 0.94], 14: [50, 0.12, 0.82],
        16: [43, 0.18, 0.96], 18: [50, 0.12, 0.80], 20: [36, 0.18, 0.96], 22: [48, 0.12, 0.84],
        24: [41, 0.18, 0.96], 26: [53, 0.12, 0.82], 28: [36, 0.14, 0.92], 30: [43, 0.14, 0.86],
      },
    ],
    lead: [
      // Section A: Playful whistling bell
      {
        0: [77, 0.16, 0.80], 2: [79, 0.14, 0.74], 4: [81, 0.22, 0.88], 7: [79, 0.14, 0.74],
        10: [77, 0.18, 0.82], 12: [74, 0.22, 0.78],
        16: [79, 0.18, 0.84], 18: [81, 0.14, 0.80], 20: [84, 0.24, 0.92],
        24: [81, 0.16, 0.82], 26: [79, 0.16, 0.78], 28: [76, 0.24, 0.82],
      },
      // Section B: Rising sparkle melody
      {
        0: [86, 0.18, 0.88], 3: [84, 0.14, 0.78], 6: [81, 0.20, 0.84],
        10: [79, 0.16, 0.78], 12: [76, 0.22, 0.80],
        16: [77, 0.16, 0.82], 18: [79, 0.14, 0.80], 20: [81, 0.18, 0.86], 22: [84, 0.20, 0.90],
        26: [86, 0.22, 0.92], 29: [84, 0.18, 0.84],
      },
      // Section C: Delicate bell counter-twinkles behind the vocaloid choir
      {
        6: [89, 0.14, 0.52], 14: [86, 0.14, 0.52], 22: [89, 0.14, 0.54], 30: [91, 0.16, 0.58],
      },
      // Section D: Call-and-response whistle hook (answers choir)
      {
        8: [84, 0.14, 0.86], 10: [86, 0.14, 0.84], 12: [89, 0.22, 0.92], 15: [86, 0.14, 0.80],
        24: [81, 0.14, 0.86], 26: [84, 0.14, 0.88], 28: [86, 0.22, 0.92], 30: [84, 0.18, 0.86],
      },
    ],
    // Katamari-style formant synth-choir "La-La-La!" vocaloid lead
    choir: [
      null,
      null,
      // Section C (CHORUS): Unmistakable joyful Shibuya-kei "La-la-la-la-laa!"
      {
        0: [77, 0.14, 0.88, "la"], 2: [81, 0.14, 0.90, "la"], 4: [84, 0.24, 0.96, "ah"],
        7: [81, 0.14, 0.84, "la"], 8: [86, 0.22, 0.96, "la"], 11: [84, 0.14, 0.86, "la"], 12: [81, 0.24, 0.92, "oh"],
        16: [86, 0.14, 0.92, "la"], 18: [84, 0.14, 0.88, "la"], 20: [81, 0.22, 0.92, "la"],
        22: [79, 0.16, 0.86, "la"], 24: [81, 0.20, 0.94, "la"], 26: [84, 0.18, 0.96, "ee"], 28: [86, 0.28, 0.98, "ah"],
      },
      // Section D (HOOK): Playful "La-la-la!" calls
      {
        0: [86, 0.14, 0.90, "la"], 2: [84, 0.14, 0.86, "la"], 4: [81, 0.22, 0.94, "oh"],
        16: [79, 0.14, 0.88, "la"], 18: [81, 0.14, 0.90, "la"], 20: [84, 0.22, 0.96, "ah"],
      },
    ],
  },

  // 2. Cubicle Farm Hell '97 — 118 BPM, C Major corporate elevator bossa-nova + scat vocaloid
  office: {
    id: "office",
    bpm: 118,
    swing: 0.04,
    scaleRoot: 60, // C4
    chords: [
      // Section A: Cmaj7 -> Am9 -> Dm9 -> G13
      {
        0: { notes: [48, 52, 55, 59], dur: 0.36, vel: 0.80 },
        3: { notes: [52, 55, 59, 62], dur: 0.20, vel: 0.58 },
        6: { notes: [48, 52, 55, 59], dur: 0.26, vel: 0.68 },
        8: { notes: [45, 52, 55, 59, 60], dur: 0.36, vel: 0.80 },
        11: { notes: [52, 55, 59, 60], dur: 0.20, vel: 0.58 },
        14: { notes: [45, 52, 55, 59], dur: 0.26, vel: 0.66 },
        16: { notes: [50, 53, 57, 60, 64], dur: 0.36, vel: 0.82 },
        19: { notes: [53, 57, 60, 64], dur: 0.20, vel: 0.60 },
        22: { notes: [50, 53, 57, 60], dur: 0.26, vel: 0.68 },
        24: { notes: [43, 50, 53, 57, 59, 64], dur: 0.36, vel: 0.84 },
        27: { notes: [50, 53, 59, 64], dur: 0.20, vel: 0.62 },
        30: { notes: [53, 57, 59, 64], dur: 0.24, vel: 0.68 },
      },
      // Section B: Em7 -> A7 -> Dm9 -> G13
      {
        0: { notes: [52, 55, 59, 62], dur: 0.36, vel: 0.82 },
        3: { notes: [55, 59, 62, 64], dur: 0.20, vel: 0.60 },
        6: { notes: [52, 55, 59, 62], dur: 0.26, vel: 0.68 },
        8: { notes: [45, 49, 52, 55, 61], dur: 0.36, vel: 0.82 },
        11: { notes: [49, 52, 55, 61], dur: 0.20, vel: 0.60 },
        14: { notes: [49, 55, 61, 64], dur: 0.26, vel: 0.66 },
        16: { notes: [50, 53, 57, 60, 64], dur: 0.36, vel: 0.84 },
        19: { notes: [53, 57, 60, 64], dur: 0.20, vel: 0.62 },
        22: { notes: [50, 53, 57, 64], dur: 0.26, vel: 0.70 },
        24: { notes: [43, 50, 53, 59, 64], dur: 0.36, vel: 0.86 },
        27: { notes: [50, 53, 59, 62], dur: 0.20, vel: 0.64 },
        30: { notes: [50, 53, 59, 64], dur: 0.24, vel: 0.72 },
      },
      // Section C (CHORUS): Fmaj7 -> Fm6 -> Em7 -> A7 -> Dm9 -> G13 -> Cmaj7 -> G13
      {
        0: { notes: [53, 57, 60, 64], dur: 0.34, vel: 0.86 },
        4: { notes: [53, 56, 60, 62], dur: 0.34, vel: 0.84 },
        8: { notes: [52, 55, 59, 62], dur: 0.34, vel: 0.86 },
        12: { notes: [45, 49, 55, 61], dur: 0.34, vel: 0.84 },
        16: { notes: [50, 53, 57, 60, 64], dur: 0.34, vel: 0.88 },
        20: { notes: [43, 50, 53, 59, 64], dur: 0.34, vel: 0.88 },
        24: { notes: [48, 52, 55, 59, 62], dur: 0.34, vel: 0.90 },
        28: { notes: [43, 50, 53, 59, 64], dur: 0.32, vel: 0.86 },
      },
      // Section D (HOOK): Cmaj7 -> E7 -> Am9 -> D9 -> Dm9 -> G13 -> Cmaj7 -> G13
      {
        0: { notes: [48, 52, 55, 59], dur: 0.34, vel: 0.86 },
        4: { notes: [52, 56, 59, 62], dur: 0.34, vel: 0.84 },
        8: { notes: [45, 52, 55, 59, 60], dur: 0.34, vel: 0.86 },
        12: { notes: [50, 54, 57, 60, 64], dur: 0.34, vel: 0.84 },
        16: { notes: [50, 53, 57, 60, 64], dur: 0.34, vel: 0.88 },
        20: { notes: [43, 50, 53, 59, 64], dur: 0.34, vel: 0.88 },
        24: { notes: [48, 52, 55, 59, 64], dur: 0.34, vel: 0.90 },
        28: { notes: [43, 50, 53, 57, 62], dur: 0.30, vel: 0.84 },
      },
    ],
    bass: [
      // Section A
      {
        0: [48, 0.30, 0.90], 6: [48, 0.14, 0.64],
        8: [45, 0.30, 0.90], 14: [45, 0.14, 0.64],
        16: [50, 0.30, 0.90], 22: [50, 0.14, 0.64],
        24: [43, 0.30, 0.92], 30: [47, 0.14, 0.72],
      },
      // Section B
      {
        0: [40, 0.30, 0.90], 6: [47, 0.14, 0.66],
        8: [45, 0.30, 0.90], 14: [52, 0.14, 0.68],
        16: [50, 0.30, 0.90], 22: [45, 0.14, 0.68],
        24: [43, 0.30, 0.92], 28: [50, 0.16, 0.78], 30: [47, 0.14, 0.74],
      },
      // Section C (Chorus smooth walking bossa bass)
      {
        0: [41, 0.24, 0.92], 4: [41, 0.24, 0.88], 6: [44, 0.12, 0.68],
        8: [40, 0.24, 0.92], 12: [45, 0.24, 0.90], 14: [49, 0.12, 0.70],
        16: [50, 0.24, 0.92], 20: [43, 0.24, 0.92], 22: [47, 0.12, 0.72],
        24: [48, 0.24, 0.94], 28: [43, 0.22, 0.90], 30: [47, 0.14, 0.76],
      },
      // Section D (Hook)
      {
        0: [48, 0.24, 0.92], 4: [40, 0.24, 0.88], 6: [44, 0.12, 0.70],
        8: [45, 0.24, 0.92], 12: [50, 0.24, 0.90], 14: [54, 0.12, 0.72],
        16: [50, 0.24, 0.92], 20: [43, 0.24, 0.92], 22: [47, 0.12, 0.72],
        24: [48, 0.24, 0.94], 28: [43, 0.20, 0.90], 30: [47, 0.14, 0.78],
      },
    ],
    lead: [
      // Section A: Quirky corporate xylophone
      {
        0: [76, 0.14, 0.84], 2: [79, 0.14, 0.80], 4: [83, 0.18, 0.90], 7: [79, 0.14, 0.76],
        10: [76, 0.16, 0.82], 12: [72, 0.18, 0.80],
        16: [74, 0.14, 0.84], 18: [77, 0.14, 0.82], 20: [81, 0.20, 0.92],
        24: [79, 0.16, 0.86], 26: [77, 0.14, 0.80], 28: [74, 0.18, 0.82], 30: [71, 0.16, 0.80],
      },
      // Section B: Breezy elevator lounge flute
      {
        0: [83, 0.24, 0.84], 4: [79, 0.18, 0.78], 6: [83, 0.20, 0.84],
        8: [85, 0.24, 0.86], 12: [81, 0.20, 0.80], 14: [79, 0.18, 0.80],
        16: [81, 0.22, 0.88], 20: [77, 0.18, 0.82], 22: [81, 0.20, 0.86],
        24: [83, 0.22, 0.90], 28: [79, 0.22, 0.86],
      },
      // Section C: Delicate xylophone accent pings behind vocaloid chorus
      {
        6: [88, 0.12, 0.48], 14: [85, 0.12, 0.48], 22: [86, 0.12, 0.50], 30: [91, 0.14, 0.54],
      },
      // Section D: Playful xylophone call-and-response hook
      {
        8: [81, 0.14, 0.86], 10: [84, 0.14, 0.86], 12: [86, 0.18, 0.92], 14: [84, 0.14, 0.82],
        24: [79, 0.14, 0.86], 26: [83, 0.14, 0.88], 28: [84, 0.20, 0.94], 30: [83, 0.16, 0.86],
      },
    ],
    choir: [
      null,
      null,
      // Section C (CHORUS): Breezy Shibuya-kei bossa "La-la-la-la-oh!"
      {
        0: [77, 0.14, 0.86, "la"], 2: [81, 0.14, 0.88, "la"], 4: [80, 0.24, 0.92, "oh"],
        7: [79, 0.14, 0.84, "la"], 8: [83, 0.20, 0.94, "la"], 11: [81, 0.14, 0.86, "la"], 12: [79, 0.24, 0.90, "ah"],
        16: [77, 0.14, 0.88, "la"], 18: [81, 0.14, 0.90, "la"], 20: [83, 0.22, 0.94, "ee"],
        22: [81, 0.14, 0.86, "la"], 24: [84, 0.24, 0.96, "ah"], 28: [83, 0.24, 0.92, "oo"],
      },
      // Section D (HOOK): Cheeky elevator choir call-and-response
      {
        0: [79, 0.14, 0.88, "la"], 2: [83, 0.14, 0.90, "la"], 4: [86, 0.22, 0.94, "ah"],
        16: [81, 0.14, 0.88, "la"], 18: [83, 0.14, 0.90, "la"], 20: [86, 0.22, 0.96, "oh"],
      },
    ],
  },

  // 3. Dead Strip Mall '99 — 126 BPM, G Major Shibuya mall-pop / vapor-funk + anthemic vocaloid
  mall: {
    id: "mall",
    bpm: 126,
    swing: 0.05,
    scaleRoot: 67, // G4
    chords: [
      // Section A: Cmaj7 -> D9 -> Bm7/Em7 -> Am7/D13
      {
        0: { notes: [60, 64, 67, 71], dur: 0.22, vel: 0.88 },
        3: { notes: [60, 64, 67, 71], dur: 0.16, vel: 0.72 },
        6: { notes: [60, 64, 67, 71], dur: 0.22, vel: 0.82 },
        8: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.88 },
        11: { notes: [62, 66, 69, 72], dur: 0.16, vel: 0.72 },
        14: { notes: [62, 66, 69, 76], dur: 0.22, vel: 0.84 },
        16: { notes: [59, 62, 66, 69], dur: 0.22, vel: 0.88 },
        20: { notes: [64, 67, 71, 74], dur: 0.24, vel: 0.90 },
        24: { notes: [57, 60, 64, 67], dur: 0.22, vel: 0.88 },
        28: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.92 },
        30: { notes: [62, 66, 69, 76], dur: 0.18, vel: 0.84 },
      },
      // Section B: Gmaj7 -> Em9 -> Cmaj7 -> D13
      {
        0: { notes: [55, 59, 62, 66, 69], dur: 0.24, vel: 0.92 },
        3: { notes: [59, 62, 66, 69], dur: 0.16, vel: 0.76 },
        6: { notes: [55, 59, 62, 66], dur: 0.22, vel: 0.86 },
        8: { notes: [64, 67, 71, 74, 78], dur: 0.24, vel: 0.92 },
        11: { notes: [64, 67, 71, 74], dur: 0.16, vel: 0.76 },
        14: { notes: [64, 67, 71, 78], dur: 0.22, vel: 0.86 },
        16: { notes: [60, 64, 67, 71, 74], dur: 0.24, vel: 0.92 },
        19: { notes: [60, 64, 67, 71], dur: 0.16, vel: 0.78 },
        22: { notes: [60, 64, 67, 74], dur: 0.22, vel: 0.88 },
        24: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.94 },
        28: { notes: [62, 66, 69, 74], dur: 0.18, vel: 0.88 },
        30: { notes: [62, 66, 69, 78], dur: 0.18, vel: 0.92 },
      },
      // Section C (CHORUS): Gmaj7 -> B7 -> Em9 -> G7 -> Cmaj7 -> D9 -> Bm7 -> D13
      {
        0: { notes: [55, 59, 62, 66, 69], dur: 0.24, vel: 0.94 },
        4: { notes: [59, 63, 66, 69], dur: 0.24, vel: 0.90 },
        8: { notes: [64, 67, 71, 74, 78], dur: 0.24, vel: 0.94 },
        12: { notes: [55, 59, 62, 65, 69], dur: 0.24, vel: 0.90 },
        16: { notes: [60, 64, 67, 71, 74], dur: 0.24, vel: 0.96 },
        20: { notes: [62, 66, 69, 72, 76], dur: 0.24, vel: 0.94 },
        24: { notes: [59, 62, 66, 69], dur: 0.24, vel: 0.92 },
        28: { notes: [62, 66, 69, 72, 76], dur: 0.24, vel: 0.96 },
      },
      // Section D (HOOK): Cmaj7 -> D9 -> Gmaj7 -> Em9 -> Am7 -> D13 -> Gmaj7 -> D13
      {
        0: { notes: [60, 64, 67, 71], dur: 0.22, vel: 0.94 },
        4: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.92 },
        8: { notes: [55, 59, 62, 66, 69], dur: 0.22, vel: 0.94 },
        12: { notes: [64, 67, 71, 74], dur: 0.22, vel: 0.92 },
        16: { notes: [57, 60, 64, 67], dur: 0.22, vel: 0.94 },
        20: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.94 },
        24: { notes: [55, 59, 62, 66, 71], dur: 0.22, vel: 0.96 },
        28: { notes: [62, 66, 69, 76], dur: 0.22, vel: 0.94 },
      },
    ],
    bass: [
      // Section A
      {
        0: [36, 0.14, 0.95], 2: [48, 0.12, 0.82], 4: [36, 0.14, 0.90], 6: [48, 0.12, 0.84],
        8: [38, 0.14, 0.95], 10: [50, 0.12, 0.82], 12: [38, 0.14, 0.90], 14: [50, 0.12, 0.84],
        16: [47, 0.14, 0.92], 18: [59, 0.12, 0.80], 20: [40, 0.14, 0.95], 22: [52, 0.12, 0.84],
        24: [45, 0.14, 0.92], 26: [57, 0.12, 0.82], 28: [38, 0.14, 0.96], 30: [50, 0.12, 0.88],
      },
      // Section B
      {
        0: [43, 0.14, 0.96], 2: [55, 0.12, 0.84], 4: [43, 0.14, 0.92], 6: [55, 0.12, 0.84],
        8: [40, 0.14, 0.96], 10: [52, 0.12, 0.84], 12: [40, 0.14, 0.92], 14: [52, 0.12, 0.84],
        16: [36, 0.14, 0.96], 18: [48, 0.12, 0.84], 20: [36, 0.14, 0.92], 22: [48, 0.12, 0.86],
        24: [38, 0.14, 0.96], 26: [50, 0.12, 0.86], 28: [45, 0.14, 0.90], 30: [50, 0.12, 0.90],
      },
      // Section C (Chorus pumping disco octaves)
      {
        0: [43, 0.14, 0.98], 2: [55, 0.12, 0.86], 4: [47, 0.14, 0.94], 6: [59, 0.12, 0.84],
        8: [40, 0.14, 0.98], 10: [52, 0.12, 0.86], 12: [43, 0.14, 0.94], 14: [55, 0.12, 0.84],
        16: [36, 0.14, 0.98], 18: [48, 0.12, 0.86], 20: [38, 0.14, 0.96], 22: [50, 0.12, 0.86],
        24: [47, 0.14, 0.94], 26: [59, 0.12, 0.84], 28: [38, 0.14, 0.98], 30: [50, 0.12, 0.90],
      },
      // Section D (Hook)
      {
        0: [36, 0.14, 0.98], 2: [48, 0.12, 0.86], 4: [38, 0.14, 0.96], 6: [50, 0.12, 0.86],
        8: [43, 0.14, 0.98], 10: [55, 0.12, 0.86], 12: [40, 0.14, 0.96], 14: [52, 0.12, 0.86],
        16: [45, 0.14, 0.96], 18: [57, 0.12, 0.84], 20: [38, 0.14, 0.98], 22: [50, 0.12, 0.88],
        24: [43, 0.14, 0.98], 26: [55, 0.12, 0.86], 28: [38, 0.14, 0.96], 30: [50, 0.12, 0.90],
      },
    ],
    lead: [
      // Section A: Bright 90s arcade-synth lead
      {
        0: [79, 0.14, 0.86], 2: [83, 0.14, 0.84], 4: [86, 0.20, 0.92], 7: [83, 0.14, 0.80],
        8: [78, 0.14, 0.86], 10: [81, 0.14, 0.84], 12: [86, 0.20, 0.92], 14: [83, 0.14, 0.84],
        16: [83, 0.16, 0.88], 18: [86, 0.14, 0.86], 20: [88, 0.18, 0.94], 22: [86, 0.14, 0.86],
        24: [81, 0.14, 0.86], 26: [83, 0.14, 0.86], 28: [86, 0.18, 0.92], 30: [83, 0.16, 0.86],
      },
      // Section B: High energy lift
      {
        0: [91, 0.16, 0.92], 3: [88, 0.14, 0.84], 6: [86, 0.16, 0.88],
        8: [88, 0.16, 0.92], 11: [86, 0.14, 0.84], 14: [83, 0.16, 0.88],
        16: [83, 0.14, 0.88], 18: [86, 0.14, 0.88], 20: [88, 0.16, 0.92], 22: [91, 0.18, 0.95],
        24: [88, 0.16, 0.92], 26: [86, 0.14, 0.88], 28: [83, 0.16, 0.88], 30: [86, 0.18, 0.92],
      },
      // Section C: Sparkling arcade counter-fills
      {
        6: [91, 0.12, 0.56], 14: [93, 0.12, 0.58], 22: [95, 0.12, 0.60], 30: [93, 0.14, 0.62],
      },
      // Section D: Arcade-synth hook answers
      {
        8: [86, 0.14, 0.90], 10: [88, 0.14, 0.90], 12: [91, 0.18, 0.96], 14: [88, 0.14, 0.88],
        24: [83, 0.14, 0.90], 26: [86, 0.14, 0.92], 28: [91, 0.18, 0.96], 30: [88, 0.16, 0.90],
      },
    ],
    choir: [
      null,
      null,
      // Section C (CHORUS): Joyful Shibuya mall-pop "LA-LA-LA-LA-LA!"
      {
        0: [79, 0.13, 0.92, "la"], 2: [83, 0.13, 0.94, "la"], 4: [86, 0.22, 0.98, "ah"],
        7: [83, 0.13, 0.88, "la"], 8: [88, 0.20, 0.98, "la"], 10: [86, 0.13, 0.90, "la"], 12: [83, 0.22, 0.94, "oh"],
        16: [88, 0.13, 0.94, "la"], 18: [86, 0.13, 0.90, "la"], 20: [83, 0.18, 0.94, "la"],
        22: [86, 0.14, 0.92, "la"], 24: [88, 0.18, 0.96, "ee"], 26: [91, 0.16, 0.98, "la"], 28: [86, 0.26, 0.98, "ah"],
      },
      // Section D (HOOK): Anthemic mall-pop choir call
      {
        0: [88, 0.14, 0.94, "la"], 2: [86, 0.14, 0.90, "la"], 4: [83, 0.20, 0.96, "oh"],
        16: [81, 0.14, 0.92, "la"], 18: [83, 0.14, 0.94, "la"], 20: [86, 0.22, 0.98, "ah"],
      },
    ],
  },

  // 4. Round-End Review Epilogue — 96 BPM, F Major chill lounge-jazz chords
  review: {
    id: "review",
    bpm: 96,
    swing: 0.14,
    scaleRoot: 65, // F4
    chords: [
      // Section A: Fmaj9 -> Em7b5/A7 -> Dm9 -> G13
      {
        0: { notes: [53, 57, 60, 64, 67], dur: 0.95, vel: 0.72 },
        8: { notes: [52, 55, 58, 64], dur: 0.55, vel: 0.64 },
        12: { notes: [45, 52, 55, 61], dur: 0.50, vel: 0.66 },
        16: { notes: [50, 53, 57, 60, 64], dur: 0.95, vel: 0.72 },
        24: { notes: [43, 50, 53, 59, 64], dur: 0.90, vel: 0.70 },
      },
      // Section B: Bbmaj9 -> Am7 -> Gm9 -> C13
      {
        0: { notes: [58, 62, 65, 69, 72], dur: 0.95, vel: 0.74 },
        8: { notes: [57, 60, 64, 67], dur: 0.90, vel: 0.70 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.95, vel: 0.74 },
        24: { notes: [48, 52, 58, 62, 69], dur: 0.90, vel: 0.72 },
      },
      // Section C: Fmaj9 -> D7#9 -> Gm9 -> C13 (dreamy velvet choir pad)
      {
        0: { notes: [53, 57, 60, 64, 67], dur: 0.95, vel: 0.74 },
        8: { notes: [50, 54, 60, 65], dur: 0.90, vel: 0.70 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.95, vel: 0.74 },
        24: { notes: [48, 52, 58, 62, 69], dur: 0.90, vel: 0.72 },
      },
      // Section D: Bbmaj9 -> Am7/Dm9 -> Gm9 -> C13 turnaround
      {
        0: { notes: [58, 62, 65, 69, 72], dur: 0.90, vel: 0.74 },
        8: { notes: [57, 60, 64, 67], dur: 0.55, vel: 0.68 },
        12: { notes: [50, 53, 57, 60, 64], dur: 0.55, vel: 0.68 },
        16: { notes: [55, 58, 62, 65, 69], dur: 0.90, vel: 0.74 },
        24: { notes: [48, 52, 58, 62, 67], dur: 0.85, vel: 0.72 },
      },
    ],
    bass: [
      { 0: [41, 0.60, 0.74], 8: [40, 0.36, 0.68], 12: [45, 0.36, 0.70], 16: [38, 0.60, 0.74], 24: [43, 0.55, 0.72], 30: [45, 0.20, 0.64] },
      { 0: [46, 0.60, 0.74], 8: [45, 0.60, 0.72], 16: [43, 0.60, 0.74], 24: [36, 0.55, 0.74], 30: [40, 0.20, 0.66] },
      { 0: [41, 0.60, 0.74], 8: [38, 0.60, 0.72], 16: [43, 0.60, 0.74], 24: [36, 0.55, 0.74], 30: [43, 0.20, 0.66] },
      { 0: [46, 0.60, 0.74], 8: [45, 0.38, 0.70], 12: [38, 0.38, 0.70], 16: [43, 0.60, 0.74], 24: [36, 0.55, 0.74], 30: [40, 0.22, 0.68] },
    ],
    lead: [
      // Gentle lounge vibraphone/celesta notes
      { 0: [77, 0.42, 0.58], 6: [81, 0.34, 0.54], 12: [79, 0.38, 0.52], 16: [76, 0.44, 0.58], 22: [77, 0.36, 0.54], 26: [79, 0.42, 0.56] },
      // Mellow lounge flute sighs
      { 0: [81, 0.48, 0.56], 6: [79, 0.36, 0.50], 10: [76, 0.44, 0.54], 16: [77, 0.44, 0.56], 24: [79, 0.52, 0.56] },
      // Gentle vibra sparkles over choir
      { 4: [84, 0.38, 0.46], 20: [86, 0.40, 0.46] },
      // Nostalgic resolving epilogue melody
      { 0: [86, 0.42, 0.58], 6: [84, 0.36, 0.54], 10: [81, 0.40, 0.56], 16: [79, 0.44, 0.56], 24: [77, 0.54, 0.60] },
    ],
    choir: [
      null,
      null,
      // Cozy velvet "oo-ah" lounge choir hum
      { 0: [77, 0.62, 0.54, "oo"], 8: [75, 0.58, 0.50, "ah"], 16: [77, 0.62, 0.54, "oo"], 24: [79, 0.62, 0.52, "oh"] },
      null,
    ],
  },
};

export class StudioAudio {
  constructor() {
    this.ctx = null;
    this.masterCompressor = null;
    this.masterGain = null;
    this.musicBus = null;
    this.musicFilter = null;
    this.musicGain = null;
    this.musicDuckGain = null;
    this.sfxBus = null;
    this.sfxGain = null;

    // Reusable pre-baked noise buffers
    this.whiteNoiseBuffer = null;
    this.pinkNoiseBuffer = null;

    // Persistent rolling hum nodes (zero per-frame allocations)
    this.rollNoiseSrc = null;
    this.rollSubOsc = null;
    this.rollFilter = null;
    this.rollGain = null;
    this.rollSubGain = null;

    // State
    this._musicMuted = false;
    this._sfxMuted = false;
    this._activeTrackId = null;
    this._desiredTrackId = null;
    this._schedulerTimer = null;
    this._nextNoteTime = 0;
    this._currentStep = 0; // 0..127 (128-step A -> B -> C Chorus -> Hook loop)
    this._phraseToggle = 0; // Kept for backward inspection (0..3 section index)
    this._unlocked = false;

    // Adaptive Music Environment State
    this._envState = {
      elevated: false,
      underFurniture: false,
      progress: 0,
    };
    this._lastFilterUnder = null;
    this._lastChordNotes = [60, 64, 67, 71];

    // Bound listener for tab hide/resume so mobile Safari never stalls or bursts
    this._onVisibilityChange = () => {
      if (!this.ctx) return;
      if (document.hidden) {
        if (this._schedulerTimer) {
          clearInterval(this._schedulerTimer);
          this._schedulerTimer = null;
        }
      } else {
        if (this.ctx.state === "suspended" || this.ctx.state === "interrupted") {
          this.ctx.resume().catch(() => {});
        }
        if (this._activeTrackId && !this._musicMuted && !this._schedulerTimer) {
          this._nextNoteTime = this.ctx.currentTime + 0.06;
          this._startSchedulerLoop();
        }
      }
    };
    if (typeof document !== "undefined" && document.addEventListener) {
      document.addEventListener("visibilitychange", this._onVisibilityChange);
    }
  }

  // -------------------------------------------------------------------------
  // Lifecycle & Mobile Unlock (iOS Safari + Android Chrome)
  // -------------------------------------------------------------------------

  unlock() {
    if (typeof window === "undefined") return;
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      this.ctx = new AC();
      this._initAudioGraph();
    }

    if (this.ctx.state === "suspended" || this.ctx.state === "interrupted") {
      this.ctx.resume().catch(() => {});
    }

    // Play a 1-sample silent buffer once to guarantee iOS Safari hardware unlock
    if (!this._unlocked && this.ctx) {
      try {
        const silent = this.ctx.createBuffer(1, 1, 22050);
        const src = this.ctx.createBufferSource();
        src.buffer = silent;
        src.connect(this.ctx.destination);
        src.start(0);
        this._unlocked = true;
      } catch (_) {
        // Ignore if context is not yet ready
      }
    }

    // If startMusic() was called before the first user gesture, launch it now
    if (this._desiredTrackId && !this._musicMuted && !this._schedulerTimer) {
      this.startMusic(this._desiredTrackId);
    }
  }

  _initAudioGraph() {
    const ctx = this.ctx;

    // Master dynamics compressor so layered music + rapid combos stay clean & punchy
    this.masterCompressor = ctx.createDynamicsCompressor();
    this.masterCompressor.threshold.value = -14;
    this.masterCompressor.knee.value = 18;
    this.masterCompressor.ratio.value = 3.5;
    this.masterCompressor.attack.value = 0.006;
    this.masterCompressor.release.value = 0.16;

    this.masterGain = ctx.createGain();
    this.masterGain.gain.value = 0.95;

    this.masterCompressor.connect(this.masterGain);
    this.masterGain.connect(ctx.destination);

    // Music bus: adaptive low-pass filter (9500 Hz open <-> 780 Hz under furniture)
    this.musicBus = ctx.createGain();
    this.musicBus.gain.value = 1.0;

    const initialUnder = this._envState.underFurniture && this._activeTrackId !== "review";
    this.musicFilter = ctx.createBiquadFilter();
    this.musicFilter.type = "lowpass";
    this.musicFilter.frequency.value = initialUnder ? UNDER_MUSIC_CUTOFF : OPEN_MUSIC_CUTOFF;
    this.musicFilter.Q.value = initialUnder ? 0.95 : 0.65;
    this._lastFilterUnder = initialUnder;

    this.musicDuckGain = ctx.createGain();
    this.musicDuckGain.gain.value = 1.0;

    this.musicGain = ctx.createGain();
    this.musicGain.gain.value = this._musicMuted ? 0.0 : DEFAULT_MUSIC_GAIN;

    this.musicBus.connect(this.musicFilter);
    this.musicFilter.connect(this.musicDuckGain);
    this.musicDuckGain.connect(this.musicGain);
    this.musicGain.connect(this.masterCompressor);

    // SFX bus
    this.sfxBus = ctx.createGain();
    this.sfxBus.gain.value = 1.0;

    this.sfxGain = ctx.createGain();
    this.sfxGain.gain.value = this._sfxMuted ? 0.0 : DEFAULT_SFX_GAIN;

    this.sfxBus.connect(this.sfxGain);
    this.sfxGain.connect(this.masterCompressor);

    // Pre-bake reusable white & pink noise buffers
    this._initNoiseBuffers();

    // Persistent rolling hum texture
    this._initRollHum();
  }

  _initNoiseBuffers() {
    const ctx = this.ctx;
    const sr = ctx.sampleRate;

    // 1.5s white noise buffer
    const whiteLen = Math.floor(sr * 1.5);
    const whiteBuf = ctx.createBuffer(1, whiteLen, sr);
    const whiteData = whiteBuf.getChannelData(0);
    for (let i = 0; i < whiteLen; i++) {
      whiteData[i] = Math.random() * 2 - 1;
    }
    this.whiteNoiseBuffer = whiteBuf;

    // 2.0s Paul Kellet pink noise buffer (warm, silky, zero harsh fizz)
    const pinkLen = Math.floor(sr * 2.0);
    const pinkBuf = ctx.createBuffer(1, pinkLen, sr);
    const pinkData = pinkBuf.getChannelData(0);
    let b0 = 0, b1 = 0, b2 = 0, b3 = 0, b4 = 0, b5 = 0, b6 = 0;
    for (let i = 0; i < pinkLen; i++) {
      const w = Math.random() * 2 - 1;
      b0 = 0.99886 * b0 + w * 0.0555179;
      b1 = 0.99332 * b1 + w * 0.0750759;
      b2 = 0.96900 * b2 + w * 0.1538520;
      b3 = 0.86650 * b3 + w * 0.3104856;
      b4 = 0.55000 * b4 + w * 0.5329522;
      b5 = -0.7616 * b5 - w * 0.0168980;
      pinkData[i] = (b0 + b1 + b2 + b3 + b4 + b5 + b6 + w * 0.5362) * 0.11;
      b6 = w * 0.115926;
    }
    this.pinkNoiseBuffer = pinkBuf;
  }

  _initRollHum() {
    const ctx = this.ctx;
    const src = ctx.createBufferSource();
    src.buffer = this.pinkNoiseBuffer;
    src.loop = true;

    const sub = ctx.createOscillator();
    sub.type = "triangle";
    sub.frequency.value = 50;

    const subGain = ctx.createGain();
    subGain.gain.value = 0.16;

    const filter = ctx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.value = 120;
    filter.Q.value = 1.1;

    const gain = ctx.createGain();
    gain.gain.value = 0.0;

    src.connect(filter);
    sub.connect(subGain);
    subGain.connect(filter);
    filter.connect(gain);
    gain.connect(this.sfxBus);

    src.start();
    sub.start();

    this.rollNoiseSrc = src;
    this.rollSubOsc = sub;
    this.rollSubGain = subGain;
    this.rollFilter = filter;
    this.rollGain = gain;
  }

  _duckMusic(dipLevel = 0.52, holdSec = 0.45, releaseSec = 0.35) {
    if (!this.ctx || !this.musicDuckGain) return;
    const now = this.ctx.currentTime;
    const g = this.musicDuckGain.gain;
    g.cancelScheduledValues(now);
    g.setTargetAtTime(dipLevel, now, 0.025);
    g.setTargetAtTime(1.0, now + holdSec, releaseSec * 0.35);
  }

  _applyMusicFilterTarget(force = false) {
    if (!this.ctx || !this.musicFilter) return;
    const shouldMuffle = Boolean(this._envState.underFurniture) && this._activeTrackId !== "review";
    if (!force && shouldMuffle === this._lastFilterUnder) return;
    this._lastFilterUnder = shouldMuffle;
    const now = this.ctx.currentTime;
    const targetHz = shouldMuffle ? UNDER_MUSIC_CUTOFF : OPEN_MUSIC_CUTOFF;
    const targetQ = shouldMuffle ? 0.95 : 0.65;
    this.musicFilter.frequency.setTargetAtTime(targetHz, now, 0.075);
    this.musicFilter.Q.setTargetAtTime(targetQ, now, 0.075);
  }

  // -------------------------------------------------------------------------
  // Adaptive Music Environment State
  // -------------------------------------------------------------------------

  /**
   * Update dynamic adaptive music layers in real time (safe to call every frame or throttled).
   * @param {Object} state
   * @param {boolean} [state.elevated]       - High up on desks/loft beds/pyramids/kiosks -> celesta off-beat sparkle
   * @param {boolean} [state.underFurniture] - Rolling underneath furniture -> cozy 780 Hz low-pass muffle
   * @param {number}  [state.progress]       - Quota progress (0.0..1.0+): >0.55 adds percussion/bass energy, >=1.0 unlocks brass/choir harmonies!
   */
  setEnvironmentState(state = {}) {
    if (!state || typeof state !== "object") return;
    if (state.elevated !== undefined) {
      this._envState.elevated = Boolean(state.elevated);
    }
    if (state.underFurniture !== undefined) {
      this._envState.underFurniture = Boolean(state.underFurniture);
    }
    if (state.progress !== undefined && Number.isFinite(Number(state.progress))) {
      this._envState.progress = Math.max(0, Number(state.progress));
    }
    this._applyMusicFilterTarget(false);
  }

  // -------------------------------------------------------------------------
  // Music Controls & Lookahead Scheduler
  // -------------------------------------------------------------------------

  startMusic(mapId = "studio") {
    const resolvedId = TRACKS[mapId] ? mapId : "studio";
    this._desiredTrackId = resolvedId;

    if (!this.ctx) {
      // Context will launch on first user gesture via unlock()
      return;
    }
    if (this.ctx.state === "suspended" || this.ctx.state === "interrupted") {
      this.ctx.resume().catch(() => {});
    }

    // Already playing this exact track? Keep seamless groove without restarting!
    if (this._activeTrackId === resolvedId && this._schedulerTimer) {
      this._applyMusicFilterTarget(false);
      return;
    }

    this._activeTrackId = resolvedId;
    this._currentStep = 0;
    this._phraseToggle = 0;
    this._nextNoteTime = this.ctx.currentTime + 0.05;

    const track = TRACKS[resolvedId];
    if (track && track.chords && track.chords[0] && track.chords[0][0]) {
      this._lastChordNotes = track.chords[0][0].notes;
    }

    this._applyMusicFilterTarget(true);

    if (this._schedulerTimer) {
      clearInterval(this._schedulerTimer);
      this._schedulerTimer = null;
    }

    if (!this._musicMuted) {
      const now = this.ctx.currentTime;
      this.musicGain.gain.cancelScheduledValues(now);
      const targetGain = resolvedId === "review" ? DEFAULT_MUSIC_GAIN * 0.88 : DEFAULT_MUSIC_GAIN;
      this.musicGain.gain.setTargetAtTime(targetGain, now, 0.08);
      this._startSchedulerLoop();
    }
  }

  stopMusic() {
    this._desiredTrackId = null;
    this._activeTrackId = null;
    if (this._schedulerTimer) {
      clearInterval(this._schedulerTimer);
      this._schedulerTimer = null;
    }
    if (this.ctx && this.musicGain) {
      const now = this.ctx.currentTime;
      this.musicGain.gain.cancelScheduledValues(now);
      this.musicGain.gain.setTargetAtTime(0.0, now, 0.06);
    }
  }

  setMusicMuted(muted) {
    const flag = Boolean(muted);
    this._musicMuted = flag;

    if (this.ctx && this.musicGain) {
      const now = this.ctx.currentTime;
      const targetGain = this._activeTrackId === "review" ? DEFAULT_MUSIC_GAIN * 0.88 : DEFAULT_MUSIC_GAIN;
      this.musicGain.gain.cancelScheduledValues(now);
      this.musicGain.gain.setTargetAtTime(flag ? 0.0 : targetGain, now, 0.05);
    }

    if (flag) {
      if (this._schedulerTimer) {
        clearInterval(this._schedulerTimer);
        this._schedulerTimer = null;
      }
    } else if (this.ctx && (this._activeTrackId || this._desiredTrackId)) {
      if (!this._activeTrackId) this._activeTrackId = this._desiredTrackId;
      if (this.ctx.state === "suspended" || this.ctx.state === "interrupted") {
        this.ctx.resume().catch(() => {});
      }
      if (!this._schedulerTimer) {
        this._nextNoteTime = this.ctx.currentTime + 0.05;
        this._startSchedulerLoop();
      }
    }
  }

  toggleMusicMuted() {
    this.setMusicMuted(!this._musicMuted);
    return this._musicMuted;
  }

  isMusicMuted() {
    return this._musicMuted;
  }

  setSfxMuted(muted) {
    this._sfxMuted = Boolean(muted);
    if (this.ctx && this.sfxGain) {
      const now = this.ctx.currentTime;
      this.sfxGain.gain.cancelScheduledValues(now);
      this.sfxGain.gain.setTargetAtTime(this._sfxMuted ? 0.0 : DEFAULT_SFX_GAIN, now, 0.03);
    }
    if (this._sfxMuted && this.ctx && this.rollGain) {
      this.rollGain.gain.setTargetAtTime(0.0, this.ctx.currentTime, 0.03);
    }
  }

  toggleSfxMuted() {
    this.setSfxMuted(!this._sfxMuted);
    return this._sfxMuted;
  }

  isSfxMuted() {
    return this._sfxMuted;
  }

  _startSchedulerLoop() {
    if (this._schedulerTimer) clearInterval(this._schedulerTimer);
    this._schedulerTimer = setInterval(() => this._schedulerTick(), LOOKAHEAD_MS);
    this._schedulerTick();
  }

  _schedulerTick() {
    if (!this.ctx || this._musicMuted || !this._activeTrackId) return;
    if (this.ctx.state !== "running") return;

    const track = TRACKS[this._activeTrackId] || TRACKS.studio;
    const stepSec = 60 / track.bpm / 4; // 16th-note duration
    const now = this.ctx.currentTime;

    // Prevent catch-up burst if the browser tab slept or frame stalled
    if (this._nextNoteTime < now - 0.15) {
      this._nextNoteTime = now + 0.04;
    }

    let stepsScheduled = 0;
    while (this._nextNoteTime < now + SCHEDULE_AHEAD_SEC && stepsScheduled < MAX_STEPS_PER_TICK) {
      const isOdd16th = (this._currentStep % 2) === 1;
      const swingOffset = isOdd16th ? stepSec * track.swing : 0;
      const playTime = this._nextNoteTime + swingOffset;

      const section = Math.floor(this._currentStep / 32) % 4;
      this._phraseToggle = section;
      this._scheduleStep(track, this._currentStep, section, playTime, stepSec);

      this._nextNoteTime += stepSec;
      this._currentStep = (this._currentStep + 1) % STEPS_PER_LOOP;
      stepsScheduled++;
    }
  }

  _scheduleStep(track, step, section, time, stepSec) {
    const secStep = step % 32;
    const barStep = step % 16;
    const chords = track.chords[section] || track.chords[0];
    const bass = track.bass[section] || track.bass[0];
    const lead = track.lead[section] || track.lead[0];
    const choir = track.choir ? track.choir[section] : null;

    const isReview = track.id === "review";
    const progress = isReview ? 0 : this._envState.progress;
    const highEnergy = !isReview && progress > 0.55;
    const quotaCrushed = !isReview && progress >= 1.0;
    const bassEnergyBoost = quotaCrushed ? 1.24 : highEnergy ? 1.14 : 1.0;

    if (chords[secStep]) {
      this._lastChordNotes = chords[secStep].notes;
    }

    // Section transition crash cymbal accent (entering C Chorus or wrapping to A)
    if (!isReview && secStep === 0 && (section === 0 || section === 2)) {
      this._musicCrash(time, section === 2 ? 0.24 : 0.18);
    }

    // Crisp drum fills on the last 4 steps of every 32-step section (steps 28..31, 60..63, 92..95, 124..127)
    const inFill = secStep >= 28;
    if (inFill) {
      this._scheduleDrumFill(track.id, section, secStep - 28, time);
    }

    if (track.id === "studio") {
      // --- STUDIO '95: 112 BPM Shibuya-kei bedroom funk ---
      if (!inFill) {
        if (barStep === 0 || barStep === 7 || barStep === 10 || (section >= 2 && barStep === 14)) {
          this._musicKick(time, barStep === 0 ? 0.86 : 0.64, 134, 46);
        }
        if (barStep === 4 || barStep === 12) {
          this._musicSnare(time, section >= 2 ? 0.62 : 0.56, 185, 0.11);
        } else if (barStep === 15 && section % 2 === 1) {
          this._musicSnare(time, 0.24, 210, 0.06);
        }
        if (barStep % 2 === 0) {
          const open = barStep === 14;
          this._musicHiHat(time, open ? 0.24 : (barStep % 4 === 0 ? 0.22 : 0.14), open ? 0.14 : 0.045);
        }
      }

      if (chords[secStep]) {
        const c = chords[secStep];
        this._musicRhodesChord(time, c.notes, c.dur, c.vel * 0.26);
      }
      if (bass[secStep]) {
        const [m, dur, vel] = bass[secStep];
        this._musicSlapBass(time, midiToHz(m), dur, vel * 0.42 * bassEnergyBoost, highEnergy ? 1.25 : 1.0);
      }
      if (lead[secStep]) {
        const [m, dur, vel] = lead[secStep];
        this._musicWhistleBell(time, midiToHz(m), dur, vel * 0.25);
      }
      if (choir && choir[secStep]) {
        const [m, dur, vel, vowel] = choir[secStep];
        this._musicFormantChoir(time, midiToHz(m), dur, vel * 0.28, vowel || "la");
      }
    } else if (track.id === "office") {
      // --- OFFICE '97: 118 BPM Corporate elevator bossa-nova ---
      if (!inFill) {
        if (barStep === 0 || barStep === 6 || barStep === 8 || barStep === 14) {
          this._musicKick(time, barStep === 0 || barStep === 8 ? 0.68 : 0.48, 112, 48);
        }
        if (barStep === 0 || barStep === 3 || barStep === 6 || barStep === 10 || barStep === 12) {
          this._musicClave(time, barStep === 0 || barStep === 6 ? 0.30 : 0.22);
        }
        const shakerVel = barStep % 4 === 0 ? 0.16 : (barStep % 2 === 0 ? 0.11 : 0.065);
        this._musicShaker(time, shakerVel);
      }

      if (chords[secStep]) {
        const c = chords[secStep];
        this._musicDx7Chord(time, c.notes, c.dur, c.vel * 0.22);
      }
      if (bass[secStep]) {
        const [m, dur, vel] = bass[secStep];
        this._musicWalkingBass(time, midiToHz(m), dur, vel * 0.44 * bassEnergyBoost, highEnergy ? 1.25 : 1.0);
      }
      if (lead[secStep]) {
        const [m, dur, vel] = lead[secStep];
        if (section === 1) {
          this._musicLoungeFlute(time, midiToHz(m), dur, vel * 0.24);
        } else {
          this._musicXylophone(time, midiToHz(m), dur, vel * 0.28);
        }
      }
      if (choir && choir[secStep]) {
        const [m, dur, vel, vowel] = choir[secStep];
        this._musicFormantChoir(time, midiToHz(m), dur, vel * 0.26, vowel || "la");
      }
    } else if (track.id === "mall") {
      // --- MALL '99: 126 BPM Shibuya mall-pop / vapor-funk ---
      if (!inFill) {
        if (barStep % 4 === 0) {
          this._musicKick(time, 0.90, 150, 48);
        }
        if (barStep === 4 || barStep === 12) {
          this._musicSnare(time, section >= 2 ? 0.68 : 0.62, 220, 0.10);
        }
        if (barStep % 4 === 2) {
          this._musicHiHat(time, 0.26, 0.12);
        } else if (barStep % 2 === 1) {
          this._musicHiHat(time, 0.10, 0.035);
        }
      }

      if (chords[secStep]) {
        const c = chords[secStep];
        this._musicSynthBrassChord(time, c.notes, c.dur, c.vel * 0.20);
      }
      if (bass[secStep]) {
        const [m, dur, vel] = bass[secStep];
        this._musicDiscoBass(time, midiToHz(m), dur, vel * 0.42 * bassEnergyBoost, highEnergy ? 1.25 : 1.0);
      }
      if (lead[secStep]) {
        const [m, dur, vel] = lead[secStep];
        this._musicArcadeLead(time, midiToHz(m), dur, vel * 0.22);
      }
      if (choir && choir[secStep]) {
        const [m, dur, vel, vowel] = choir[secStep];
        this._musicFormantChoir(time, midiToHz(m), dur, vel * 0.27, vowel || "la");
      }
    } else {
      // --- REVIEW: 96 BPM Chill lounge-jazz epilogue ---
      if (barStep === 0 || barStep === 10) {
        this._musicKick(time, 0.36, 98, 44);
      }
      if (barStep === 4 || barStep === 12) {
        this._musicClave(time, 0.12);
      }
      if (barStep % 2 === 0) {
        this._musicShaker(time, barStep % 4 === 0 ? 0.08 : 0.05);
      }

      if (chords[secStep]) {
        const c = chords[secStep];
        this._musicRhodesChord(time, c.notes, c.dur, c.vel * 0.24);
      }
      if (bass[secStep]) {
        const [m, dur, vel] = bass[secStep];
        this._musicWalkingBass(time, midiToHz(m), dur, vel * 0.36, 0.9);
      }
      if (lead[secStep]) {
        const [m, dur, vel] = lead[secStep];
        if (section === 1) {
          this._musicLoungeFlute(time, midiToHz(m), dur, vel * 0.20);
        } else {
          this._musicCelestaSparkle(time, midiToHz(m), dur, vel * 0.18);
        }
      }
      if (choir && choir[secStep]) {
        const [m, dur, vel, vowel] = choir[secStep];
        this._musicFormantChoir(time, midiToHz(m), dur, vel * 0.16, vowel || "oo");
      }
    }

    // --- ADAPTIVE LAYER 1: High-Altitude Celesta / Glockenspiel Sparkle (`elevated: true`) ---
    if (!isReview && this._envState.elevated && (barStep === 2 || barStep === 6 || barStep === 10 || barStep === 14)) {
      const pool = this._lastChordNotes && this._lastChordNotes.length > 0 ? this._lastChordNotes : [track.scaleRoot];
      const idx = (Math.floor(barStep / 4) + section) % pool.length;
      let sparkleMidi = pool[idx] + 24;
      while (sparkleMidi > 100) sparkleMidi -= 12;
      while (sparkleMidi < 84) sparkleMidi += 12;
      const sparkleAmp = barStep === 6 || barStep === 14 ? 0.14 : 0.105;
      this._musicCelestaSparkle(time, midiToHz(sparkleMidi), 0.24, sparkleAmp);
    }

    // --- ADAPTIVE LAYER 2: High-Progress Percussion Shimmer (`progress > 0.55`) ---
    if (highEnergy && !inFill) {
      if (barStep % 2 === 1) {
        this._musicHiHat(time, 0.13, 0.032);
      }
      if (barStep === 6 || barStep === 14) {
        this._musicShaker(time, 0.14);
      }
    }

    // --- ADAPTIVE LAYER 3: Quota Crushed! Celebratory Brass & Choir Harmonies (`progress >= 1.0`) ---
    if (quotaCrushed && (barStep === 0 || (section >= 2 && barStep === 8))) {
      const pool = this._lastChordNotes && this._lastChordNotes.length >= 3
        ? this._lastChordNotes.slice(-3).map((n) => n + 12)
        : [track.scaleRoot + 12, track.scaleRoot + 16, track.scaleRoot + 19];
      this._musicCelebrationHarmony(time, pool, stepSec * 5.2, section >= 2 ? 0.15 : 0.11);
    }
  }

  _scheduleDrumFill(trackId, section, subStep, time) {
    if (trackId === "review") {
      // Ultra-gentle lounge brush whisper on end of phrase
      if (subStep === 2 || subStep === 3) {
        this._musicShaker(time, subStep === 3 ? 0.12 : 0.08);
      }
      return;
    }

    if (trackId === "office") {
      // Crisp bossa rim-clave + descending tuned tom pickup
      const tomPitches = [245, 205, 165, 130];
      if (subStep === 0) {
        this._musicClave(time, 0.34);
        this._musicTom(time, tomPitches[0], tomPitches[0] * 0.65, 0.42);
      } else if (subStep === 1) {
        this._musicTom(time, tomPitches[1], tomPitches[1] * 0.65, 0.44);
      } else if (subStep === 2) {
        this._musicClave(time, 0.36);
        this._musicTom(time, tomPitches[2], tomPitches[2] * 0.65, 0.48);
      } else {
        this._musicTom(time, tomPitches[3], tomPitches[3] * 0.62, 0.54);
        this._musicHiHat(time, 0.24, 0.11);
      }
      return;
    }

    if (trackId === "mall") {
      // Energetic 90s arcade-pop snare + synth tom cascade into Chorus/Hook!
      const tomPitches = [290, 235, 185, 145];
      if (subStep === 0) {
        this._musicSnare(time, 0.64, 230, 0.09);
      } else if (subStep === 1) {
        this._musicTom(time, tomPitches[1], tomPitches[1] * 0.6, 0.52);
      } else if (subStep === 2) {
        this._musicSnare(time, 0.68, 240, 0.09);
        this._musicTom(time, tomPitches[2], tomPitches[2] * 0.6, 0.54);
      } else {
        this._musicSnare(time, 0.72, 250, 0.11);
        this._musicTom(time, tomPitches[3], tomPitches[3] * 0.58, 0.58);
        this._musicHiHat(time, 0.28, 0.12);
      }
      return;
    }

    // Studio '95 funky boom-bap drum fill
    const studioToms = [240, 196, 158, 128];
    if (subStep === 0) {
      this._musicSnare(time, 0.54, 195, 0.08);
    } else if (subStep === 1) {
      this._musicTom(time, studioToms[1], studioToms[1] * 0.64, 0.46);
    } else if (subStep === 2) {
      this._musicSnare(time, 0.62, 205, 0.09);
    } else {
      this._musicTom(time, studioToms[3], studioToms[3] * 0.62, 0.54);
      this._musicKick(time, 0.66, 130, 48);
      this._musicHiHat(time, 0.25, 0.12);
    }
  }

  // -------------------------------------------------------------------------
  // Procedural Music Instruments (All routed cleanly to this.musicBus)
  // -------------------------------------------------------------------------

  _musicKick(time, amp, startHz = 135, endHz = 46) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(startHz, time);
    osc.frequency.exponentialRampToValueAtTime(endHz, time + 0.065);
    g.gain.setValueAtTime(amp * 0.72, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.16);
    osc.connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + 0.17);
  }

  _musicTom(time, startHz, endHz, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(startHz, time);
    osc.frequency.exponentialRampToValueAtTime(Math.max(40, endHz), time + 0.085);
    g.gain.setValueAtTime(amp * 0.58, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.12);
    osc.connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + 0.13);
  }

  _musicSnare(time, amp, bodyHz = 190, dur = 0.10) {
    const ctx = this.ctx;
    if (this.whiteNoiseBuffer) {
      const n = ctx.createBufferSource();
      n.buffer = this.whiteNoiseBuffer;
      const hp = ctx.createBiquadFilter();
      hp.type = "bandpass";
      hp.frequency.value = 2100;
      hp.Q.value = 0.8;
      const ng = ctx.createGain();
      ng.gain.setValueAtTime(amp * 0.48, time);
      ng.gain.exponentialRampToValueAtTime(0.001, time + dur);
      n.connect(hp).connect(ng).connect(this.musicBus);
      n.start(time, Math.random() * 0.5, dur + 0.02);
    }
    const body = ctx.createOscillator();
    const bg = ctx.createGain();
    body.type = "triangle";
    body.frequency.setValueAtTime(bodyHz, time);
    body.frequency.exponentialRampToValueAtTime(105, time + 0.055);
    bg.gain.setValueAtTime(amp * 0.36, time);
    bg.gain.exponentialRampToValueAtTime(0.001, time + 0.065);
    body.connect(bg).connect(this.musicBus);
    body.start(time);
    body.stop(time + 0.075);
  }

  _musicHiHat(time, amp, dur = 0.045) {
    if (!this.whiteNoiseBuffer) return;
    const ctx = this.ctx;
    const n = ctx.createBufferSource();
    n.buffer = this.whiteNoiseBuffer;
    const hp = ctx.createBiquadFilter();
    hp.type = "highpass";
    hp.frequency.value = 7200;
    const g = ctx.createGain();
    g.gain.setValueAtTime(amp * 0.5, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur);
    n.connect(hp).connect(g).connect(this.musicBus);
    n.start(time, Math.random() * 0.7, dur + 0.015);
  }

  _musicCrash(time, amp = 0.22) {
    if (!this.whiteNoiseBuffer) return;
    const ctx = this.ctx;
    const n = ctx.createBufferSource();
    n.buffer = this.whiteNoiseBuffer;
    const hp = ctx.createBiquadFilter();
    hp.type = "highpass";
    hp.frequency.value = 5400;
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp * 0.55, time + 0.012);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.38);
    n.connect(hp).connect(g).connect(this.musicBus);
    n.start(time, Math.random() * 0.4, 0.42);
  }

  _musicClave(time, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(2480, time);
    osc.frequency.exponentialRampToValueAtTime(1920, time + 0.026);
    g.gain.setValueAtTime(amp * 0.55, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.032);
    osc.connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + 0.038);
  }

  _musicShaker(time, amp) {
    if (!this.whiteNoiseBuffer) return;
    const ctx = this.ctx;
    const n = ctx.createBufferSource();
    n.buffer = this.whiteNoiseBuffer;
    const bp = ctx.createBiquadFilter();
    bp.type = "bandpass";
    bp.frequency.value = 6400;
    bp.Q.value = 2.2;
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp * 0.45, time + 0.01);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.045);
    n.connect(bp).connect(g).connect(this.musicBus);
    n.start(time, Math.random() * 0.8, 0.055);
  }

  _musicRhodesChord(time, midiNotes, dur, amp) {
    const ctx = this.ctx;
    const perNoteAmp = amp / Math.sqrt(midiNotes.length);
    for (let i = 0; i < midiNotes.length; i++) {
      const hz = midiToHz(midiNotes[i]);
      const osc = ctx.createOscillator();
      const tine = ctx.createOscillator();
      const g = ctx.createGain();
      const tg = ctx.createGain();

      osc.type = "sine";
      osc.frequency.setValueAtTime(hz, time);

      tine.type = "triangle";
      tine.frequency.setValueAtTime(hz * 2.0, time);

      g.gain.setValueAtTime(0.001, time);
      g.gain.linearRampToValueAtTime(perNoteAmp, time + 0.012);
      g.gain.exponentialRampToValueAtTime(0.001, time + dur);

      tg.gain.setValueAtTime(perNoteAmp * 0.28, time);
      tg.gain.exponentialRampToValueAtTime(0.001, time + Math.min(0.11, dur * 0.45));

      osc.connect(g).connect(this.musicBus);
      tine.connect(tg).connect(this.musicBus);

      osc.start(time);
      tine.start(time);
      osc.stop(time + dur + 0.02);
      tine.stop(time + Math.min(0.13, dur + 0.02));
    }
  }

  _musicDx7Chord(time, midiNotes, dur, amp) {
    const ctx = this.ctx;
    const perNoteAmp = amp / Math.sqrt(midiNotes.length);
    for (let i = 0; i < midiNotes.length; i++) {
      const hz = midiToHz(midiNotes[i]);
      const car = ctx.createOscillator();
      const mod = ctx.createOscillator();
      const modGain = ctx.createGain();
      const outGain = ctx.createGain();

      car.type = "sine";
      car.frequency.setValueAtTime(hz, time);
      mod.type = "sine";
      mod.frequency.setValueAtTime(hz * 7.0, time); // Classic glassy 90s DX7 EP tine

      modGain.gain.setValueAtTime(hz * 0.9, time);
      modGain.gain.exponentialRampToValueAtTime(1.0, time + 0.085);

      outGain.gain.setValueAtTime(0.001, time);
      outGain.gain.linearRampToValueAtTime(perNoteAmp, time + 0.008);
      outGain.gain.exponentialRampToValueAtTime(0.001, time + dur);

      mod.connect(modGain).connect(car.frequency);
      car.connect(outGain).connect(this.musicBus);

      car.start(time);
      mod.start(time);
      car.stop(time + dur + 0.02);
      mod.stop(time + dur + 0.02);
    }
  }

  _musicSynthBrassChord(time, midiNotes, dur, amp) {
    const ctx = this.ctx;
    const lp = ctx.createBiquadFilter();
    lp.type = "lowpass";
    lp.frequency.setValueAtTime(750, time);
    lp.frequency.exponentialRampToValueAtTime(3200, time + 0.032);
    lp.frequency.exponentialRampToValueAtTime(1150, time + dur);
    lp.Q.value = 1.6;

    const g = ctx.createGain();
    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.015);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.03);

    lp.connect(g).connect(this.musicBus);

    for (let i = 0; i < midiNotes.length; i++) {
      const hz = midiToHz(midiNotes[i]);
      const osc = ctx.createOscillator();
      osc.type = "sawtooth";
      osc.frequency.setValueAtTime(hz, time);
      osc.detune.setValueAtTime((i % 2 === 0 ? -5 : 5), time);
      osc.connect(lp);
      osc.start(time);
      osc.stop(time + dur + 0.04);
    }
  }

  _musicSlapBass(time, hz, dur, amp, brightness = 1.0) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(1450 * brightness, time);
    lp.frequency.exponentialRampToValueAtTime(260 * brightness, time + 0.065);
    lp.Q.value = 2.4;

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.006);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.04);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.05);
  }

  _musicWalkingBass(time, hz, dur, amp, brightness = 1.0) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "triangle";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(520 * brightness, time);
    lp.frequency.exponentialRampToValueAtTime(210 * brightness, time + dur);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.01);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.03);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.04);
  }

  _musicDiscoBass(time, hz, dur, amp, brightness = 1.0) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(1650 * brightness, time);
    lp.frequency.exponentialRampToValueAtTime(340 * brightness, time + 0.08);
    lp.Q.value = 3.2;

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.005);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.02);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.03);
  }

  _musicWhistleBell(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const bell = ctx.createOscillator();
    const lfo = ctx.createOscillator();
    const lfoGain = ctx.createGain();
    const g = ctx.createGain();
    const bg = ctx.createGain();

    osc.type = "sine";
    osc.frequency.setValueAtTime(hz * 0.985, time);
    osc.frequency.exponentialRampToValueAtTime(hz, time + 0.022);

    lfo.type = "sine";
    lfo.frequency.value = 5.8;
    lfoGain.gain.value = hz * 0.009;
    lfo.connect(lfoGain).connect(osc.frequency);

    bell.type = "triangle";
    bell.frequency.setValueAtTime(hz * 2.0, time);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.015);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.06);

    bg.gain.setValueAtTime(amp * 0.24, time);
    bg.gain.exponentialRampToValueAtTime(0.001, time + 0.065);

    osc.connect(g).connect(this.musicBus);
    bell.connect(bg).connect(this.musicBus);

    osc.start(time);
    bell.start(time);
    lfo.start(time);
    osc.stop(time + dur + 0.08);
    bell.stop(time + 0.08);
    lfo.stop(time + dur + 0.08);
  }

  _musicXylophone(time, hz, dur, amp) {
    const ctx = this.ctx;
    const fund = ctx.createOscillator();
    const overtone = ctx.createOscillator();
    const g = ctx.createGain();
    const og = ctx.createGain();

    fund.type = "sine";
    fund.frequency.setValueAtTime(hz, time);
    overtone.type = "sine";
    overtone.frequency.setValueAtTime(hz * 3.0, time);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.004);
    g.gain.exponentialRampToValueAtTime(0.001, time + Math.max(0.14, dur));

    og.gain.setValueAtTime(amp * 0.32, time);
    og.gain.exponentialRampToValueAtTime(0.001, time + 0.045);

    fund.connect(g).connect(this.musicBus);
    overtone.connect(og).connect(this.musicBus);

    fund.start(time);
    overtone.start(time);
    fund.stop(time + Math.max(0.16, dur + 0.02));
    overtone.stop(time + 0.055);
  }

  _musicLoungeFlute(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();

    osc.type = "triangle";
    osc.frequency.setValueAtTime(hz, time);

    const lp = ctx.createBiquadFilter();
    lp.type = "lowpass";
    lp.frequency.value = 2600;

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.03);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.08);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.10);
  }

  _musicArcadeLead(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "square";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(3400, time);
    lp.frequency.exponentialRampToValueAtTime(1600, time + dur);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp * 0.72, time + 0.008);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.05);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.06);
  }

  /**
   * Katamari-style formant synth-choir / "la-la-la" vocaloid lead!
   * Dual-oscillator bright saw + warm detuned triangle routed into dual parallel
   * resonant formant bandpass filters (F1 & F2) with expressive vocal scoop & vibrato.
   */
  _musicFormantChoir(time, hz, dur, amp, vowel = "la") {
    const ctx = this.ctx;
    const [f1Hz, f2Hz, q1, q2] = FORMANT_VOWELS[vowel] || FORMANT_VOWELS.la;

    const saw = ctx.createOscillator();
    const tri = ctx.createOscillator();
    const lfo = ctx.createOscillator();
    const lfoGain = ctx.createGain();

    // Playful vocal scoop on attack ("la!")
    saw.type = "sawtooth";
    saw.frequency.setValueAtTime(hz * 0.968, time);
    saw.frequency.exponentialRampToValueAtTime(hz, time + 0.022);

    tri.type = "triangle";
    tri.frequency.setValueAtTime(hz * 0.968, time);
    tri.frequency.exponentialRampToValueAtTime(hz, time + 0.022);
    tri.detune.setValueAtTime(6, time);

    lfo.type = "sine";
    lfo.frequency.value = 5.6;
    lfoGain.gain.value = hz * 0.010;
    lfo.connect(lfoGain).connect(saw.frequency);
    lfo.connect(lfoGain).connect(tri.frequency);

    const srcMix = ctx.createGain();
    srcMix.gain.value = 0.75;
    saw.connect(srcMix);
    tri.connect(srcMix);

    // Dual-bandpass resonant formant filter bank (F1 chest + F2 vowel brightness)
    const bp1 = ctx.createBiquadFilter();
    bp1.type = "bandpass";
    bp1.frequency.setValueAtTime(vowel === "la" ? f1Hz * 0.72 : f1Hz, time);
    bp1.frequency.exponentialRampToValueAtTime(f1Hz, time + 0.024);
    bp1.Q.value = q1;

    const bp2 = ctx.createBiquadFilter();
    bp2.type = "bandpass";
    bp2.frequency.setValueAtTime(vowel === "la" ? f2Hz * 1.18 : f2Hz, time);
    bp2.frequency.exponentialRampToValueAtTime(f2Hz, time + 0.026);
    bp2.Q.value = q2;

    const g1 = ctx.createGain();
    g1.gain.value = 0.92;
    const g2 = ctx.createGain();
    g2.gain.value = 0.68;

    const env = ctx.createGain();
    env.gain.setValueAtTime(0.001, time);
    env.gain.linearRampToValueAtTime(amp, time + 0.022);
    env.gain.setValueAtTime(amp * 0.88, time + Math.max(0.03, dur * 0.75));
    env.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.075);

    srcMix.connect(bp1).connect(g1).connect(env);
    srcMix.connect(bp2).connect(g2).connect(env);
    env.connect(this.musicBus);

    const stopAt = time + dur + 0.09;
    saw.start(time);
    tri.start(time);
    lfo.start(time);
    saw.stop(stopAt);
    tri.stop(stopAt);
    lfo.stop(stopAt);
  }

  /**
   * Sparkling high-octave glockenspiel / celesta counter-accent for elevated altitude!
   */
  _musicCelestaSparkle(time, hz, dur, amp) {
    const ctx = this.ctx;
    const fund = ctx.createOscillator();
    const over = ctx.createOscillator();
    const g = ctx.createGain();
    const og = ctx.createGain();

    fund.type = "sine";
    fund.frequency.setValueAtTime(hz, time);

    over.type = "sine";
    over.frequency.setValueAtTime(hz * 2.0, time);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.004);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur);

    og.gain.setValueAtTime(amp * 0.36, time);
    og.gain.exponentialRampToValueAtTime(0.001, time + Math.min(0.09, dur * 0.45));

    fund.connect(g).connect(this.musicBus);
    over.connect(og).connect(this.musicBus);

    fund.start(time);
    over.start(time);
    fund.stop(time + dur + 0.02);
    over.stop(time + Math.min(0.11, dur + 0.02));
  }

  /**
   * Joyful celebratory brass & choir harmony swell unlocked when progress >= 1.0 (Quota Crushed!)
   */
  _musicCelebrationHarmony(time, midiNotes, dur, amp) {
    const ctx = this.ctx;
    const lp = ctx.createBiquadFilter();
    lp.type = "lowpass";
    lp.frequency.setValueAtTime(1200, time);
    lp.frequency.exponentialRampToValueAtTime(3800, time + 0.055);
    lp.frequency.exponentialRampToValueAtTime(1600, time + dur);
    lp.Q.value = 1.4;

    const g = ctx.createGain();
    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.03);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.05);

    lp.connect(g).connect(this.musicBus);

    for (let i = 0; i < midiNotes.length; i++) {
      const hz = midiToHz(midiNotes[i]);
      const osc = ctx.createOscillator();
      osc.type = i % 2 === 0 ? "sawtooth" : "triangle";
      osc.frequency.setValueAtTime(hz, time);
      osc.detune.setValueAtTime(i % 2 === 0 ? -6 : 6, time);
      osc.connect(lp);
      osc.start(time);
      osc.stop(time + dur + 0.06);
    }
  }

  // -------------------------------------------------------------------------
  // Rich Material-Specific Foley & Katamari Game-Feel SFX
  // -------------------------------------------------------------------------

  _activeScaleRoot() {
    const track = TRACKS[this._activeTrackId || this._desiredTrackId] || TRACKS.studio;
    return track.scaleRoot;
  }

  /**
   * Play a material-specific Katamari pickup sound harmonized to the active soundtrack!
   * @param {number} tier - Prop tier (0..5)
   * @param {string} materialTag - "metal" | "paper" | "plastic" | "glass" | "heavy"
   * @param {number} combo - Active pickup combo count (0..12+) for pentatonic climb
   */
  playPickup(tier = 0, materialTag = "plastic", combo = 0) {
    if (!this.ctx || this._sfxMuted) return;

    // Graceful fallback if called with legacy 2-arg signature playPickup(tier, combo)
    let mat = materialTag;
    let comboVal = combo;
    if (typeof materialTag === "number") {
      comboVal = materialTag;
      mat = tier >= 4 ? "heavy" : "plastic";
    }
    mat = String(mat || "plastic").toLowerCase();
    if (tier >= 4 && mat !== "metal" && mat !== "glass") {
      mat = "heavy";
    }

    const ctx = this.ctx;
    const now = ctx.currentTime;
    const comboIdx = clamp(Math.floor(comboVal || 0), 0, PENTATONIC_OFFSETS.length - 1);
    const scaleRoot = this._activeScaleRoot();
    // Smaller items sparkle higher; bigger tiers sit warmer/richer
    const tierOctaveShift = tier <= 0 ? 5 : tier === 1 ? 2 : tier === 2 ? 0 : tier === 3 ? -3 : -7;
    const musicalMidi = scaleRoot + tierOctaveShift + PENTATONIC_OFFSETS[comboIdx];
    const baseHz = midiToHz(musicalMidi);

    if (mat === "glass") {
      // Crisp sparkling ceramic / glass clink chime (lava_lamp, desk_lamp, coffee_mug, crt_tv, crt_monitor)
      const glassRoot = Math.min(2600, baseHz * 1.5);
      const partials = [1.0, 2.32, 3.86, 5.42];
      const amps = [0.11, 0.068, 0.036, 0.020];
      const durs = [0.20, 0.14, 0.085, 0.055];
      for (let i = 0; i < partials.length; i++) {
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(glassRoot * partials[i], now);
        g.gain.setValueAtTime(0.001, now);
        g.gain.linearRampToValueAtTime(amps[i], now + 0.003);
        g.gain.exponentialRampToValueAtTime(0.001, now + durs[i]);
        osc.connect(g).connect(this.sfxBus);
        osc.start(now);
        osc.stop(now + durs[i] + 0.015);
      }
      if (this.whiteNoiseBuffer) {
        // Tiny crisp porcelain "tink" transient
        const n = ctx.createBufferSource();
        n.buffer = this.whiteNoiseBuffer;
        const bp = ctx.createBiquadFilter();
        bp.type = "bandpass";
        bp.frequency.value = 5600;
        bp.Q.value = 3.2;
        const ng = ctx.createGain();
        ng.gain.setValueAtTime(0.085, now);
        ng.gain.exponentialRampToValueAtTime(0.001, now + 0.018);
        n.connect(bp).connect(ng).connect(this.sfxBus);
        n.start(now, Math.random() * 0.5, 0.025);
      }
      // Subtle cathode-tube thump for hefty Tier 3 CRT TVs / monitors
      if (tier >= 3) {
        const sub = ctx.createOscillator();
        const sg = ctx.createGain();
        sub.type = "sine";
        sub.frequency.setValueAtTime(148, now);
        sub.frequency.exponentialRampToValueAtTime(52, now + 0.11);
        sg.gain.setValueAtTime(0.14, now);
        sg.gain.exponentialRampToValueAtTime(0.001, now + 0.13);
        sub.connect(sg).connect(this.sfxBus);
        sub.start(now);
        sub.stop(now + 0.14);
      }
    } else if (mat === "metal") {
      // Bright metallic coin/can/clip clink: crisp inharmonic bell partials + musical chime
      const partials = [1.0, 2.756, 4.18];
      const amps = [0.11, 0.055, 0.032];
      const durs = [0.16, 0.11, 0.075];
      for (let i = 0; i < partials.length; i++) {
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = i === 0 ? "triangle" : "sine";
        osc.frequency.setValueAtTime(baseHz * partials[i], now);
        g.gain.setValueAtTime(amps[i], now);
        g.gain.exponentialRampToValueAtTime(0.001, now + durs[i]);
        osc.connect(g).connect(this.sfxBus);
        osc.start(now);
        osc.stop(now + durs[i] + 0.015);
      }
    } else if (mat === "paper") {
      // Crisp snap-rustle: tight high-band crinkle noise + warm marimba snap
      if (this.whiteNoiseBuffer) {
        const n = ctx.createBufferSource();
        n.buffer = this.whiteNoiseBuffer;
        const bp = ctx.createBiquadFilter();
        bp.type = "bandpass";
        bp.frequency.setValueAtTime(2400, now);
        bp.frequency.exponentialRampToValueAtTime(4800, now + 0.048);
        bp.Q.value = 1.8;
        const ng = ctx.createGain();
        ng.gain.setValueAtTime(0.11, now);
        ng.gain.exponentialRampToValueAtTime(0.001, now + 0.058);
        n.connect(bp).connect(ng).connect(this.sfxBus);
        n.start(now, Math.random() * 0.6, 0.07);
      }
      const osc = ctx.createOscillator();
      const g = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(baseHz * 0.92, now);
      osc.frequency.exponentialRampToValueAtTime(baseHz * 1.12, now + 0.045);
      g.gain.setValueAtTime(0.10, now);
      g.gain.exponentialRampToValueAtTime(0.001, now + 0.095);
      osc.connect(g).connect(this.sfxBus);
      osc.start(now);
      osc.stop(now + 0.11);
    } else if (mat === "heavy") {
      // Booming celebratory chord + punchy bass thump!
      const sub = ctx.createOscillator();
      const sg = ctx.createGain();
      sub.type = "sine";
      sub.frequency.setValueAtTime(125, now);
      sub.frequency.exponentialRampToValueAtTime(42, now + 0.16);
      sg.gain.setValueAtTime(0.22, now);
      sg.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      sub.connect(sg).connect(this.sfxBus);
      sub.start(now);
      sub.stop(now + 0.24);

      const chordIntervals = [0, 4, 7, 12];
      for (let i = 0; i < chordIntervals.length; i++) {
        const t = now + i * 0.024;
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = i === 0 ? "triangle" : "square";
        const lp = ctx.createBiquadFilter();
        lp.type = "lowpass";
        lp.frequency.value = 2800;
        osc.frequency.setValueAtTime(midiToHz(musicalMidi + chordIntervals[i]), t);
        g.gain.setValueAtTime(0.075, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.22);
        osc.connect(lp).connect(g).connect(this.sfxBus);
        osc.start(t);
        osc.stop(t + 0.24);
      }
    } else {
      // "plastic": Bubbly retro Katamari pop + cheerful harmonic blip!
      const pop = ctx.createOscillator();
      const pg = ctx.createGain();
      pop.type = "sine";
      pop.frequency.setValueAtTime(baseHz * 0.68, now);
      pop.frequency.exponentialRampToValueAtTime(baseHz * 1.18, now + 0.055);
      pg.gain.setValueAtTime(0.13, now);
      pg.gain.exponentialRampToValueAtTime(0.001, now + 0.095);
      pop.connect(pg).connect(this.sfxBus);
      pop.start(now);
      pop.stop(now + 0.11);

      const sparkle = ctx.createOscillator();
      const sg = ctx.createGain();
      sparkle.type = "triangle";
      sparkle.frequency.setValueAtTime(baseHz * 1.5, now + 0.015);
      sparkle.frequency.exponentialRampToValueAtTime(baseHz * 2.0, now + 0.075);
      sg.gain.setValueAtTime(0.06, now + 0.015);
      sg.gain.exponentialRampToValueAtTime(0.001, now + 0.105);
      sparkle.connect(sg).connect(this.sfxBus);
      sparkle.start(now + 0.015);
      sparkle.stop(now + 0.115);
    }

    // Extra harmonic fifth shimmer on high streaks (combo >= 5)
    if (comboIdx >= 5) {
      const bonus = ctx.createOscillator();
      const bg = ctx.createGain();
      bonus.type = "sine";
      bonus.frequency.setValueAtTime(baseHz * 1.5, now + 0.025);
      bg.gain.setValueAtTime(0.045, now + 0.025);
      bg.gain.exponentialRampToValueAtTime(0.001, now + 0.14);
      bonus.connect(bg).connect(this.sfxBus);
      bonus.start(now + 0.025);
      bonus.stop(now + 0.15);
    }
  }

  /**
   * Play collision bump feedback: "soft" | "medium" | "heavy"
   * (Also accepts legacy boolean: false -> "medium", true -> "heavy").
   */
  playBump(severity = "medium") {
    if (!this.ctx || this._sfxMuted) return;
    let level = severity;
    if (typeof severity === "boolean") {
      level = severity ? "heavy" : "medium";
    }
    level = String(level || "medium").toLowerCase();

    const ctx = this.ctx;
    const now = ctx.currentTime;

    if (level === "soft") {
      const osc = ctx.createOscillator();
      const g = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(106, now);
      osc.frequency.exponentialRampToValueAtTime(52, now + 0.07);
      g.gain.setValueAtTime(0.08, now);
      g.gain.exponentialRampToValueAtTime(0.001, now + 0.08);
      osc.connect(g).connect(this.sfxBus);
      osc.start(now);
      osc.stop(now + 0.09);
      return;
    }

    if (level === "heavy") {
      const impact = ctx.createOscillator();
      const ig = ctx.createGain();
      impact.type = "sawtooth";
      const lp = ctx.createBiquadFilter();
      lp.type = "lowpass";
      lp.frequency.setValueAtTime(420, now);
      lp.frequency.exponentialRampToValueAtTime(95, now + 0.24);
      impact.frequency.setValueAtTime(185, now);
      impact.frequency.exponentialRampToValueAtTime(34, now + 0.24);
      ig.gain.setValueAtTime(0.22, now);
      ig.gain.exponentialRampToValueAtTime(0.001, now + 0.27);
      impact.connect(lp).connect(ig).connect(this.sfxBus);
      impact.start(now);
      impact.stop(now + 0.28);

      if (this.whiteNoiseBuffer) {
        const n = ctx.createBufferSource();
        n.buffer = this.whiteNoiseBuffer;
        const nlp = ctx.createBiquadFilter();
        nlp.type = "lowpass";
        nlp.frequency.value = 950;
        const ng = ctx.createGain();
        ng.gain.setValueAtTime(0.17, now);
        ng.gain.exponentialRampToValueAtTime(0.001, now + 0.16);
        n.connect(nlp).connect(ng).connect(this.sfxBus);
        n.start(now, Math.random() * 0.4, 0.18);
      }

      const clatterFreqs = [680, 510, 820, 440];
      for (let i = 0; i < clatterFreqs.length; i++) {
        const t = now + 0.055 + i * 0.048;
        const c = ctx.createOscillator();
        const cg = ctx.createGain();
        c.type = i % 2 === 0 ? "triangle" : "square";
        c.frequency.setValueAtTime(clatterFreqs[i], t);
        c.frequency.exponentialRampToValueAtTime(clatterFreqs[i] * 0.62, t + 0.04);
        cg.gain.setValueAtTime(0.065 * (1 - i * 0.16), t);
        cg.gain.exponentialRampToValueAtTime(0.001, t + 0.05);
        c.connect(cg).connect(this.sfxBus);
        c.start(t);
        c.stop(t + 0.055);
      }
      return;
    }

    // "medium": Rubberized bounce boing!
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(155, now);
    osc.frequency.exponentialRampToValueAtTime(84, now + 0.06);
    osc.frequency.exponentialRampToValueAtTime(132, now + 0.12);
    osc.frequency.exponentialRampToValueAtTime(72, now + 0.16);
    g.gain.setValueAtTime(0.14, now);
    g.gain.exponentialRampToValueAtTime(0.001, now + 0.17);
    osc.connect(g).connect(this.sfxBus);
    osc.start(now);
    osc.stop(now + 0.18);
  }

  /** Soft brush helper (alias for playBump("soft")) */
  playBrush() {
    this.playBump("soft");
  }

  /**
   * Punchy hollow wood/metal cabinet rattle + rapid descending wooden-clatter ticks
   * matching `droppedCount` when bumping shakable furniture!
   */
  playFurnitureShake(droppedCount = 1) {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const count = clamp(Math.round(Number(droppedCount) || 1), 1, 8);

    // 1. Hollow wooden/metal cabinet double-thump body
    const bodyFreqs = [138, 178];
    for (let b = 0; b < 2; b++) {
      const t = now + b * 0.052;
      const osc = ctx.createOscillator();
      const bp = ctx.createBiquadFilter();
      const g = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(bodyFreqs[b], t);
      osc.frequency.exponentialRampToValueAtTime(58, t + 0.11);
      bp.type = "bandpass";
      bp.frequency.value = 340 + b * 120;
      bp.Q.value = 2.2;
      g.gain.setValueAtTime(b === 0 ? 0.22 : 0.14, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.13);
      osc.connect(bp).connect(g).connect(this.sfxBus);
      osc.start(t);
      osc.stop(t + 0.14);
    }

    // 2. Cabinet drawer / metal frame rattle burst
    if (this.whiteNoiseBuffer) {
      const n = ctx.createBufferSource();
      n.buffer = this.whiteNoiseBuffer;
      const bp = ctx.createBiquadFilter();
      bp.type = "bandpass";
      bp.frequency.setValueAtTime(1100, now);
      bp.frequency.exponentialRampToValueAtTime(580, now + 0.16);
      bp.Q.value = 2.6;
      const ng = ctx.createGain();
      ng.gain.setValueAtTime(0.14, now);
      ng.gain.exponentialRampToValueAtTime(0.001, now + 0.17);
      n.connect(bp).connect(ng).connect(this.sfxBus);
      n.start(now, Math.random() * 0.5, 0.19);
    }

    // 3. Rapid descending wooden-clatter ticks matching droppedCount
    for (let i = 0; i < count; i++) {
      const t = now + 0.065 + i * 0.044;
      const startHz = Math.max(260, 920 - i * 82);
      const tick = ctx.createOscillator();
      const tg = ctx.createGain();
      tick.type = "triangle";
      tick.frequency.setValueAtTime(startHz, t);
      tick.frequency.exponentialRampToValueAtTime(startHz * 0.58, t + 0.036);
      tg.gain.setValueAtTime(0.11 * (1 - i * 0.07), t);
      tg.gain.exponentialRampToValueAtTime(0.001, t + 0.044);
      tick.connect(tg).connect(this.sfxBus);
      tick.start(t);
      tick.stop(t + 0.05);
    }
  }

  /**
   * Subtle cozy soft whoosh when ducking under (`entering = true`) or popping out
   * (`entering = false`) from underneath big furniture!
   */
  playUnderDuck(entering = true) {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const isEntering = Boolean(entering);

    // Cozy filtered pink-noise air whoosh
    if (this.pinkNoiseBuffer) {
      const n = ctx.createBufferSource();
      n.buffer = this.pinkNoiseBuffer;
      const bp = ctx.createBiquadFilter();
      bp.type = "bandpass";
      bp.frequency.setValueAtTime(isEntering ? 760 : 310, now);
      bp.frequency.exponentialRampToValueAtTime(isEntering ? 240 : 1220, now + 0.16);
      bp.Q.value = 1.9;
      const ng = ctx.createGain();
      ng.gain.setValueAtTime(0.001, now);
      ng.gain.linearRampToValueAtTime(0.11, now + 0.035);
      ng.gain.exponentialRampToValueAtTime(0.001, now + 0.18);
      n.connect(bp).connect(ng).connect(this.sfxBus);
      n.start(now, Math.random() * 0.6, 0.20);
    }

    // Soft tonal ducking sigh / pop-out lift
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(isEntering ? 340 : 280, now);
    osc.frequency.exponentialRampToValueAtTime(isEntering ? 190 : 520, now + 0.13);
    g.gain.setValueAtTime(0.001, now);
    g.gain.linearRampToValueAtTime(0.055, now + 0.025);
    g.gain.exponentialRampToValueAtTime(0.001, now + 0.15);
    osc.connect(g).connect(this.sfxBus);
    osc.start(now);
    osc.stop(now + 0.16);
  }

  /**
   * Joyful twinkling 3-note celesta chord when reaching high landmarks (>= 0.85m)!
   */
  playSummitChime() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const root = this._activeScaleRoot();
    // Twinkling 3-note high Major triad (root+12, root+16, root+19) with bell shimmer
    const intervals = [12, 16, 19];
    intervals.forEach((semi, i) => {
      const t = now + i * 0.068;
      const hz = midiToHz(root + semi);
      const dur = i === 2 ? 0.44 : 0.28;

      const fund = ctx.createOscillator();
      const over = ctx.createOscillator();
      const g = ctx.createGain();
      const og = ctx.createGain();

      fund.type = "sine";
      fund.frequency.setValueAtTime(hz, t);
      over.type = "triangle";
      over.frequency.setValueAtTime(hz * 2.0, t);

      g.gain.setValueAtTime(0.001, t);
      g.gain.linearRampToValueAtTime(0.11, t + 0.006);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);

      og.gain.setValueAtTime(0.048, t);
      og.gain.exponentialRampToValueAtTime(0.001, t + 0.11);

      fund.connect(g).connect(this.sfxBus);
      over.connect(og).connect(this.sfxBus);

      fund.start(t);
      over.start(t);
      fund.stop(t + dur + 0.02);
      over.stop(t + 0.12);
    });
  }

  /**
   * Sparkling retro secret-stash chime when picking up hidden under-furniture loot!
   */
  playDiscovery() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const root = this._activeScaleRoot();
    // Classic 90s retro treasure sparkle arpeggio: 5th -> Maj7 -> 9th -> High 5th
    const intervals = [7, 11, 14, 19];
    intervals.forEach((semi, i) => {
      const t = now + i * 0.052;
      const hz = midiToHz(root + semi);
      const isLast = i === intervals.length - 1;
      const dur = isLast ? 0.38 : 0.16;

      const car = ctx.createOscillator();
      const sparkle = ctx.createOscillator();
      const g = ctx.createGain();
      const sg = ctx.createGain();

      car.type = "triangle";
      car.frequency.setValueAtTime(hz, t);
      sparkle.type = "sine";
      sparkle.frequency.setValueAtTime(hz * 3.0, t);

      g.gain.setValueAtTime(0.001, t);
      g.gain.linearRampToValueAtTime(0.105, t + 0.005);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);

      sg.gain.setValueAtTime(0.045, t);
      sg.gain.exponentialRampToValueAtTime(0.001, t + (isLast ? 0.18 : 0.07));

      car.connect(g).connect(this.sfxBus);
      sparkle.connect(sg).connect(this.sfxBus);

      car.start(t);
      sparkle.start(t);
      car.stop(t + dur + 0.02);
      sparkle.stop(t + (isLast ? 0.20 : 0.08));
    });
  }

  /** Punchy rising turbo synth whoosh! */
  playDash() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;

    const osc1 = ctx.createOscillator();
    const osc2 = ctx.createOscillator();
    const g = ctx.createGain();
    osc1.type = "triangle";
    osc2.type = "sawtooth";

    osc1.frequency.setValueAtTime(175, now);
    osc1.frequency.exponentialRampToValueAtTime(590, now + 0.16);
    osc2.frequency.setValueAtTime(262, now);
    osc2.frequency.exponentialRampToValueAtTime(880, now + 0.16);

    const lp = ctx.createBiquadFilter();
    lp.type = "lowpass";
    lp.frequency.setValueAtTime(900, now);
    lp.frequency.exponentialRampToValueAtTime(3200, now + 0.15);

    g.gain.setValueAtTime(0.12, now);
    g.gain.exponentialRampToValueAtTime(0.001, now + 0.21);

    osc1.connect(lp);
    osc2.connect(lp);
    lp.connect(g).connect(this.sfxBus);
    osc1.start(now);
    osc2.start(now);
    osc1.stop(now + 0.22);
    osc2.stop(now + 0.22);

    if (this.whiteNoiseBuffer) {
      const n = ctx.createBufferSource();
      n.buffer = this.whiteNoiseBuffer;
      const bp = ctx.createBiquadFilter();
      bp.type = "bandpass";
      bp.frequency.setValueAtTime(480, now);
      bp.frequency.exponentialRampToValueAtTime(2500, now + 0.18);
      bp.Q.value = 1.6;
      const ng = ctx.createGain();
      ng.gain.setValueAtTime(0.11, now);
      ng.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      n.connect(bp).connect(ng).connect(this.sfxBus);
      n.start(now, Math.random() * 0.4, 0.24);
    }
  }

  /** Quick soft filtered noise skid puff when braking/reversing sharply */
  playBrakeSkid() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;

    if (this.pinkNoiseBuffer) {
      const n = ctx.createBufferSource();
      n.buffer = this.pinkNoiseBuffer;
      const bp = ctx.createBiquadFilter();
      bp.type = "bandpass";
      bp.frequency.setValueAtTime(1450, now);
      bp.frequency.exponentialRampToValueAtTime(580, now + 0.12);
      bp.Q.value = 2.6;
      const ng = ctx.createGain();
      ng.gain.setValueAtTime(0.095, now);
      ng.gain.exponentialRampToValueAtTime(0.001, now + 0.13);
      n.connect(bp).connect(ng).connect(this.sfxBus);
      n.start(now, Math.random() * 0.6, 0.14);
    }
  }

  /** Crisp grounded floor thump (intensity 0.2..1.0) */
  playLanding(intensity = 0.7) {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const lvl = clamp(intensity, 0.2, 1.0);

    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(110 + lvl * 28, now);
    osc.frequency.exponentialRampToValueAtTime(40, now + 0.095);
    g.gain.setValueAtTime(0.06 + lvl * 0.085, now);
    g.gain.exponentialRampToValueAtTime(0.001, now + 0.11);
    osc.connect(g).connect(this.sfxBus);
    osc.start(now);
    osc.stop(now + 0.12);
  }

  /** Alias for playLanding() */
  playLand(intensity = 0.7) {
    this.playLanding(intensity);
  }

  /** Joyful Katamari-style brass/bell ascending arpeggio on Zone unlock! */
  playZoneFanfare() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const root = this._activeScaleRoot();
    const notes = [0, 4, 7, 11, 14].map((o) => midiToHz(root + o));
    this._duckMusic(0.55, 0.50, 0.35);

    notes.forEach((hz, i) => {
      const t = now + i * 0.068;
      const dur = i === notes.length - 1 ? 0.36 : 0.14;
      const brass = ctx.createOscillator();
      const bell = ctx.createOscillator();
      const lp = ctx.createBiquadFilter();
      const g = ctx.createGain();

      brass.type = "sawtooth";
      brass.frequency.setValueAtTime(hz, t);
      bell.type = "triangle";
      bell.frequency.setValueAtTime(hz * 2, t);

      lp.type = "lowpass";
      lp.frequency.setValueAtTime(2800, t);
      lp.frequency.exponentialRampToValueAtTime(1100, t + dur);

      g.gain.setValueAtTime(0.001, t);
      g.gain.linearRampToValueAtTime(0.09, t + 0.012);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);

      brass.connect(lp);
      bell.connect(lp);
      lp.connect(g).connect(this.sfxBus);

      brass.start(t);
      bell.start(t);
      brass.stop(t + dur + 0.02);
      bell.stop(t + dur + 0.02);
    });
  }

  /** Big triumphant 90s game-show chord flourish when reaching Quota! */
  playQuotaFanfare() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const root = this._activeScaleRoot();
    this._duckMusic(0.42, 0.90, 0.45);

    const run = [0, 2, 4, 7, 9, 12];
    run.forEach((o, i) => {
      const t = now + i * 0.045;
      const osc = ctx.createOscillator();
      const g = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(midiToHz(root + o), t);
      g.gain.setValueAtTime(0.09, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.15);
      osc.connect(g).connect(this.sfxBus);
      osc.start(t);
      osc.stop(t + 0.16);
    });

    const chordTime = now + run.length * 0.045 + 0.02;
    const chord = [0, 4, 7, 11, 14, 16];
    const lp = ctx.createBiquadFilter();
    lp.type = "lowpass";
    lp.frequency.setValueAtTime(900, chordTime);
    lp.frequency.exponentialRampToValueAtTime(4200, chordTime + 0.08);
    lp.frequency.exponentialRampToValueAtTime(1800, chordTime + 0.72);
    const cg = ctx.createGain();
    cg.gain.setValueAtTime(0.001, chordTime);
    cg.gain.linearRampToValueAtTime(0.16, chordTime + 0.03);
    cg.gain.exponentialRampToValueAtTime(0.001, chordTime + 0.78);
    lp.connect(cg).connect(this.sfxBus);

    chord.forEach((o, i) => {
      const osc = ctx.createOscillator();
      osc.type = i % 2 === 0 ? "sawtooth" : "triangle";
      osc.frequency.setValueAtTime(midiToHz(root + o), chordTime);
      osc.detune.setValueAtTime(i % 2 === 0 ? -4 : 4, chordTime);
      osc.connect(lp);
      osc.start(chordTime);
      osc.stop(chordTime + 0.80);
    });
  }

  /** Celebratory victory fanfare OR comical descending wah-wah corporate jingle */
  playRoundEnd(won = true) {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    this._duckMusic(0.35, 1.15, 0.5);

    if (won) {
      const root = this._activeScaleRoot();
      const seq = [
        [0, 0.00, 0.12],
        [4, 0.11, 0.12],
        [7, 0.22, 0.12],
        [12, 0.34, 0.22],
        [9, 0.56, 0.14],
        [12, 0.70, 0.58],
      ];
      seq.forEach(([semi, offset, dur]) => {
        const t = now + offset;
        const hz = midiToHz(root + semi);
        const osc = ctx.createOscillator();
        const over = ctx.createOscillator();
        const lp = ctx.createBiquadFilter();
        const g = ctx.createGain();
        osc.type = "sawtooth";
        over.type = "triangle";
        osc.frequency.setValueAtTime(hz, t);
        over.frequency.setValueAtTime(hz * 2, t);
        lp.type = "lowpass";
        lp.frequency.setValueAtTime(3000, t);
        lp.frequency.exponentialRampToValueAtTime(1400, t + dur);
        g.gain.setValueAtTime(0.001, t);
        g.gain.linearRampToValueAtTime(0.11, t + 0.015);
        g.gain.exponentialRampToValueAtTime(0.001, t + dur);
        osc.connect(lp);
        over.connect(lp);
        lp.connect(g).connect(this.sfxBus);
        osc.start(t);
        over.start(t);
        osc.stop(t + dur + 0.03);
        over.stop(t + dur + 0.03);
      });
    } else {
      const wahNotes = [
        { midi: 67, offset: 0.00, dur: 0.24, wobble: false },
        { midi: 66, offset: 0.25, dur: 0.24, wobble: false },
        { midi: 65, offset: 0.50, dur: 0.24, wobble: false },
        { midi: 64, offset: 0.75, dur: 0.62, wobble: true },
      ];
      wahNotes.forEach(({ midi, offset, dur, wobble }) => {
        const t = now + offset;
        const hz = midiToHz(midi);
        const osc = ctx.createOscillator();
        const bp = ctx.createBiquadFilter();
        const g = ctx.createGain();

        osc.type = "sawtooth";
        osc.frequency.setValueAtTime(hz, t);
        if (wobble) {
          osc.frequency.linearRampToValueAtTime(hz * 0.94, t + dur);
          const lfo = ctx.createOscillator();
          const lg = ctx.createGain();
          lfo.frequency.value = 6.2;
          lg.gain.value = 9.5;
          lfo.connect(lg).connect(osc.frequency);
          lfo.start(t);
          lfo.stop(t + dur + 0.03);
        }

        bp.type = "bandpass";
        bp.frequency.setValueAtTime(1150, t);
        bp.frequency.exponentialRampToValueAtTime(380, t + dur);
        bp.Q.value = 3.4;

        g.gain.setValueAtTime(0.001, t);
        g.gain.linearRampToValueAtTime(0.16, t + 0.025);
        g.gain.exponentialRampToValueAtTime(0.001, t + dur);

        osc.connect(bp).connect(g).connect(this.sfxBus);
        osc.start(t);
        osc.stop(t + dur + 0.03);
      });
    }
  }

  /** Generic retro arpeggio helper for quick UI/callout chimes */
  playArpeggio(notes = [523.25, 659.25, 783.99, 1046.5]) {
    if (!this.ctx || this._sfxMuted || !Array.isArray(notes)) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    notes.forEach((hz, i) => {
      const t = now + i * 0.065;
      const osc = ctx.createOscillator();
      const g = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(hz, t);
      g.gain.setValueAtTime(0.09, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
      osc.connect(g).connect(this.sfxBus);
      osc.start(t);
      osc.stop(t + 0.13);
    });
  }

  /**
   * Smooth, subtle velocity-reactive rolling texture hum.
   * Silences cleanly when airborne, stopped, or muted.
   * @param {number} speedNorm - Normalized speed (0..1+)
   * @param {boolean} onGround - True when rolling on floor/ramp
   * @param {boolean} isDashing - True during turbo dash boost
   * @param {number} [sizeNorm=0.3] - Optional normalized Katamari size (0..1) for bass depth
   */
  updateRollHum(speedNorm = 0, onGround = false, isDashing = false, sizeNorm = 0.3) {
    if (!this.ctx || !this.rollGain) return;
    const now = this.ctx.currentTime;
    const sp = clamp(speedNorm || 0, 0, 1.35);

    if (this._sfxMuted || !onGround || sp < 0.045) {
      this.rollGain.gain.setTargetAtTime(0.0, now, 0.05);
      return;
    }

    const sz = clamp(sizeNorm || 0, 0, 1);
    const baseGain = Math.min(0.048, sp * sp * 0.042);
    const targetGain = isDashing ? Math.min(0.064, baseGain * 1.35) : baseGain;
    const targetCutoff = Math.max(70, 95 + sp * 175 + (isDashing ? 120 : 0) - sz * 35);
    const targetPitch = Math.max(32, 58 - sz * 22 + sp * 20 + (isDashing ? 14 : 0));

    this.rollGain.gain.setTargetAtTime(targetGain, now, 0.055);
    this.rollFilter.frequency.setTargetAtTime(targetCutoff, now, 0.065);
    this.rollSubOsc.frequency.setTargetAtTime(targetPitch, now, 0.065);
  }

  /**
   * Backwards-compatible alias for legacy RetroAudio.updateRumble(speedRatio, radius, grounded, active).
   */
  updateRumble(speedRatio, radius, grounded, active) {
    const sizeNorm = clamp((radius || 0.1) / 1.4, 0, 1);
    this.updateRollHum(active ? speedRatio : 0, Boolean(grounded && active), false, sizeNorm);
  }
}

export default StudioAudio;
