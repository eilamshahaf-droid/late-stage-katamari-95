/**
 * StudioAudio — Zero-External-Asset Web Audio Engine for Late-Stage Katamari '95
 *
 * Features:
 * - 3 distinct looping procedural 90s Shibuya-kei / lounge / vapor-funk soundtracks
 *   driven by a drift-free Web Audio lookahead scheduler (setInterval + ctx.currentTime):
 *     1. "studio" (112 BPM, F Major)  — Warm 90s Shibuya-kei / lo-fi bedroom funk
 *     2. "office" (118 BPM, C Major)  — Satirical 90s corporate elevator bossa-nova
 *     3. "mall"   (126 BPM, G Major)  — High-energy 90s Shibuya mall-pop / vapor-funk
 * - Material-specific foley pickups ("metal", "paper", "plastic", "heavy") with
 *   key-synced pentatonic combo climbing (combo 0..12)
 * - Tactile bumps ("soft", "medium", "heavy"), turbo dash, brake skid, landing thump,
 *   zone/quota fanfares, win/loss jingles, and smooth velocity-reactive rolling hum
 * - Safe mobile iOS Safari & Android Chrome AudioContext unlock + gentle master bus
 */

const LOOKAHEAD_MS = 25;
const SCHEDULE_AHEAD_SEC = 0.115;
const MAX_STEPS_PER_TICK = 6;
const DEFAULT_MUSIC_GAIN = 0.16;
const DEFAULT_SFX_GAIN = 0.88;

const PENTATONIC_OFFSETS = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28];

function midiToHz(midi) {
  return 440 * Math.pow(2, (midi - 69) / 12);
}

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

/**
 * Pure helper to map any Late-Stage Katamari '95 prop/furniture ID + tier
 * onto one of StudioAudio's 4 foley material tags: "metal" | "paper" | "plastic" | "heavy".
 */
