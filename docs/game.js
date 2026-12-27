import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";

/**
 * Late-Stage Katamari '95 — Playable Neo-PS1 Web Build
 * Mirrors the Godot 4 Android project 1:1 using the exact same 14 .glb meshes,
 * 16 Bayer-dithered PS1 textures, cubic volume growth, one-thumb portrait controls,
 * and high-speed obstacle knock-off physics.
 */

const ROOM_HALF = 9.0;
const WALL_HEIGHT = 5.2;
const START_RADIUS = 0.24; // 48 cm
const MAX_RADIUS = 1.45;   // 290 cm
const TARGET_DIAMETER = 1.80; // 180 cm quota
const ROUND_DURATION = 90.0;
const BASE_MAX_SPEED = 5.4;
const ACCEL = 16.0;
const DECEL = 11.0;
const BUMP_KNOCKOFF_SPEED = 3.1;

const PROP_CATALOG = {
  exposure_buck: {
    name: "$0 Exposure Buck", tier: 1, model: "./assets/models/exposure_buck.glb", texture: "./assets/textures/prop_exposure_buck.png",
    itemSize: 0.24, colliderRadius: 0.13, yOffset: 0.025, growthVolume: 0.0011, emissive: 0.0,
    quips: ["Great for your portfolio!", "Landlord refused to accept exposure.", "Paid in 'valuable experience'!"],
  },
  trial_cd: {
    name: "1000-Hr Free Trial CD", tier: 1, model: "./assets/models/trial_cd.glb", texture: "./assets/textures/prop_trial_cd.png",
    itemSize: 0.26, colliderRadius: 0.13, yOffset: 0.02, growthVolume: 0.0013, emissive: 0.12,
    quips: ["Auto-renews at $49.99/mo!", "Cancel by faxing a notarized blood oath.", "Free coaster from 1996!"],
  },
  rent_bill: {
    name: "FINAL NOTICE Bill", tier: 1, model: "./assets/models/rent_bill.glb", texture: "./assets/textures/prop_final_notice_90s.png",
    itemSize: 0.34, colliderRadius: 0.17, yOffset: 0.03, growthVolume: 0.0018, emissive: 0.0,
    quips: ["$50 convenience fee for paying online!", "Added a mandatory 'sunlight surcharge'.", "If you roll it up, you don't owe it!"],
  },
  soda_can: {
    name: "Hustle Fizz Can", tier: 2, model: "./assets/models/soda_can.glb", texture: "./assets/textures/prop_soda_can_90s.png",
    itemSize: 0.46, colliderRadius: 0.16, yOffset: 0.13, growthVolume: 0.0042, emissive: 0.08,
    quips: ["400% daily recommended cortisol!", "Sleep is for people with pensions.", "Now with 20% less can, same price!"],
  },
  ramen_cup: {
    name: "3AM Instant Ramen", tier: 2, model: "./assets/models/ramen_cup.glb", texture: "./assets/textures/prop_ramen_cup.png",
    itemSize: 0.49, colliderRadius: 0.17, yOffset: 0.12, growthVolume: 0.0048, emissive: 0.0,
    quips: ["CEO calls this 'lean living'.", "Sodium level: Quarterly Earnings.", "Luxury millennial cuisine!"],
  },
  vhs_tape: {
    name: "Hustle Seminar VHS", tier: 2, model: "./assets/models/vhs_tape.glb", texture: "./assets/textures/prop_vhs_sleeve_90s.png",
    itemSize: 0.54, colliderRadius: 0.21, yOffset: 0.04, growthVolume: 0.0056, emissive: 0.0,
    quips: ["Step 1: Skip coffee. Step 2: Inherit mall.", "Be Kind, Subscribe!", "$19.99 late fee from Blockbuster."],
  },
  sneaker: {
    name: "Limited-Drop Sneaker", tier: 2, model: "./assets/models/sneaker.glb", texture: "./assets/textures/prop_sneaker_90s.png",
    itemSize: 0.58, colliderRadius: 0.22, yOffset: 0.12, growthVolume: 0.0068, emissive: 0.0,
    quips: ["Resale value: 3 months of rent.", "Left shoe sold via separate raffle.", "Made for $2, sold for $420!"],
  },
  textbook: {
    name: "$399 Textbook Ed.14", tier: 3, model: "./assets/models/textbook.glb", texture: "./assets/textures/prop_textbook_cover.png",
    itemSize: 0.80, colliderRadius: 0.28, yOffset: 0.09, growthVolume: 0.017, emissive: 0.0,
    quips: ["Buyback value: $3.50 in store credit.", "New edition swapped Chapters 2 & 3!", "One-time homework code expired."],
  },
  playdebt_console: {
    name: "PlayDebt 1 Console", tier: 3, model: "./assets/models/playdebt_console.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 0.86, colliderRadius: 0.30, yOffset: 0.08, growthVolume: 0.022, emissive: 0.0,
    quips: ["Save-game memory card sold separately!", "Please insert Disc 2 of your mortgage.", "32-bit escapism at 60 FPS!"],
  },
  pizza_box: {
    name: "Corporate Pizza Box", tier: 3, model: "./assets/models/pizza_box.glb", texture: "./assets/textures/prop_pizza_box_90s.png",
    itemSize: 0.94, colliderRadius: 0.34, yOffset: 0.06, growthVolume: 0.026, emissive: 0.0,
    quips: ["Record profits! Here's 1 cold slice.", "Cost-of-living raise replaced with cheese.", "We're a family here (unpaid overtime)."],
  },
  boombox: {
    name: "90s Ghettoblaster", tier: 3, model: "./assets/models/boombox.glb", texture: "./assets/textures/prop_console_plastic.png",
    itemSize: 1.00, colliderRadius: 0.36, yOffset: 0.21, growthVolume: 0.032, emissive: 0.0,
    quips: ["Takes 8 D-cell batteries ($64).", "Blasting royalty-free hold music!", "Skip ad to hear Track 2."],
  },
  crt_tv: {
    name: "Infomercial CRT TV", tier: 4, model: "./assets/models/crt_tv.glb", texture: "./assets/textures/prop_crt_screen_90s.png",
    itemSize: 1.26, colliderRadius: 0.48, yOffset: 0.41, growthVolume: 0.075, emissive: 0.32,
    quips: ["19 easy payments of your dignity!", "Weighs 95 lbs, radiates pure 1995.", "Order now for TWO existential crises!"],
  },
  nightstand: {
    name: "Particleboard Stand", tier: 4, model: "./assets/models/nightstand.glb", texture: "./assets/textures/prop_wood_veneer.png",
    itemSize: 1.36, colliderRadius: 0.52, yOffset: 0.46, growthVolume: 0.095, emissive: 0.0,
    quips: ["100% authentic compressed sawdust!", "Wobbles if you even look at it.", "Leftover mystery Allen wrench included."],
  },
  futon_bed: {
    name: "$2,400/mo Futon", tier: 4, model: "./assets/models/futon_bed.glb", texture: "./assets/textures/prop_futon_plaid_90s.png",
    itemSize: 1.62, colliderRadius: 0.72, yOffset: 0.40, growthVolume: 0.165, emissive: 0.0,
    quips: ["Listed as 'sun-drenched luxury studio'!", "Security deposit forfeited for existing.", "Peak real estate acquired!"],
  },
};

// Seeded deterministic PRNG (Mulberry32) so room layouts are reproducible
function createRng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Lightweight Web Audio retro PS1-era SFX synthesizer
class RetroAudio {
  constructor() {
    this.ctx = null;
  }
  unlock() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) this.ctx = new AC();
    }
    if (this.ctx && this.ctx.state === "suspended") {
      this.ctx.resume().catch(() => {});
    }
  }
  playPickup(tier) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = "square";
    const base = 390 + tier * 75 + Math.random() * 45;
    osc.frequency.setValueAtTime(base, now);
    osc.frequency.exponentialRampToValueAtTime(base * (tier >= 3 ? 1.85 : 1.55), now + 0.09);
    gain.gain.setValueAtTime(0.08, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.11);
    osc.connect(gain).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.12);
  }
  playBump(scattered) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = scattered ? "sawtooth" : "triangle";
    osc.frequency.setValueAtTime(scattered ? 190 : 140, now);
    osc.frequency.exponentialRampToValueAtTime(42, now + (scattered ? 0.22 : 0.13));
    gain.gain.setValueAtTime(scattered ? 0.14 : 0.10, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + (scattered ? 0.24 : 0.14));
    osc.connect(gain).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.25);
  }
  playArpeggio(notes) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    notes.forEach((freq, i) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = "square";
      osc.frequency.setValueAtTime(freq, now + i * 0.08);
      gain.gain.setValueAtTime(0.09, now + i * 0.08);
      gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.08 + 0.09);
      osc.connect(gain).connect(this.ctx.destination);
      osc.start(now + i * 0.08);
      osc.stop(now + i * 0.08 + 0.1);
    });
  }
}

// DOM Elements
const wrapEl = document.getElementById("game-wrap");
const threeCanvas = document.getElementById("three-canvas");
const joyCanvas = document.getElementById("joy-canvas");
const joyCtx = joyCanvas.getContext("2d");
const crtOverlay = document.getElementById("crt-overlay");
const crtBtn = document.getElementById("crt-btn");
const sizeReadout = document.getElementById("size-readout");
const quotaFill = document.getElementById("quota-bar-fill");
const itemsReadout = document.getElementById("items-readout");
const timerReadout = document.getElementById("timer-readout");
const tickerEl = document.getElementById("ticker");
const tickerTitle = document.getElementById("ticker-title");
const tickerQuip = document.getElementById("ticker-quip");
const startOverlay = document.getElementById("start-overlay");
const startBtn = document.getElementById("start-btn");
const loadingStatus = document.getElementById("loading-status");
const endOverlay = document.getElementById("end-overlay");
const endGrade = document.getElementById("end-grade");
const endStats = document.getElementById("end-stats");
const endRoast = document.getElementById("end-roast");
const retryBtn = document.getElementById("retry-btn");

const sfx = new RetroAudio();

// Three.js Setup (Neo-PS1 crisp low-res renderer)
const renderer = new THREE.WebGLRenderer({ canvas: threeCanvas, antialias: false, powerPreference: "high-performance" });
renderer.outputColorSpace = THREE.SRGBColorSpace;
let crtEnabled = true;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x1a1226);

const camera = new THREE.PerspectiveCamera(62, 9 / 16, 0.1, 75);

const ambientLight = new THREE.AmbientLight(0xf3e0cc, 1.35);
scene.add(ambientLight);

const dirLight = new THREE.DirectionalLight(0xfff0d4, 1.45);
dirLight.position.set(8, 15, 7);
scene.add(dirLight);