export function inferMaterialTag(propId = "", tier = 0) {
  if (tier >= 4) return "heavy";
  const id = String(propId || "").toLowerCase();
  if (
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
    id.includes("vending") ||
    id.includes("sedan") ||
    id.includes("lamp") ||
    id.includes("fountain")
  ) {
    return tier >= 3 && (id.includes("vending") || id.includes("sedan") || id.includes("cabinet"))
      ? "heavy"
      : "metal";
  }
  if (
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
  if (id.includes("phone")) {
    return "plastic";
  }
  if (
    id.includes("futon") ||
    id.includes("desk") ||
    id.includes("couch") ||
    id.includes("sofa") ||
    id.includes("stand") ||
    id.includes("bench") ||
    id.includes("copy_machine") ||
    id.includes("crt_tv")
  ) {
    return "heavy";
  }
  return "plastic";
}

// ---------------------------------------------------------------------------
// 3 Procedural 90s Track Definitions (64 steps = 4 bars of 16th notes, A/B)
// ---------------------------------------------------------------------------

const TRACKS = {
  // 1. Studio Apartment '95 — 112 BPM, F Major Shibuya-kei / lo-fi bedroom funk
  studio: {
    id: "studio",
    bpm: 112,
    swing: 0.16,
    scaleRoot: 65, // F4
    chordsA: {
      // Bar 0: Fmaj9, Bar 1: Dm9, Bar 2: Gm9, Bar 3: C13
      0: { notes: [53, 57, 60, 64, 67], dur: 0.58, vel: 0.82 },
      6: { notes: [57, 60, 64, 67], dur: 0.28, vel: 0.55 },
      10: { notes: [53, 57, 60, 64], dur: 0.42, vel: 0.65 },
      16: { notes: [50, 53, 57, 60, 64], dur: 0.58, vel: 0.82 },
      22: { notes: [53, 57, 60, 64], dur: 0.28, vel: 0.55 },
      28: { notes: [50, 57, 60, 64], dur: 0.34, vel: 0.62 },
      32: { notes: [55, 58, 62, 65, 69], dur: 0.58, vel: 0.84 },
      38: { notes: [58, 62, 65, 69], dur: 0.28, vel: 0.58 },
      42: { notes: [55, 58, 62, 65], dur: 0.40, vel: 0.65 },
      48: { notes: [48, 52, 55, 58, 62, 69], dur: 0.52, vel: 0.85 },
      54: { notes: [52, 58, 62, 69], dur: 0.26, vel: 0.60 },
      58: { notes: [52, 58, 62, 67], dur: 0.42, vel: 0.72 },
    },
    chordsB: {
      // B-section lift: Bbmaj9 -> Am7 -> Gm9 -> C13
      0: { notes: [58, 62, 65, 69, 72], dur: 0.58, vel: 0.86 },
      6: { notes: [62, 65, 69, 72], dur: 0.28, vel: 0.58 },
      10: { notes: [58, 62, 65, 69], dur: 0.42, vel: 0.68 },
      16: { notes: [57, 60, 64, 67], dur: 0.56, vel: 0.82 },
      22: { notes: [57, 60, 64, 69], dur: 0.28, vel: 0.56 },
      26: { notes: [57, 60, 64, 67], dur: 0.40, vel: 0.65 },
      32: { notes: [55, 58, 62, 65, 69], dur: 0.58, vel: 0.85 },
      38: { notes: [58, 62, 65, 69], dur: 0.28, vel: 0.60 },
      44: { notes: [55, 62, 65, 69], dur: 0.34, vel: 0.66 },
      48: { notes: [48, 52, 58, 62, 69], dur: 0.48, vel: 0.88 },
      54: { notes: [48, 52, 58, 64, 67], dur: 0.30, vel: 0.66 },
      60: { notes: [52, 58, 62, 67], dur: 0.36, vel: 0.78 },
    },
    // Bouncy muted slap-bass (MIDI notes)
    bassA: {
      0: [41, 0.22, 0.95], 3: [41, 0.12, 0.65], 6: [53, 0.14, 0.80], 10: [48, 0.16, 0.78], 14: [45, 0.14, 0.72],
      16: [38, 0.22, 0.95], 19: [38, 0.12, 0.65], 22: [50, 0.14, 0.82], 26: [45, 0.16, 0.76], 30: [41, 0.14, 0.72],
      32: [43, 0.22, 0.95], 35: [43, 0.12, 0.68], 38: [55, 0.14, 0.82], 42: [50, 0.16, 0.78], 46: [46, 0.14, 0.72],
      48: [36, 0.22, 0.95], 51: [43, 0.12, 0.70], 54: [48, 0.14, 0.86], 58: [46, 0.14, 0.76], 60: [43, 0.14, 0.80], 62: [40, 0.14, 0.75],
    },
    bassB: {
      0: [46, 0.22, 0.95], 3: [46, 0.12, 0.68], 6: [58, 0.14, 0.82], 10: [53, 0.16, 0.78], 14: [50, 0.14, 0.74],
      16: [45, 0.22, 0.92], 19: [45, 0.12, 0.66], 22: [57, 0.14, 0.80], 26: [52, 0.16, 0.76], 30: [48, 0.14, 0.72],
      32: [43, 0.22, 0.95], 35: [43, 0.12, 0.68], 38: [55, 0.14, 0.84], 42: [50, 0.16, 0.78], 46: [45, 0.14, 0.75],
      48: [36, 0.22, 0.96], 50: [48, 0.12, 0.78], 54: [43, 0.14, 0.82], 56: [48, 0.16, 0.86], 60: [46, 0.14, 0.78], 62: [43, 0.14, 0.80],
    },
    // Playful whistling/bell syncopated Katamari bedroom lead
    leadA: {
      0: [77, 0.18, 0.78], 2: [79, 0.14, 0.72], 4: [81, 0.24, 0.88], 7: [79, 0.16, 0.72], 10: [77, 0.20, 0.80], 12: [72, 0.28, 0.74],
      18: [74, 0.16, 0.76], 20: [77, 0.20, 0.84], 22: [81, 0.18, 0.86], 25: [79, 0.18, 0.76], 28: [77, 0.26, 0.82],
      32: [79, 0.20, 0.82], 34: [81, 0.16, 0.78], 36: [84, 0.26, 0.92], 40: [81, 0.18, 0.80], 42: [79, 0.18, 0.76], 44: [77, 0.24, 0.78],
      50: [79, 0.18, 0.82], 52: [81, 0.18, 0.86], 54: [79, 0.16, 0.76], 56: [76, 0.22, 0.82], 60: [72, 0.28, 0.74],
    },
    leadB: {
      0: [86, 0.20, 0.88], 3: [84, 0.16, 0.78], 6: [81, 0.22, 0.84], 10: [77, 0.18, 0.76], 12: [79, 0.26, 0.80],
      16: [84, 0.22, 0.86], 19: [81, 0.16, 0.76], 22: [79, 0.20, 0.82], 26: [76, 0.24, 0.76],
      32: [77, 0.18, 0.80], 34: [79, 0.16, 0.78], 36: [81, 0.18, 0.84], 38: [84, 0.22, 0.90], 42: [86, 0.26, 0.92],
      48: [84, 0.20, 0.86], 51: [81, 0.16, 0.78], 54: [79, 0.18, 0.82], 58: [81, 0.16, 0.80], 60: [79, 0.28, 0.78],
    },
  },

  // 2. Cubicle Farm Hell '97 — 118 BPM, C Major corporate elevator bossa-nova
  office: {
    id: "office",
    bpm: 118,
    swing: 0.04,
    scaleRoot: 60, // C4
    chordsA: {
      // Classic bossa comping: Cmaj7 -> Am9 -> Dm9 -> G13
      0: { notes: [48, 52, 55, 59], dur: 0.44, vel: 0.78 },
      3: { notes: [52, 55, 59, 62], dur: 0.24, vel: 0.58 },
      6: { notes: [48, 52, 55, 59], dur: 0.36, vel: 0.68 },
      10: { notes: [52, 55, 59, 64], dur: 0.26, vel: 0.60 },
      12: { notes: [48, 52, 55, 59], dur: 0.32, vel: 0.64 },
      16: { notes: [45, 52, 55, 59, 60], dur: 0.44, vel: 0.78 },
      19: { notes: [52, 55, 59, 60], dur: 0.24, vel: 0.58 },
      22: { notes: [45, 52, 55, 59], dur: 0.36, vel: 0.66 },
      26: { notes: [52, 55, 59, 64], dur: 0.26, vel: 0.60 },
      28: { notes: [45, 52, 55, 60], dur: 0.32, vel: 0.64 },
      32: { notes: [50, 53, 57, 60, 64], dur: 0.44, vel: 0.80 },
      35: { notes: [53, 57, 60, 64], dur: 0.24, vel: 0.60 },
      38: { notes: [50, 53, 57, 60], dur: 0.36, vel: 0.68 },
      42: { notes: [53, 57, 60, 64], dur: 0.26, vel: 0.62 },
      48: { notes: [43, 50, 53, 57, 59, 64], dur: 0.44, vel: 0.82 },
      51: { notes: [50, 53, 59, 64], dur: 0.24, vel: 0.62 },
      54: { notes: [43, 50, 53, 59], dur: 0.34, vel: 0.70 },
      58: { notes: [50, 53, 57, 59], dur: 0.28, vel: 0.64 },
      60: { notes: [53, 57, 59, 64], dur: 0.30, vel: 0.68 },
    },
    chordsB: {
      // Cheesy upbeat lounge turnaround: Em7 -> A7 -> Dm9 -> G13
      0: { notes: [52, 55, 59, 62], dur: 0.44, vel: 0.80 },
      3: { notes: [55, 59, 62, 64], dur: 0.24, vel: 0.60 },
      6: { notes: [52, 55, 59, 62], dur: 0.36, vel: 0.68 },
      10: { notes: [55, 59, 62, 67], dur: 0.28, vel: 0.62 },
      16: { notes: [45, 49, 52, 55, 61], dur: 0.44, vel: 0.80 },
      19: { notes: [49, 52, 55, 61], dur: 0.24, vel: 0.60 },
      22: { notes: [45, 52, 55, 61], dur: 0.36, vel: 0.68 },
      26: { notes: [49, 55, 61, 64], dur: 0.28, vel: 0.64 },
      32: { notes: [50, 53, 57, 60, 64], dur: 0.44, vel: 0.82 },
      35: { notes: [53, 57, 60, 64], dur: 0.24, vel: 0.60 },
      38: { notes: [50, 53, 57, 64], dur: 0.36, vel: 0.70 },
      42: { notes: [53, 57, 60, 64], dur: 0.28, vel: 0.64 },
      48: { notes: [43, 50, 53, 59, 64], dur: 0.42, vel: 0.84 },
      51: { notes: [50, 53, 59, 62], dur: 0.24, vel: 0.62 },
      54: { notes: [43, 50, 53, 59], dur: 0.32, vel: 0.72 },
      58: { notes: [50, 53, 59, 64], dur: 0.34, vel: 0.70 },
    },
    // Smooth walking bossa bass (classic 1 - 2& - 3 - 4& feel)
    bassA: {
      0: [48, 0.34, 0.90], 6: [48, 0.14, 0.62], 8: [43, 0.34, 0.84], 14: [47, 0.14, 0.66],
      16: [45, 0.34, 0.90], 22: [45, 0.14, 0.62], 24: [40, 0.34, 0.84], 30: [44, 0.14, 0.66],
      32: [50, 0.34, 0.90], 38: [50, 0.14, 0.62], 40: [45, 0.34, 0.84], 46: [46, 0.14, 0.66],
      48: [43, 0.34, 0.92], 54: [43, 0.14, 0.64], 56: [50, 0.30, 0.84], 62: [47, 0.14, 0.72],
    },
    bassB: {
      0: [40, 0.34, 0.90], 6: [40, 0.14, 0.62], 8: [47, 0.34, 0.84], 14: [46, 0.14, 0.68],
      16: [45, 0.34, 0.90], 22: [45, 0.14, 0.62], 24: [52, 0.34, 0.84], 30: [51, 0.14, 0.68],
      32: [50, 0.34, 0.90], 38: [50, 0.14, 0.62], 40: [45, 0.34, 0.84], 46: [44, 0.14, 0.68],
      48: [43, 0.34, 0.92], 54: [43, 0.14, 0.64], 56: [47, 0.26, 0.82], 60: [50, 0.16, 0.78], 62: [47, 0.14, 0.74],
    },
    // Quirky upbeat xylophone (A) / breezy lounge flute (B)
    leadA: {
      0: [76, 0.14, 0.84], 2: [79, 0.14, 0.80], 4: [83, 0.20, 0.90], 7: [79, 0.14, 0.76], 10: [76, 0.18, 0.82], 12: [74, 0.16, 0.76],
      16: [72, 0.18, 0.84], 19: [76, 0.14, 0.78], 22: [79, 0.20, 0.86], 26: [76, 0.16, 0.76], 28: [72, 0.20, 0.78],
      32: [74, 0.14, 0.84], 34: [77, 0.14, 0.82], 36: [81, 0.22, 0.92], 40: [79, 0.14, 0.80], 42: [77, 0.16, 0.78], 44: [74, 0.18, 0.78],
      48: [79, 0.16, 0.86], 50: [77, 0.14, 0.80], 52: [76, 0.16, 0.84], 54: [74, 0.16, 0.78], 56: [71, 0.22, 0.82], 60: [74, 0.18, 0.80],
    },
    leadB: {
      0: [83, 0.26, 0.82], 4: [79, 0.20, 0.78], 6: [83, 0.22, 0.84], 10: [86, 0.30, 0.88],
      16: [85, 0.24, 0.84], 20: [81, 0.20, 0.78], 22: [79, 0.22, 0.80], 26: [76, 0.28, 0.78],
      32: [81, 0.24, 0.86], 36: [77, 0.18, 0.80], 38: [81, 0.20, 0.84], 42: [84, 0.28, 0.90],
      48: [83, 0.22, 0.88], 52: [79, 0.18, 0.82], 54: [77, 0.18, 0.80], 58: [79, 0.26, 0.84],
    },
  },

  // 3. Dead Strip Mall '99 — 126 BPM, G Major Shibuya mall-pop / vapor-funk
  mall: {
    id: "mall",
    bpm: 126,
    swing: 0.05,
    scaleRoot: 67, // G4
    chordsA: {
      // Classic 90s J-pop / mall-funk: Cmaj7 -> D9 -> Bm7/Em7 -> Am7/D13
      0: { notes: [60, 64, 67, 71], dur: 0.22, vel: 0.88 },
      3: { notes: [60, 64, 67, 71], dur: 0.16, vel: 0.72 },
      6: { notes: [60, 64, 67, 71], dur: 0.26, vel: 0.82 },
      12: { notes: [60, 64, 67, 71], dur: 0.18, vel: 0.74 },
      16: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.88 },
      19: { notes: [62, 66, 69, 72], dur: 0.16, vel: 0.72 },
      22: { notes: [62, 66, 69, 76], dur: 0.28, vel: 0.84 },
      28: { notes: [62, 66, 69, 72], dur: 0.18, vel: 0.76 },
      32: { notes: [59, 62, 66, 69], dur: 0.24, vel: 0.88 },
      36: { notes: [59, 62, 66, 69], dur: 0.16, vel: 0.72 },
      40: { notes: [64, 67, 71, 74], dur: 0.26, vel: 0.90 },
      44: { notes: [64, 67, 71, 74], dur: 0.18, vel: 0.76 },
      48: { notes: [57, 60, 64, 67], dur: 0.24, vel: 0.88 },
      52: { notes: [57, 60, 64, 67], dur: 0.16, vel: 0.74 },
      56: { notes: [62, 66, 69, 72, 76], dur: 0.24, vel: 0.92 },
      60: { notes: [62, 66, 69, 74], dur: 0.16, vel: 0.80 },
      62: { notes: [62, 66, 69, 76], dur: 0.18, vel: 0.84 },
    },
    chordsB: {
      // Energetic chorus lift: Gmaj7 -> Em9 -> Cmaj7 -> D13
      0: { notes: [55, 59, 62, 66, 69], dur: 0.24, vel: 0.92 },
      3: { notes: [59, 62, 66, 69], dur: 0.16, vel: 0.76 },
      6: { notes: [55, 59, 62, 66], dur: 0.26, vel: 0.86 },
      12: { notes: [59, 62, 66, 71], dur: 0.18, vel: 0.80 },
      16: { notes: [64, 67, 71, 74, 78], dur: 0.24, vel: 0.92 },
      19: { notes: [64, 67, 71, 74], dur: 0.16, vel: 0.76 },
      22: { notes: [64, 67, 71, 78], dur: 0.26, vel: 0.86 },
      28: { notes: [64, 67, 71, 74], dur: 0.18, vel: 0.80 },
      32: { notes: [60, 64, 67, 71, 74], dur: 0.24, vel: 0.92 },
      35: { notes: [60, 64, 67, 71], dur: 0.16, vel: 0.78 },
      38: { notes: [60, 64, 67, 74], dur: 0.26, vel: 0.88 },
      44: { notes: [60, 64, 67, 71], dur: 0.18, vel: 0.80 },
      48: { notes: [62, 66, 69, 72, 76], dur: 0.22, vel: 0.94 },
      52: { notes: [62, 66, 69, 76], dur: 0.16, vel: 0.82 },
      56: { notes: [62, 66, 69, 74], dur: 0.18, vel: 0.88 },
      59: { notes: [62, 66, 69, 76], dur: 0.16, vel: 0.84 },
      62: { notes: [62, 66, 69, 78], dur: 0.18, vel: 0.92 },
    },
    // Pumping funky disco-pop octave bassline
    bassA: {
      0: [36, 0.14, 0.95], 2: [48, 0.12, 0.82], 4: [36, 0.14, 0.90], 6: [48, 0.12, 0.84], 8: [36, 0.14, 0.92], 10: [48, 0.12, 0.82], 12: [43, 0.14, 0.84], 14: [48, 0.12, 0.86],
      16: [38, 0.14, 0.95], 18: [50, 0.12, 0.82], 20: [38, 0.14, 0.90], 22: [50, 0.12, 0.84], 24: [38, 0.14, 0.92], 26: [50, 0.12, 0.82], 28: [45, 0.14, 0.84], 30: [50, 0.12, 0.86],
      32: [47, 0.14, 0.92], 34: [59, 0.12, 0.80], 36: [47, 0.14, 0.88], 38: [54, 0.12, 0.82], 40: [40, 0.14, 0.95], 42: [52, 0.12, 0.84], 44: [40, 0.14, 0.90], 46: [52, 0.12, 0.84],
      48: [45, 0.14, 0.92], 50: [57, 0.12, 0.82], 52: [45, 0.14, 0.88], 54: [52, 0.12, 0.80], 56: [38, 0.14, 0.96], 58: [50, 0.12, 0.86], 60: [45, 0.12, 0.84], 62: [50, 0.12, 0.88],
    },
    bassB: {
      0: [43, 0.14, 0.96], 2: [55, 0.12, 0.84], 4: [43, 0.14, 0.92], 6: [55, 0.12, 0.84], 8: [43, 0.14, 0.92], 10: [55, 0.12, 0.84], 12: [50, 0.14, 0.84], 14: [55, 0.12, 0.86],
      16: [40, 0.14, 0.96], 18: [52, 0.12, 0.84], 20: [40, 0.14, 0.92], 22: [52, 0.12, 0.84], 24: [40, 0.14, 0.92], 26: [52, 0.12, 0.84], 28: [47, 0.14, 0.84], 30: [52, 0.12, 0.86],
      32: [36, 0.14, 0.96], 34: [48, 0.12, 0.84], 36: [36, 0.14, 0.92], 38: [48, 0.12, 0.86], 40: [36, 0.14, 0.92], 42: [48, 0.12, 0.84], 44: [43, 0.14, 0.86], 46: [48, 0.12, 0.88],
      48: [38, 0.14, 0.96], 50: [50, 0.12, 0.86], 52: [38, 0.14, 0.92], 54: [50, 0.12, 0.86], 56: [45, 0.14, 0.90], 58: [50, 0.12, 0.88], 60: [48, 0.12, 0.86], 62: [50, 0.12, 0.90],
    },
    // Bright catchy 90s arcade-synth lead
    leadA: {
      0: [79, 0.14, 0.86], 2: [83, 0.14, 0.84], 4: [86, 0.22, 0.92], 7: [83, 0.14, 0.80], 10: [79, 0.16, 0.84], 12: [76, 0.18, 0.80],
      16: [78, 0.14, 0.86], 18: [81, 0.14, 0.84], 20: [86, 0.22, 0.92], 24: [83, 0.16, 0.84], 26: [81, 0.16, 0.82], 28: [78, 0.20, 0.82],
      32: [83, 0.16, 0.88], 34: [86, 0.14, 0.86], 36: [88, 0.20, 0.94], 40: [86, 0.16, 0.86], 42: [83, 0.16, 0.84], 44: [79, 0.20, 0.82],
      48: [81, 0.14, 0.86], 50: [83, 0.14, 0.86], 52: [86, 0.18, 0.90], 56: [88, 0.16, 0.92], 58: [86, 0.14, 0.86], 60: [83, 0.14, 0.84], 62: [81, 0.16, 0.84],
    },
    leadB: {
      0: [91, 0.18, 0.92], 3: [88, 0.14, 0.84], 6: [86, 0.18, 0.88], 10: [83, 0.16, 0.84], 12: [86, 0.20, 0.88],
      16: [88, 0.18, 0.92], 19: [86, 0.14, 0.84], 22: [83, 0.18, 0.88], 26: [79, 0.22, 0.84],
      32: [83, 0.14, 0.88], 34: [86, 0.14, 0.88], 36: [88, 0.16, 0.92], 38: [91, 0.20, 0.95], 42: [88, 0.18, 0.88], 44: [86, 0.18, 0.86],
      48: [88, 0.16, 0.92], 50: [86, 0.14, 0.88], 52: [83, 0.16, 0.88], 54: [81, 0.16, 0.86], 56: [86, 0.22, 0.94], 60: [83, 0.14, 0.86], 62: [86, 0.18, 0.90],
    },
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
    this._currentStep = 0;
    this._phraseToggle = 0; // 0 = A section, 1 = B section
    this._unlocked = false;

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

    // Music bus: gentle warm lowpass + ducking node + master music gain (~0.16)
    this.musicBus = ctx.createGain();
    this.musicBus.gain.value = 1.0;

    this.musicFilter = ctx.createBiquadFilter();
    this.musicFilter.type = "lowpass";
    this.musicFilter.frequency.value = 5800;
    this.musicFilter.Q.value = 0.65;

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
      return;
    }

    this._activeTrackId = resolvedId;
    this._currentStep = 0;
    this._phraseToggle = 0;
    this._nextNoteTime = this.ctx.currentTime + 0.05;

    if (this._schedulerTimer) {
      clearInterval(this._schedulerTimer);
      this._schedulerTimer = null;
    }

    if (!this._musicMuted) {
      const now = this.ctx.currentTime;
      this.musicGain.gain.cancelScheduledValues(now);
      this.musicGain.gain.setTargetAtTime(DEFAULT_MUSIC_GAIN, now, 0.08);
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
      this.musicGain.gain.cancelScheduledValues(now);
      this.musicGain.gain.setTargetAtTime(flag ? 0.0 : DEFAULT_MUSIC_GAIN, now, 0.05);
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

      this._scheduleStep(track, this._currentStep, this._phraseToggle, playTime, stepSec);

      this._nextNoteTime += stepSec;
      this._currentStep = (this._currentStep + 1) % 64;
      if (this._currentStep === 0) {
        this._phraseToggle = 1 - this._phraseToggle;
      }
      stepsScheduled++;
    }
  }

  _scheduleStep(track, step, phrase, time, stepSec) {
    const barStep = step % 16;
    const chords = phrase === 0 ? track.chordsA : track.chordsB;
    const bass = phrase === 0 ? track.bassA : track.bassB;
    const lead = phrase === 0 ? track.leadA : track.leadB;

    if (track.id === "studio") {
      // --- STUDIO '95: Lo-fi Shibuya-kei bedroom funk ---
      // Drums: bouncy boom-bap funk kit
      if (barStep === 0 || barStep === 7 || barStep === 10 || (step === 62)) {
        this._musicKick(time, barStep === 0 ? 0.85 : 0.62, 132, 46);
      }
      if (barStep === 4 || barStep === 12) {
        this._musicSnare(time, 0.56, 185, 0.11);
      } else if (barStep === 15 && phrase === 1) {
        this._musicSnare(time, 0.24, 210, 0.06); // Ghost snare
      }
      if (barStep % 2 === 0) {
        const open = barStep === 14;
        this._musicHiHat(time, open ? 0.24 : (barStep % 4 === 0 ? 0.22 : 0.14), open ? 0.14 : 0.045);
      }

      if (chords[step]) {
        const c = chords[step];
        this._musicRhodesChord(time, c.notes, c.dur, c.vel * 0.26);
      }
      if (bass[step]) {
        const [m, dur, vel] = bass[step];
        this._musicSlapBass(time, midiToHz(m), dur, vel * 0.42);
      }
      if (lead[step]) {
        const [m, dur, vel] = lead[step];
        this._musicWhistleBell(time, midiToHz(m), dur, vel * 0.25);
      }
    } else if (track.id === "office") {
      // --- OFFICE '97: Corporate elevator bossa-nova ---
      // Bossa kick pattern: 1, 2&, 3, 4&
      if (barStep === 0 || barStep === 6 || barStep === 8 || barStep === 14) {
        this._musicKick(time, barStep === 0 || barStep === 8 ? 0.68 : 0.48, 112, 48);
      }
      // Classic 3-2 bossa clave woodblock rim-click
      if (barStep === 0 || barStep === 3 || barStep === 6 || barStep === 10 || barStep === 12) {
        this._musicClave(time, barStep === 0 || barStep === 6 ? 0.30 : 0.22);
      }
      // Steady silky 16th bossa shaker
      const shakerVel = barStep % 4 === 0 ? 0.16 : (barStep % 2 === 0 ? 0.11 : 0.065);
      this._musicShaker(time, shakerVel);

      if (chords[step]) {
        const c = chords[step];
        this._musicDx7Chord(time, c.notes, c.dur, c.vel * 0.22);
      }
      if (bass[step]) {
        const [m, dur, vel] = bass[step];
        this._musicWalkingBass(time, midiToHz(m), dur, vel * 0.44);
      }
      if (lead[step]) {
        const [m, dur, vel] = lead[step];
        if (phrase === 0) {
          this._musicXylophone(time, midiToHz(m), dur, vel * 0.28);
        } else {
          this._musicLoungeFlute(time, midiToHz(m), dur, vel * 0.24);
        }
      }
    } else {
      // --- MALL '99: High-energy 90s Shibuya mall-pop / vapor-funk ---
      // Four-on-the-floor dance beat + crisp disco clap + pumping offbeat hats
      if (barStep % 4 === 0) {
        this._musicKick(time, 0.90, 150, 48);
      }
      if (barStep === 4 || barStep === 12) {
        this._musicSnare(time, 0.62, 220, 0.10);
      }
      if (barStep % 4 === 2) {
        this._musicHiHat(time, 0.26, 0.12); // Pumping off-beat open hat
      } else if (barStep % 2 === 1) {
        this._musicHiHat(time, 0.10, 0.035);
      }

      if (chords[step]) {
        const c = chords[step];
        this._musicSynthBrassChord(time, c.notes, c.dur, c.vel * 0.20);
      }
      if (bass[step]) {
        const [m, dur, vel] = bass[step];
        this._musicDiscoBass(time, midiToHz(m), dur, vel * 0.42);
      }
      if (lead[step]) {
        const [m, dur, vel] = lead[step];
        this._musicArcadeLead(time, midiToHz(m), dur, vel * 0.22);
      }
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

  _musicSlapBass(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(1450, time);
    lp.frequency.exponentialRampToValueAtTime(260, time + 0.065);
    lp.Q.value = 2.4;

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.006);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.04);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.05);
  }

  _musicWalkingBass(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "triangle";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(520, time);
    lp.frequency.exponentialRampToValueAtTime(210, time + dur);

    g.gain.setValueAtTime(0.001, time);
    g.gain.linearRampToValueAtTime(amp, time + 0.01);
    g.gain.exponentialRampToValueAtTime(0.001, time + dur + 0.03);

    osc.connect(lp).connect(g).connect(this.musicBus);
    osc.start(time);
    osc.stop(time + dur + 0.04);
  }

  _musicDiscoBass(time, hz, dur, amp) {
    const ctx = this.ctx;
    const osc = ctx.createOscillator();
    const lp = ctx.createBiquadFilter();
    const g = ctx.createGain();

    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(hz, time);

    lp.type = "lowpass";
    lp.frequency.setValueAtTime(1650, time);
    lp.frequency.exponentialRampToValueAtTime(340, time + 0.08);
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

    // Subtle playful whistle vibrato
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
   * @param {string} materialTag - "metal" | "paper" | "plastic" | "heavy"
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
    if (tier >= 4 && mat !== "metal") {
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

    if (mat === "metal") {
      // Bright metallic coin/can clink: crisp inharmonic bell partials + musical chime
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
      // Gentle carpet/furniture nudge thud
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
      // Dramatic low crash + tumbling scatter clatter!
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

      // 4-piece cascading tumbling scatter clatter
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

  /** Punchy rising turbo synth whoosh! */
  playDash() {
    if (!this.ctx || this._sfxMuted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;

    // Rising synth core + bright fifth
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

    // Rising turbo noise jet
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
    // Joyful Major-9 ascending arpeggio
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

    // Quick sparkling glissando into a lush held 90s Maj9 chord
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
      // Celebratory 90s Katamari victory brass melody!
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
      // Comical descending wah-wah corporate jingle (G4 -> Gb4 -> F4 -> E4 wobble!)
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