function resize() {
  const w = wrapEl.clientWidth;
  const h = wrapEl.clientHeight;
  const pixelScale = crtEnabled ? 0.58 : Math.min(window.devicePixelRatio || 1, 1.5);
  renderer.setPixelRatio(pixelScale);
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();

  joyCanvas.width = w;
  joyCanvas.height = h;
}
window.addEventListener("resize", resize);
resize();

crtBtn.addEventListener("click", () => {
  crtEnabled = !crtEnabled;
  crtBtn.textContent = crtEnabled ? "PS1 CRT: ON" : "PS1 CRT: OFF";
  crtOverlay.classList.toggle("off", !crtEnabled);
  resize();
});

// Asset Loaders
const texLoader = new THREE.TextureLoader();
const gltfLoader = new GLTFLoader();
const textureCache = new Map();
const materialCache = new Map();
const geometryCache = new Map();

function loadPs1Texture(url, repeatX = 1, repeatY = 1, flipY = true) {
  return new Promise((resolve, reject) => {
    texLoader.load(
      url,
      (tex) => {
        tex.colorSpace = THREE.SRGBColorSpace;
        tex.flipY = flipY;
        tex.magFilter = THREE.NearestFilter;
        tex.minFilter = THREE.NearestFilter;
        tex.generateMipmaps = false;
        tex.wrapS = THREE.RepeatWrapping;
        tex.wrapT = THREE.RepeatWrapping;
        tex.repeat.set(repeatX, repeatY);
        tex.needsUpdate = true;
        resolve(tex);
      },
      undefined,
      reject
    );
  });
}

function loadGlbGeometries(url) {
  return new Promise((resolve, reject) => {
    gltfLoader.load(
      url,
      (gltf) => {
        const meshes = [];
        gltf.scene.traverse((child) => {
          if (child.isMesh) {
            meshes.push(child.geometry);
          }
        });
        resolve(meshes);
      },
      undefined,
      reject
    );
  });
}

async function preloadAllAssets() {
  const envTexPaths = [
    ["carpet", "./assets/textures/room_carpet_90s.png", 6, 6],
    ["wallpaper", "./assets/textures/room_wallpaper_90s.png", 4, 1],
    ["core", "./assets/textures/katamari_core.png", 2, 2],
    ["poster_vhs", "./assets/textures/prop_vhs_sleeve_90s.png", 1, 1],
    ["poster_rent", "./assets/textures/prop_final_notice_90s.png", 1, 1],
    ["poster_soda", "./assets/textures/prop_soda_can_90s.png", 1, 1],
    ["poster_pizza", "./assets/textures/prop_pizza_box_90s.png", 1, 1],
  ];
  for (const [key, url, rx, ry] of envTexPaths) {
    textureCache.set(key, await loadPs1Texture(url, rx, ry, true));
  }

  const ids = Object.keys(PROP_CATALOG);
  let loaded = 0;
  await Promise.all(
    ids.map(async (id) => {
      const spec = PROP_CATALOG[id];
      const [tex, geoms] = await Promise.all([
        loadPs1Texture(spec.texture, 1, 1, false),
        loadGlbGeometries(spec.model),
      ]);
      textureCache.set(id, tex);
      const mat = new THREE.MeshLambertMaterial({
        map: tex,
        flatShading: true,
        emissive: spec.emissive > 0 ? new THREE.Color(0xffffff) : new THREE.Color(0x000000),
        emissiveMap: spec.emissive > 0 ? tex : null,
        emissiveIntensity: spec.emissive,
      });
      materialCache.set(id, mat);
      geometryCache.set(id, geoms);
      loaded++;
      loadingStatus.textContent = `Loaded ${loaded}/${ids.length} Neo-PS1 props...`;
    })
  );
}

// Build 18x18m 90s Bedroom Shell
function buildBedroomShell() {
  const floorGeo = new THREE.PlaneGeometry(ROOM_HALF * 2, ROOM_HALF * 2);
  const floorMat = new THREE.MeshLambertMaterial({ map: textureCache.get("carpet") });
  const floor = new THREE.Mesh(floorGeo, floorMat);
  floor.rotation.x = -Math.PI / 2;
  scene.add(floor);

  const wallMat = new THREE.MeshLambertMaterial({ map: textureCache.get("wallpaper") });
  const wallGeo = new THREE.PlaneGeometry(ROOM_HALF * 2, WALL_HEIGHT);
  const walls = [
    [0, WALL_HEIGHT / 2, -ROOM_HALF, 0],
    [0, WALL_HEIGHT / 2, ROOM_HALF, Math.PI],
    [-ROOM_HALF, WALL_HEIGHT / 2, 0, Math.PI / 2],
    [ROOM_HALF, WALL_HEIGHT / 2, 0, -Math.PI / 2],
  ];
  for (const [x, y, z, ry] of walls) {
    const w = new THREE.Mesh(wallGeo, wallMat);
    w.position.set(x, y, z);
    w.rotation.y = ry;
    scene.add(w);
  }

  // Satirical wall posters for crisp orientation landmarks
  const posters = [
    [-4.2, 2.5, -ROOM_HALF + 0.06, 0, "poster_vhs", 2.2, 2.6],
    [4.2, 2.5, -ROOM_HALF + 0.06, 0, "poster_rent", 2.2, 2.4],
    [-ROOM_HALF + 0.06, 2.4, 2.5, Math.PI / 2, "poster_soda", 2.4, 2.2],
    [ROOM_HALF - 0.06, 2.4, -2.5, -Math.PI / 2, "poster_pizza", 2.2, 2.2],
  ];
  for (const [x, y, z, ry, texKey, pw, ph] of posters) {
    const p = new THREE.Mesh(
      new THREE.PlaneGeometry(pw, ph),
      new THREE.MeshLambertMaterial({ map: textureCache.get(texKey) })
    );
    p.position.set(x, y, z);
    p.rotation.y = ry;
    scene.add(p);
  }
}

// Katamari Ball & Props World State
const propsGroup = new THREE.Group();
scene.add(propsGroup);

const ballRoot = new THREE.Group();
const ballVisual = new THREE.Group();
ballRoot.add(ballVisual);
scene.add(ballRoot);

let coreMesh = null;
let blobShadow = null;

function buildKatamariCore() {
  coreMesh = new THREE.Mesh(
    new THREE.SphereGeometry(START_RADIUS, 12, 8),
    new THREE.MeshLambertMaterial({ map: textureCache.get("core"), flatShading: true })
  );
  ballVisual.add(coreMesh);

  // Soft contact shadow decal on carpet
  const shGeo = new THREE.CircleGeometry(1.0, 16);
  const shMat = new THREE.MeshBasicMaterial({ color: 0x090512, transparent: true, opacity: 0.42, depthWrite: false });
  blobShadow = new THREE.Mesh(shGeo, shMat);
  blobShadow.rotation.x = -Math.PI / 2;
  blobShadow.position.y = 0.012;
  scene.add(blobShadow);
}

let worldProps = [];
let attachedProps = [];
let currentRadius = START_RADIUS;
let horizVel = new THREE.Vector3();
let bumpCooldown = 0;
let camYaw = 0;
let camPivot = new THREE.Vector3();
let camLookAhead = new THREE.Vector3();
let camShake = 0;
let timeLeft = ROUND_DURATION;
let roundActive = false;
let quotaReached = false;
let runSeed = 1995;
let tickerTimer = 0;

function showTicker(title, quip, color = "#00f2e0") {
  tickerTitle.textContent = title;
  tickerTitle.style.color = color;
  tickerQuip.textContent = quip;
  tickerEl.classList.add("show");
  tickerTimer = 2.6;
}

function updateHudSize() {
  const diam = currentRadius * 2;
  const cm = Math.round(diam * 100);
  sizeReadout.textContent = `${cm} cm`;
  sizeReadout.classList.toggle("met", diam >= TARGET_DIAMETER);
  quotaFill.style.width = `${Math.min(100, (diam / TARGET_DIAMETER) * 100)}%`;
  itemsReadout.textContent = `QUOTA: ${Math.round(TARGET_DIAMETER * 100)} cm | ITEMS: ${attachedProps.length}`;
}

function updateHudTimer() {
  const s = Math.max(0, Math.ceil(timeLeft));
  const m = Math.floor(s / 60);
  const sec = s % 60;
  timerReadout.textContent = `${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
  timerReadout.classList.toggle("urgent", timeLeft <= 15);
}

function createPropNode(id, x, z, yaw) {
  const spec = PROP_CATALOG[id];
  const node = new THREE.Group();
  const mat = materialCache.get(id);
  for (const geom of geometryCache.get(id)) {
    node.add(new THREE.Mesh(geom, mat));
  }
  node.position.set(x, spec.yOffset, z);
  node.rotation.y = yaw;
  propsGroup.add(node);

  return {
    id,
    spec,
    node,
    attached: false,
    popCooldown: 0,
    flying: false,
    flyVel: new THREE.Vector3(),
    flySpin: new THREE.Vector3(),
    popScaleAnim: 0,
  };
}

function populateBedroom(seed) {
  // Clean previous run
  while (propsGroup.children.length > 0) propsGroup.remove(propsGroup.children[0]);
  while (ballVisual.children.length > 1) ballVisual.remove(ballVisual.children[ballVisual.children.length - 1]);
  worldProps = [];
  attachedProps = [];

  const rng = createRng(seed);
  const occupied = [];
  const isClear = (x, z, r) => {
    for (const o of occupied) {
      const dx = x - o.x;
      const dz = z - o.z;
      const md = r + o.r;
      if (dx * dx + dz * dz < md * md) return false;
    }
    return true;
  };

  // 1. Starter Donut Ring around spawn
  const starters = ["exposure_buck", "trial_cd", "rent_bill"];
  for (let i = 0; i < 18; i++) {
    const ang = (i / 18) * Math.PI * 2 + (rng() - 0.5) * 0.24;
    const dist = 1.15 + rng() * 1.6;
    const x = Math.cos(ang) * dist;
    const z = Math.sin(ang) * dist;
    const id = starters[i % 3];
    const p = createPropNode(id, x, z, rng() * Math.PI * 2);
    worldProps.push(p);
    occupied.push({ x, z, r: p.spec.colliderRadius + 0.12 });
  }

  // 2. Tier 4 Hero Furniture Anchors
  const heroes = [
    ["futon_bed", 0.0, -7.1, 0.0],
    ["futon_bed", -7.0, 0.8, Math.PI * 0.5],
    ["crt_tv", 5.4, -6.2, -0.45],
    ["crt_tv", -5.8, -5.8, 0.55],
    ["crt_tv", 6.5, 4.6, -2.4],
    ["nightstand", -3.2, -7.2, 0.0],
    ["nightstand", 3.1, -7.2, 0.0],
    ["nightstand", 7.2, -1.6, -Math.PI * 0.5],
    ["nightstand", -6.5, 6.4, 0.4],
  ];
  for (const [id, x, z, yaw] of heroes) {
    const p = createPropNode(id, x, z, yaw);
    worldProps.push(p);
    occupied.push({ x, z, r: p.spec.colliderRadius + 0.35 });
  }

  // 3. Tiered Bedroom Clutter Quotas
  const quotas = [
    ["exposure_buck", 12, 2.2, 7.8],
    ["trial_cd", 11, 2.2, 7.8],
    ["rent_bill", 10, 2.4, 7.8],
    ["soda_can", 10, 2.6, 7.6],
    ["ramen_cup", 8, 2.8, 7.6],
    ["vhs_tape", 9, 2.8, 7.8],
    ["sneaker", 7, 3.0, 7.8],
    ["textbook", 6, 3.4, 7.6],
    ["playdebt_console", 5, 3.6, 7.5],
    ["pizza_box", 6, 3.2, 7.6],
    ["boombox", 4, 4.0, 7.5],
  ];

  for (const [id, count, minR, maxR] of quotas) {
    const rad = PROP_CATALOG[id].colliderRadius;
    for (let k = 0; k < count; k++) {
      let placed = false;
      for (let attempt = 0; attempt < 28; attempt++) {
        const px = (rng() * 2 - 1) * maxR;
        const pz = (rng() * 2 - 1) * maxR;
        if (Math.hypot(px, pz) < minR) continue;
        if (isClear(px, pz, rad + 0.14)) {
          worldProps.push(createPropNode(id, px, pz, rng() * Math.PI * 2));
          occupied.push({ x: px, z: pz, r: rad + 0.14 });
          placed = true;
          break;
        }
      }
      if (!placed) {
        let px = (rng() * 2 - 1) * 7.4;
        let pz = (rng() * 2 - 1) * 7.4;
        if (Math.hypot(px, pz) < 1.5) { px = 3.5; pz = 3.5; }
        worldProps.push(createPropNode(id, px, pz, rng() * Math.PI * 2));
      }
    }
  }
}

function resetRun() {
  currentRadius = START_RADIUS;
  horizVel.set(0, 0, 0);
  bumpCooldown = 0;
  camYaw = 0;
  camPivot.set(0, currentRadius, 0);
  camLookAhead.set(0, 0, 0);
  camShake = 0;
  ballRoot.position.set(0, currentRadius, 0);
  ballVisual.quaternion.identity();
  populateBedroom(runSeed);
  timeLeft = ROUND_DURATION;
  quotaReached = false;
  updateHudSize();
  updateHudTimer();
}

// Floating One-Thumb Joystick + Keyboard WASD
const joy = { active: false, pointerId: -1, ox: 0, oy: 0, dx: 0, dy: 0, outX: 0, outY: 0, maxR: 78 };
const keys = new Set();

window.addEventListener("keydown", (e) => {
  keys.add(e.code);
  if (e.code === "KeyR" && !roundActive && endOverlay.classList.contains("hidden") === false) {
    endOverlay.classList.add("hidden");
    runSeed++;
    resetRun();
    startRound();
  }
});
window.addEventListener("keyup", (e) => keys.delete(e.code));

threeCanvas.addEventListener("pointerdown", (e) => {
  if (!roundActive || joy.active) return;
  const rect = wrapEl.getBoundingClientRect();
  const lx = e.clientX - rect.left;
  const ly = e.clientY - rect.top;
  if (ly < rect.height * 0.17) return;
  joy.active = true;
  joy.pointerId = e.pointerId;
  joy.ox = lx;
  joy.oy = ly;
  joy.dx = 0;
  joy.dy = 0;
  joy.outX = 0;
  joy.outY = 0;
  threeCanvas.setPointerCapture(e.pointerId);
});

threeCanvas.addEventListener("pointermove", (e) => {
  if (!joy.active || e.pointerId !== joy.pointerId) return;
  const rect = wrapEl.getBoundingClientRect();
  let dx = e.clientX - rect.left - joy.ox;
  let dy = e.clientY - rect.top - joy.oy;
  const dist = Math.hypot(dx, dy);
  if (dist > joy.maxR) {
    dx = (dx / dist) * joy.maxR;
    dy = (dy / dist) * joy.maxR;
  }
  joy.dx = dx;
  joy.dy = dy;
  const norm = Math.min(1, dist / joy.maxR);
  if (norm < 0.1) {
    joy.outX = 0;
    joy.outY = 0;
  } else {
    const scaled = (norm - 0.1) / 0.9;
    joy.outX = (dx / (dist || 1)) * scaled;
    joy.outY = (dy / (dist || 1)) * scaled;
  }
});

function releaseJoy(e) {
  if (!joy.active || (e && e.pointerId !== joy.pointerId)) return;
  joy.active = false;
  joy.pointerId = -1;
  joy.dx = 0;
  joy.dy = 0;
  joy.outX = 0;
  joy.outY = 0;
}
threeCanvas.addEventListener("pointerup", releaseJoy);
threeCanvas.addEventListener("pointercancel", releaseJoy);

function drawJoystick() {
  joyCtx.clearRect(0, 0, joyCanvas.width, joyCanvas.height);
  if (!roundActive) return;
  if (!joy.active) {
    const hx = joyCanvas.width * 0.5;
    const hy = joyCanvas.height * 0.83;
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 44, 0, Math.PI * 2);
    joyCtx.strokeStyle = "rgba(255,255,255,0.18)";
    joyCtx.lineWidth = 3;
    joyCtx.stroke();
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 11, 0, Math.PI * 2);
    joyCtx.fillStyle = "rgba(255,255,255,0.22)";
    joyCtx.fill();
    return;
  }
  joyCtx.beginPath();
  joyCtx.arc(joy.ox, joy.oy, joy.maxR, 0, Math.PI * 2);
  joyCtx.fillStyle = "rgba(12, 8, 28, 0.34)";
  joyCtx.fill();
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.9)";
  joyCtx.lineWidth = 3.5;
  joyCtx.stroke();

  joyCtx.beginPath();
  joyCtx.arc(joy.ox, joy.oy, joy.maxR * 0.52, 0, Math.PI * 2);
  joyCtx.strokeStyle = "rgba(0, 235, 216, 0.5)";
  joyCtx.lineWidth = 2;
  joyCtx.stroke();

  const kx = joy.ox + joy.dx;
  const ky = joy.oy + joy.dy;
  joyCtx.beginPath();
  joyCtx.moveTo(joy.ox, joy.oy);
  joyCtx.lineTo(kx, ky);
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.9)";
  joyCtx.lineWidth = 3.5;
  joyCtx.stroke();

  joyCtx.beginPath();
  joyCtx.arc(kx, ky, 26, 0, Math.PI * 2);
  joyCtx.fillStyle = "rgba(255, 56, 143, 0.92)";
  joyCtx.fill();
  joyCtx.strokeStyle = "#ffffff";
  joyCtx.lineWidth = 2.5;
  joyCtx.stroke();
}

function getSteerInput() {
  if (!roundActive) return { x: 0, y: 0 };
  if (joy.active && (Math.abs(joy.outX) > 0.01 || Math.abs(joy.outY) > 0.01)) {
    return { x: joy.outX, y: joy.outY };
  }
  let x = 0, y = 0;
  if (keys.has("KeyA") || keys.has("ArrowLeft")) x -= 1;
  if (keys.has("KeyD") || keys.has("ArrowRight")) x += 1;
  if (keys.has("KeyW") || keys.has("ArrowUp")) y -= 1;
  if (keys.has("KeyS") || keys.has("ArrowDown")) y += 1;
  const len = Math.hypot(x, y);
  return len > 1 ? { x: x / len, y: y / len } : { x, y };
}

function absorbProp(p) {
  p.attached = true;
  p.flying = false;
  ballVisual.attach(p.node);

  // Pull cleanly onto Katamari shell surface
  const dir = p.node.position.clone();
  if (dir.lengthSq() < 0.001) {
    dir.set(Math.random() - 0.5, 0.5, Math.random() - 0.5);
  }
  dir.normalize();
  const embed = Math.max(currentRadius * 0.86, currentRadius - p.spec.colliderRadius * 0.25);
  p.node.position.copy(dir.multiplyScalar(embed));
  p.popScaleAnim = 1.0;

  attachedProps.push(p);
  const vol = Math.pow(currentRadius, 3) + p.spec.growthVolume;
  currentRadius = Math.min(MAX_RADIUS, Math.cbrt(vol));
  ballRoot.position.y = currentRadius;

  if (navigator.vibrate) navigator.vibrate(14);
  sfx.playPickup(p.spec.tier);
  if (p.spec.tier >= 4) camShake = Math.min(1, camShake + 0.32);

  const quip = p.spec.quips[Math.floor(Math.random() * p.spec.quips.length)];
  showTicker(`+ ${p.spec.name}`, quip, "#00f2e0");
  updateHudSize();

  if (!quotaReached && currentRadius * 2 >= TARGET_DIAMETER) {
    quotaReached = true;
    sfx.playArpeggio([523.25, 659.25, 783.99, 1046.5]);
    camShake = Math.min(1, camShake + 0.35);
    showTicker("QUOTA CRUSHED! (180 cm)", "Keep rolling for an S-Rank Synergy Bonus!", "#52ff8f");
  }
}

function handleHardBump(nx, nz, impactSpeed) {
  bumpCooldown = 0.42;
  const maxSpd = BASE_MAX_SPEED * (0.88 + currentRadius * 0.72);
  const bounceSpd = Math.min(6.2, Math.max(2.2, impactSpeed * 0.72));
  horizVel.set(nx * bounceSpd, 0, nz * bounceSpd);

  const strength = Math.min(1, Math.max(0.25, impactSpeed / maxSpd));
  camShake = Math.min(1, camShake + strength * 0.42);

  if (impactSpeed >= BUMP_KNOCKOFF_SPEED && attachedProps.length > 0) {
    const dropCount = impactSpeed >= BUMP_KNOCKOFF_SPEED * 1.35 && attachedProps.length >= 2 ? 2 : 1;
    let popped = 0;
    for (let i = 0; i < dropCount && attachedProps.length > 0; i++) {
      const loose = attachedProps.pop();
      loose.attached = false;
      loose.popCooldown = 1.45;
      propsGroup.attach(loose.node);

      const ex = nx + (Math.random() - 0.5) * 1.2;
      const ez = nz + (Math.random() - 0.5) * 1.2;
      const elen = Math.hypot(ex, ez) || 1;
      const ux = ex / elen;
      const uz = ez / elen;
      loose.node.position.set(
        ballRoot.position.x + ux * currentRadius * 0.9,
        ballRoot.position.y + 0.15,
        ballRoot.position.z + uz * currentRadius * 0.9
      );
      loose.flying = true;
      const hSpd = 3.2 + Math.random() * 2.0;
      loose.flyVel.set(ux * hSpd, 3.6 + Math.random() * 1.8, uz * hSpd);
      loose.flySpin.set((Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10);

      const vol = Math.max(Math.pow(START_RADIUS, 3), Math.pow(currentRadius, 3) - loose.spec.growthVolume * 0.85);
      currentRadius = Math.cbrt(vol);
      popped++;
    }
    ballRoot.position.y = currentRadius;
    if (navigator.vibrate) navigator.vibrate(45);
    sfx.playBump(true);
    camShake = Math.min(1, camShake + 0.45);
    const plural = popped > 1 ? "ITEMS" : "ITEM";
    showTicker(`OUCH! -${popped} ${plural} KNOCKED LOOSE!`, "Too big for your paycheck—grow bigger first!", "#ff4769");
    updateHudSize();
  } else {
    if (navigator.vibrate) navigator.vibrate(20);
    sfx.playBump(false);
  }
}

function finishRound() {
  roundActive = false;
  releaseJoy();
  const diam = currentRadius * 2;
  const cm = Math.round(diam * 100);
  const won = diam >= TARGET_DIAMETER;

  let grade = "F - EVICTED";
  let roast = "Landlord kept your deposit AND billed you for breathing.";
  if (diam >= 2.25) {
    grade = "S - SYNERGY OVERLORD";
    roast = "You liquidated the entire apartment! Management rewards you with 1 cold slice of pizza.";
  } else if (diam >= TARGET_DIAMETER) {
    grade = "A - QUOTA CRUSHER";
    roast = "Rent is paid! (Next month's rent has been adjusted +40% for inflation.)";
  } else if (diam >= 1.25) {
    grade = "B - UNPAID INTERN";
    roast = "Solid hustle, zero equity. Almost big enough to roll up that futon!";
  }

  endGrade.textContent = grade;
  endStats.textContent = `FINAL SIZE: ${cm} cm | CLUTTER ROLLED: ${attachedProps.length}`;
  endRoast.textContent = roast;
  endOverlay.classList.remove("hidden");
  sfx.playArpeggio(won ? [523.25, 659.25, 783.99, 1046.5] : [392, 349.23, 311.13, 261.63]);
}

function startRound() {
  sfx.unlock();
  roundActive = true;
  showTicker("SHIFT STARTED!", "Roll up tiny 90s junk first to grow!", "#ffeb40");
}

startBtn.addEventListener("click", () => {
  startOverlay.classList.add("hidden");
  startRound();
});

retryBtn.addEventListener("click", () => {
  endOverlay.classList.add("hidden");
  runSeed++;
  resetRun();
  startRound();
});

// Main 60 FPS Simulation Loop
const _up = new THREE.Vector3(0, 1, 0);
const _rollAxis = new THREE.Vector3();
const _rollQuat = new THREE.Quaternion();
const _targetVel = new THREE.Vector3();
const _desiredCamPos = new THREE.Vector3();
const _lookTarget = new THREE.Vector3();

let lastTime = performance.now();

function animate(now) {
  requestAnimationFrame(animate);
  const dt = Math.min(0.05, (now - lastTime) / 1000);
  lastTime = now;

  if (tickerTimer > 0) {
    tickerTimer -= dt;
    if (tickerTimer <= 0) tickerEl.classList.remove("show");
  }
  if (bumpCooldown > 0) bumpCooldown = Math.max(0, bumpCooldown - dt);

  if (roundActive) {
    timeLeft -= dt;
    updateHudTimer();
    if (timeLeft <= 0) {
      finishRound();
    }
  }

  // 1. Steering & velocity
  const steer = getSteerInput();
  const mag = Math.hypot(steer.x, steer.y);
  const maxSpd = BASE_MAX_SPEED * (0.88 + currentRadius * 0.72);
  if (mag > 0.02) {
    const fwdX = -Math.sin(camYaw);
    const fwdZ = -Math.cos(camYaw);
    const rgtX = Math.cos(camYaw);
    const rgtZ = -Math.sin(camYaw);
    const dirX = rgtX * steer.x - fwdX * steer.y;
    const dirZ = rgtZ * steer.x - fwdZ * steer.y;
    const dLen = Math.hypot(dirX, dirZ) || 1;
    _targetVel.set((dirX / dLen) * maxSpd * mag, 0, (dirZ / dLen) * maxSpd * mag);
  } else {
    _targetVel.set(0, 0, 0);
  }

  const rate = _targetVel.lengthSq() > 0.01 ? ACCEL : DECEL;
  const dv = _targetVel.clone().sub(horizVel);
  const dvLen = dv.length();
  if (dvLen <= rate * dt) horizVel.copy(_targetVel);
  else horizVel.addScaledVector(dv, (rate * dt) / dvLen);

  // 2. Move Katamari & clamp to 18x18m bedroom walls
  const preX = ballRoot.position.x;
  const preZ = ballRoot.position.z;
  const preSpeed = horizVel.length();
  ballRoot.position.x += horizVel.x * dt;
  ballRoot.position.z += horizVel.z * dt;
  ballRoot.position.y = currentRadius;

  const limit = ROOM_HALF - currentRadius - 0.08;
  if (ballRoot.position.x < -limit) {
    ballRoot.position.x = -limit;
    if (horizVel.x < -1.4 && bumpCooldown <= 0) handleHardBump(1, 0, Math.abs(horizVel.x));
    else horizVel.x = Math.max(0, horizVel.x);
  } else if (ballRoot.position.x > limit) {
    ballRoot.position.x = limit;
    if (horizVel.x > 1.4 && bumpCooldown <= 0) handleHardBump(-1, 0, Math.abs(horizVel.x));
    else horizVel.x = Math.min(0, horizVel.x);
  }
  if (ballRoot.position.z < -limit) {
    ballRoot.position.z = -limit;
    if (horizVel.z < -1.4 && bumpCooldown <= 0) handleHardBump(0, 1, Math.abs(horizVel.z));
    else horizVel.z = Math.max(0, horizVel.z);
  } else if (ballRoot.position.z > limit) {
    ballRoot.position.z = limit;
    if (horizVel.z > 1.4 && bumpCooldown <= 0) handleHardBump(0, -1, Math.abs(horizVel.z));
    else horizVel.z = Math.min(0, horizVel.z);
  }

  // 3. Props update, pickup sweep & oversized obstacle bounce
  const diam = currentRadius * 2;
  for (const p of worldProps) {
    if (p.popCooldown > 0) p.popCooldown = Math.max(0, p.popCooldown - dt);

    if (p.popScaleAnim > 0) {
      p.popScaleAnim = Math.max(0, p.popScaleAnim - dt * 6.0);
      const s = 1.0 + Math.sin(p.popScaleAnim * Math.PI) * 0.28;
      p.node.scale.setScalar(s);
    }

    if (p.flying) {
      p.flyVel.y -= 16.0 * dt;
      p.node.position.addScaledVector(p.flyVel, dt);
      p.node.rotation.x += p.flySpin.x * dt;
      p.node.rotation.y += p.flySpin.y * dt;
      p.node.rotation.z += p.flySpin.z * dt;
      p.node.position.x = Math.max(-8.2, Math.min(8.2, p.node.position.x));
      p.node.position.z = Math.max(-8.2, Math.min(8.2, p.node.position.z));
      if (p.node.position.y <= p.spec.yOffset) {
        p.node.position.y = p.spec.yOffset;
        if (Math.abs(p.flyVel.y) > 1.8) {
          p.flyVel.y = -p.flyVel.y * 0.35;
          p.flyVel.x *= 0.65;
          p.flyVel.z *= 0.65;
        } else {
          p.flying = false;
        }
      }
      continue;
    }

    if (p.attached || !roundActive) continue;

    const dx = ballRoot.position.x - p.node.position.x;
    const dz = ballRoot.position.z - p.node.position.z;
    const distSq = dx * dx + dz * dz;
    const reach = currentRadius + p.spec.colliderRadius * 0.85;
    if (distSq <= reach * reach) {
      const canEat = p.popCooldown <= 0 && p.spec.itemSize <= diam * 0.88;
      if (canEat) {
        absorbProp(p);
      } else if (p.popCooldown <= 0) {
        // Solid push-out + bounce
        const dist = Math.sqrt(distSq) || 0.001;
        const nx = dx / dist;
        const nz = dz / dist;
        const push = reach - dist + 0.02;
        ballRoot.position.x += nx * push;
        ballRoot.position.z += nz * push;
        if (bumpCooldown <= 0) {
          handleHardBump(nx, nz, Math.max(preSpeed, horizVel.length()));
        }
      }
    }
  }

  // 4. Accurate ball rolling visual rotation + blob shadow
  const mx = ballRoot.position.x - preX;
  const mz = ballRoot.position.z - preZ;
  const movedDist = Math.hypot(mx, mz);
  if (movedDist > 0.0004 && currentRadius > 0.05) {
    _rollAxis.set(mx / movedDist, 0, mz / movedDist).cross(_up).negate().normalize();
    _rollQuat.setFromAxisAngle(_rollAxis, movedDist / currentRadius);
    ballVisual.quaternion.premultiply(_rollQuat);
  }
  if (blobShadow) {
    blobShadow.position.x = ballRoot.position.x;
    blobShadow.position.z = ballRoot.position.z;
    blobShadow.scale.setScalar(currentRadius * 1.15);
  }

  // 5. Dynamic Portrait Zoom-Out Follow Camera
  if (Math.abs(steer.x) > 0.25 && steer.y < 0.65) {
    camYaw -= steer.x * 1.65 * dt;
  }
  camLookAhead.lerp(horizVel.clone().multiplyScalar(0.18), Math.min(1, 4.5 * dt));
  camPivot.lerp(ballRoot.position.clone().add(camLookAhead), Math.min(1, 8.5 * dt));

  const dist = 2.65 + currentRadius * 4.6;
  const height = 2.05 + currentRadius * 3.1;
  let sx = 0, sy = 0;
  if (camShake > 0.001) {
    const amt = camShake * camShake * 0.22;
    sx = (Math.random() * 2 - 1) * amt;
    sy = (Math.random() * 2 - 1) * amt;
    camShake = Math.max(0, camShake - dt * 2.4);
  }

  _desiredCamPos.set(
    camPivot.x + Math.sin(camYaw) * dist + sx,
    camPivot.y + height + sy,
    camPivot.z + Math.cos(camYaw) * dist
  );
  camera.position.lerp(_desiredCamPos, Math.min(1, 7.5 * dt));
  _lookTarget.set(camPivot.x, camPivot.y + currentRadius * 0.35, camPivot.z);
  camera.lookAt(_lookTarget);

  renderer.render(scene, camera);
  drawJoystick();
}

// Boot Sequence
preloadAllAssets()
  .then(() => {
    buildBedroomShell();
    buildKatamariCore();
    resetRun();
    loadingStatus.textContent = "Ready! 115 props loaded (336 KB total)";
    startBtn.textContent = "CLOCK IN (START)";
    startBtn.disabled = false;
    requestAnimationFrame(animate);
  })
  .catch((err) => {
    console.error(err);
    loadingStatus.textContent = "Asset load error: " + err.message;
  });
