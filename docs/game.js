import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { PROP_CATALOG, FURNITURE_CATALOG, CLIMB_CATALOG, MAPS } from "./maps.js";
import { StudioAudio, inferMaterialTag } from "./audio.js";

/**
 * Late-Stage Katamari '95 — Sprint 6 Scale Honesty, Crisp Driving & Distinct Stages Build
 * - Unified PICKUP_RATIO = 1.02 (zero hidden 0.88 visual-size lies) + generous sphere/tabletop/shelf pickup.
 * - Snappy, joyful weighted Katamari momentum physics (~1.2–1.5s build-up, pow(mag, 1.20) analog curve).
 * - True Over-and-Under Furniture Physics + underHost Bump-Flush when too big to fit underneath.
 * - Distinct per-map lighting/sky/floor textures & 1990s Mall Escalators, 2F Balconies, Planters & Neon Storefronts.
 */

const MAX_RADIUS = 1.65; // 330 cm max diameter
const PICKUP_RATIO = 1.02; // Visual honesty: anything visually <= your Katamari rolls up cleanly!
const BASE_MAX_SPEED = 4.88;
const BASE_ACCEL = 3.10; // Tactile ~1.6–2.2s weighted Katamari momentum build-up, scaling with mass
const MASS_ACCEL_DROP = 0.78;
const DECEL = 1.90; // Balanced rolling coast when releasing the stick
const BRAKE_DECEL = 5.90; // Crisp counter-steer braking when pulling opposite travel direction
const GRAVITY = 18.0;
const BRUSH_IMPACT_MAX = 2.2;
const SLAM_IMPACT_FLOOR = 5.1; // Dynamic slam threshold = Math.max(5.1, getMaxSpeed() * 1.08)
const HITSTOP_DURATION = 0.045;
const DASH_COOLDOWN = 3.4;
const DASH_ACTIVE_DURATION = 0.38;
const MANUAL_CAM_TURN_SPEED = 2.15; // rad/s for Q/E, J/L & ⟲/⟳ buttons
const AUTO_FOLLOW_YAW_RATE = 0.55; // Gentle passive follow, paused 1.2s after manual turn
const MANUAL_CAM_PAUSE = 1.2;

// Dynamic Furniture Bump-to-Shake & Under-Flush configuration
const SHAKE_IMPACT_MIN = 1.30;
const SHAKE_COOLDOWN_SEC = 1.05;
const SHAKE_ANIM_DURATION = 0.26;
const SHAKABLE_FURNITURE = new Set([
  "study_desk",
  "bookshelf",
  "kitchen_counter",
  "kitchen_island",
  "display_pyramid",
  "dining_table",
  "tv_stand",
  "coffee_table",
  "file_cabinet",
  "vhs_shelf",
  "loft_bed",
  "conference_table",
  "mall_arch_kiosk",
  "drafting_table",
  "mall_balcony",
  "mall_planter",
]);

const FURN_SHORT_LABELS = {
  study_desk: "Study Desk",
  bookshelf: "Bookshelf",
  kitchen_counter: "Kitchen Counter",
  kitchen_island: "Kitchen Island",
  display_pyramid: "Display Pyramid",
  dining_table: "Table",
  tv_stand: "TV Stand",
  coffee_table: "Coffee Table",
  file_cabinet: "File Cabinet",
  vhs_shelf: "VHS Rack",
  loft_bed: "Loft Bed",
  conference_table: "Boardroom Table",
  mall_arch_kiosk: "Mall Kiosk",
  drafting_table: "Worktable",
  mall_balcony: "2F Mall Balcony",
  mall_planter: "Mall Planter",
  storefront_arch: "Storefront Arch",
};

// 3 Camera POV presets tuned for the tiny 12–14 cm starting Katamari!
const CAM_MODES = [
  { label: "LOW", fov: 54, baseDist: 0.56, distPerR: 4.15, baseH: 0.25, hPerR: 2.05, lookYMult: 1.05 },
  { label: "MID", fov: 58, baseDist: 1.05, distPerR: 4.45, baseH: 0.78, hPerR: 2.50, lookYMult: 0.60 },
  { label: "HIGH", fov: 62, baseDist: 1.85, distPerR: 4.85, baseH: 1.65, hPerR: 3.05, lookYMult: 0.25 },
];

function createRng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// DOM Refs
const wrapEl = document.getElementById("game-wrap");
const threeCanvas = document.getElementById("three-canvas");
const joyCanvas = document.getElementById("joy-canvas");
const joyCtx = joyCanvas.getContext("2d");
const crtOverlay = document.getElementById("crt-overlay");
const crtBtn = document.getElementById("crt-btn");
const camBtn = document.getElementById("cam-btn");
const musicBtn = document.getElementById("music-btn");
const sfxBtn = document.getElementById("sfx-btn");
const sizeDial = document.getElementById("size-dial");
const quotaRingFill = document.getElementById("quota-ring-fill");
const sizeReadout = document.getElementById("size-readout");
const quotaTargetReadout = document.getElementById("quota-target-readout");
const itemsReadout = document.getElementById("items-readout");
const timerDial = document.getElementById("timer-dial");
const timerRingFill = document.getElementById("timer-ring-fill");
const timerReadout = document.getElementById("timer-readout");
const compassArrow = document.getElementById("compass-arrow");
const compassText = document.getElementById("compass-text");
const compassDist = document.getElementById("compass-dist");
const elevationBadge = document.getElementById("elevation-badge");
const speedRingFill = document.getElementById("speed-ring-fill");
const speedLabel = document.getElementById("speed-label");
const dashBtn = document.getElementById("dash-btn");
const dashRingFill = document.getElementById("dash-ring-fill");
const dashText = document.getElementById("dash-text");
const camLeftBtn = document.getElementById("cam-left-btn");
const camRightBtn = document.getElementById("cam-right-btn");
const tickerEl = document.getElementById("ticker");
const tickerTitle = document.getElementById("ticker-title");
const tickerQuip = document.getElementById("ticker-quip");
const startOverlay = document.getElementById("start-overlay");
const startBtn = document.getElementById("start-btn");
const loadingStatus = document.getElementById("loading-status");
const mapPickerEl = document.getElementById("map-picker");
const mapBriefEl = document.getElementById("map-brief");
const endOverlay = document.getElementById("end-overlay");
const endMapTitle = document.getElementById("end-map-title");
const endGrade = document.getElementById("end-grade");
const endStats = document.getElementById("end-stats");
const endRoast = document.getElementById("end-roast");
const retryBtn = document.getElementById("retry-btn");
const nextMapBtn = document.getElementById("next-map-btn");

function setSvgProgress(el, ratio) {
  if (!el) return;
  const clamped = Math.max(0, Math.min(1, ratio));
  el.style.strokeDashoffset = ((1 - clamped) * 100).toFixed(2);
}

const sfx = new StudioAudio();

function syncMusicBtn() {
  if (!musicBtn) return;
  const muted = sfx.isMusicMuted();
  musicBtn.textContent = muted ? "🔇" : "🎵";
  musicBtn.classList.toggle("muted", muted);
  musicBtn.setAttribute("aria-pressed", String(muted));
}
if (musicBtn) {
  musicBtn.addEventListener("click", () => {
    sfx.unlock();
    sfx.toggleMusicMuted();
    syncMusicBtn();
  });
  syncMusicBtn();
}

function syncSfxBtn() {
  if (!sfxBtn) return;
  const muted = typeof sfx.isSfxMuted === "function" ? sfx.isSfxMuted() : false;
  sfxBtn.textContent = muted ? "🔈" : "🔊";
  sfxBtn.classList.toggle("muted", muted);
  sfxBtn.setAttribute("aria-pressed", String(muted));
}
if (sfxBtn) {
  sfxBtn.addEventListener("click", () => {
    sfx.unlock();
    if (typeof sfx.toggleSfxMuted === "function") {
      sfx.toggleSfxMuted();
    } else if (typeof sfx.setSfxMuted === "function") {
      sfx.setSfxMuted(!sfx.isSfxMuted());
    }
    syncSfxBtn();
  });
  syncSfxBtn();
}

// Renderer with crisp Neo-PS1 sharpness
const renderer = new THREE.WebGLRenderer({ canvas: threeCanvas, antialias: false, powerPreference: "high-performance" });
renderer.outputColorSpace = THREE.SRGBColorSpace;
let crtEnabled = true;
let camModeIdx = 0; // Default: LOW dramatic Katamari POV

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(CAM_MODES[0].fov, 9 / 16, 0.03, 125);

// Balanced 3-point-style Hemisphere + Warm Sun lighting for strong 3D face separation
const hemiLight = new THREE.HemisphereLight(0xfff8ee, 0x3b445e, 1.08);
scene.add(hemiLight);

const dirLight = new THREE.DirectionalLight(0xfff1dc, 1.38);
dirLight.position.set(10, 18, 9);
scene.add(dirLight);

function resize() {
  const w = wrapEl.clientWidth;
  const h = wrapEl.clientHeight;
  const pixelScale = crtEnabled ? 0.95 : Math.min(window.devicePixelRatio || 1, 1.75);
  renderer.setPixelRatio(pixelScale);
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.fov = CAM_MODES[camModeIdx].fov;
  camera.updateProjectionMatrix();
  joyCanvas.width = w;
  joyCanvas.height = h;
}
window.addEventListener("resize", resize);
resize();

crtBtn.addEventListener("click", () => {
  crtEnabled = !crtEnabled;
  crtBtn.textContent = crtEnabled ? "CRT: ON" : "CRT: OFF";
  crtOverlay.classList.toggle("off", !crtEnabled);
  resize();
});

camBtn.addEventListener("click", () => {
  camModeIdx = (camModeIdx + 1) % CAM_MODES.length;
  const m = CAM_MODES[camModeIdx];
  camBtn.textContent = `CAM: ${m.label}`;
  currentFov = m.fov;
  camera.fov = m.fov;
  camera.updateProjectionMatrix();
});

// Asset Caches
const texLoader = new THREE.TextureLoader();
const gltfLoader = new GLTFLoader();
const textureCache = new Map();
const materialCache = new Map();
const geometryCache = new Map();
const furnitureMatCache = new Map();
const furnitureGeomCache = new Map();
const climbMatCache = new Map();
const climbGeomCache = new Map();
const hazardMatCache = new Map();
const hazardGeomCache = new Map();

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
        gltf.scene.traverse((c) => { if (c.isMesh) meshes.push(c.geometry); });
        resolve(meshes);
      },
      undefined,
      reject
    );
  });
}

async function preloadAllAssets() {
  const envTexPaths = [
    ["carpet", "./assets/textures/room_carpet_90s.png", 7, 7],
    ["wallpaper", "./assets/textures/room_wallpaper_90s.png", 5, 1],
    ["kitchen_floor", "./assets/textures/floor_kitchen_90s.png", 4, 4],
    ["office_floor", "./assets/textures/floor_office_90s.png", 8, 8],
    ["cubicle_wall", "./assets/textures/wall_cubicle_90s.png", 5, 1],
    ["mall_floor", "./assets/textures/floor_mall_90s.png", 8, 8],
    ["mall_wall", "./assets/textures/wall_mall_90s.png", 6, 1],
    ["asphalt_floor", "./assets/textures/floor_asphalt_lot.png", 8, 8],
    ["arcade_floor", "./assets/textures/floor_arcade_neon.png", 6, 6],
    ["hardwood_floor", "./assets/textures/floor_hardwood_studio.png", 6, 6],
    ["rug_accent", "./assets/textures/rug_90s_accent.png", 1, 1],
    ["core", "./assets/textures/katamari_core.png", 2, 2],
    ["poster_vhs", "./assets/textures/prop_vhs_sleeve_90s.png", 1, 1],
    ["poster_rent", "./assets/textures/prop_final_notice_90s.png", 1, 1],
    ["poster_soda", "./assets/textures/prop_soda_can_90s.png", 1, 1],
    ["poster_pizza", "./assets/textures/prop_pizza_box_90s.png", 1, 1],
  ];
  for (const [key, url, rx, ry] of envTexPaths) {
    textureCache.set(key, await loadPs1Texture(url, rx, ry, true));
  }

  const propIds = Object.keys(PROP_CATALOG);
  const furnIds = Object.keys(FURNITURE_CATALOG || {});
  const climbIds = Object.keys(CLIMB_CATALOG || {});
  const hazardPairs = new Map();
  hazardPairs.set("./assets/models/patrol_hazard.glb|./assets/textures/prop_patrol_bot.png", {
    model: "./assets/models/patrol_hazard.glb",
    texture: "./assets/textures/prop_patrol_bot.png",
  });
  for (const m of MAPS) {
    for (const h of (m.hazards || [])) {
      const mUrl = h.model || "./assets/models/patrol_hazard.glb";
      const tUrl = h.texture || "./assets/textures/prop_patrol_bot.png";
      hazardPairs.set(`${mUrl}|${tUrl}`, { model: mUrl, texture: tUrl });
    }
  }

  const totalModels = propIds.length + furnIds.length + climbIds.length + hazardPairs.size;
  let loaded = 0;

  const propTasks = propIds.map(async (id) => {
    const spec = PROP_CATALOG[id];
    const [tex, geoms] = await Promise.all([
      loadPs1Texture(spec.texture, 1, 1, false),
      loadGlbGeometries(spec.model),
    ]);
    textureCache.set(id, tex);
    const propEmissive = spec.emissive || (id === "lava_lamp" ? 0.35 : (id === "desk_lamp" ? 0.18 : 0));
    materialCache.set(
      id,
      new THREE.MeshLambertMaterial({
        map: tex,
        flatShading: true,
        emissive: propEmissive > 0 ? new THREE.Color(0xffffff) : new THREE.Color(0x000000),
        emissiveMap: propEmissive > 0 ? tex : null,
        emissiveIntensity: propEmissive,
      })
    );
    geometryCache.set(id, geoms);
    loaded++;
    loadingStatus.textContent = `Loaded ${loaded}/${totalModels} Neo-PS1 .glb models...`;
  });

  const furnTasks = furnIds.map(async (id) => {
    const spec = FURNITURE_CATALOG[id];
    const [tex, geoms] = await Promise.all([
      loadPs1Texture(spec.texture, 1, 1, false),
      loadGlbGeometries(spec.model),
    ]);
    const furnEmissive = spec.emissive || (
      id === "storefront_arch" ? 0.35 :
      id === "floor_lamp" ? 0.24 :
      (id === "display_pyramid" || id === "mall_arch_kiosk" ? 0.14 :
      (id === "mall_balcony" ? 0.10 : 0))
    );
    const furnEmissiveTint = id === "storefront_arch" ? 0xffffff :
      (id === "display_pyramid" ? 0xffefba :
      (id === "mall_arch_kiosk" ? 0xffd6f4 :
      (id === "mall_balcony" ? 0xd8fff8 : 0xffe6b8)));
    furnitureMatCache.set(
      id,
      new THREE.MeshLambertMaterial({
        map: tex,
        flatShading: true,
        emissive: furnEmissive > 0 ? new THREE.Color(furnEmissiveTint) : new THREE.Color(0x000000),
        emissiveMap: furnEmissive > 0 ? tex : null,
        emissiveIntensity: furnEmissive,
      })
    );
    furnitureGeomCache.set(id, geoms);
    loaded++;
    loadingStatus.textContent = `Loaded ${loaded}/${totalModels} Neo-PS1 .glb models...`;
  });

  const climbTasks = climbIds.map(async (id) => {
    const spec = CLIMB_CATALOG[id];
    const [tex, geoms] = await Promise.all([
      loadPs1Texture(spec.texture, 1, 1, false),
      loadGlbGeometries(spec.model),
    ]);
    const climbEmissive = spec.emissive || (id === "escalator" ? 0.14 : 0);
    climbMatCache.set(
      id,
      new THREE.MeshLambertMaterial({
        map: tex,
        flatShading: true,
        emissive: climbEmissive > 0 ? new THREE.Color(0xdcf8ff) : new THREE.Color(0x000000),
        emissiveMap: climbEmissive > 0 ? tex : null,
        emissiveIntensity: climbEmissive,
      })
    );
    climbGeomCache.set(id, geoms);
    loaded++;
    loadingStatus.textContent = `Loaded ${loaded}/${totalModels} Neo-PS1 .glb models...`;
  });

  const hazardTasks = Array.from(hazardPairs.entries()).map(async ([key, pair]) => {
    const [tex, geoms] = await Promise.all([
      loadPs1Texture(pair.texture, 1, 1, false),
      loadGlbGeometries(pair.model),
    ]);
    hazardMatCache.set(
      key,
      new THREE.MeshLambertMaterial({
        map: tex,
        flatShading: true,
        emissive: new THREE.Color(0x330808),
        emissiveIntensity: 0.25,
      })
    );
    hazardGeomCache.set(key, geoms);
    loaded++;
    loadingStatus.textContent = `Loaded ${loaded}/${totalModels} Neo-PS1 .glb models...`;
  });

  await Promise.all([...propTasks, ...furnTasks, ...climbTasks, ...hazardTasks]);
  return totalModels;
}

// Scene Groups
const envGroup = new THREE.Group();
const furnitureGroup = new THREE.Group();
const propsGroup = new THREE.Group();
const hazardsGroup = new THREE.Group();
const shadowGroup = new THREE.Group();
const beaconGroup = new THREE.Group();
const particlesGroup = new THREE.Group();
scene.add(envGroup, shadowGroup, furnitureGroup, propsGroup, hazardsGroup, beaconGroup, particlesGroup);

const ballRoot = new THREE.Group();
const ballVisual = new THREE.Group();
ballRoot.add(ballVisual);
scene.add(ballRoot);

let coreMesh = null;
let blobShadow = null;
let starterHalo = null;
let beaconRing = null;
let beaconDiamond = null;
const propShadowGeo = new THREE.CircleGeometry(1.0, 12);
const rectShadowGeo = new THREE.PlaneGeometry(1.0, 1.0);
const propShadowMat = new THREE.MeshBasicMaterial({ color: 0x0b0a14, transparent: true, opacity: 0.34, depthWrite: false });
const hazardRingGeo = new THREE.RingGeometry(0.42, 0.56, 20);
const hazardBeamGeo = new THREE.ConeGeometry(0.24, 0.95, 8, 1, true);
const hazardCapGeo = new THREE.OctahedronGeometry(0.11, 0);

// Lightweight 3D Pooled Particle System (Zero GC in hot loop!)
const PARTICLE_POOL_SIZE = 96;
const PARTICLE_GEO = new THREE.BoxGeometry(0.065, 0.065, 0.065);
const PARTICLE_MATS = {
  gold: new THREE.MeshBasicMaterial({ color: 0xffeb40 }),
  cyan: new THREE.MeshBasicMaterial({ color: 0x00f2e0 }),
  pink: new THREE.MeshBasicMaterial({ color: 0xff388f }),
  orange: new THREE.MeshBasicMaterial({ color: 0xff8c2b }),
  dust: new THREE.MeshBasicMaterial({ color: 0xe9dec8, transparent: true, opacity: 0.78 }),
};
const SPARKLE_KEYS = ["gold", "cyan", "pink"];
const SPARK_KEYS = ["orange", "gold", "pink"];

const particlePool = [];
let particleCursor = 0;

function initParticlePool() {
  for (let i = 0; i < PARTICLE_POOL_SIZE; i++) {
    const mesh = new THREE.Mesh(PARTICLE_GEO, PARTICLE_MATS.dust);
    mesh.visible = false;
    particlesGroup.add(mesh);
    particlePool.push({
      mesh,
      active: false,
      life: 0,
      maxLife: 0.4,
      vx: 0, vy: 0, vz: 0,
      grav: 9.0,
      baseScale: 1.0,
      grow: false,
      spin: 6.0,
    });
  }
}

function spawnParticle(x, y, z, vx, vy, vz, matKey, maxLife, baseScale, grav, grow = false) {
  const p = particlePool[particleCursor];
  particleCursor = (particleCursor + 1) % PARTICLE_POOL_SIZE;
  p.active = true;
  p.life = maxLife;
  p.maxLife = maxLife;
  p.vx = vx; p.vy = vy; p.vz = vz;
  p.grav = grav;
  p.baseScale = baseScale;
  p.grow = grow;
  p.spin = (Math.random() - 0.5) * 14;
  p.mesh.material = PARTICLE_MATS[matKey];
  p.mesh.position.set(x, y, z);
  p.mesh.scale.setScalar(baseScale);
  p.mesh.visible = true;
}

function spawnBurst(x, y, z, count, kind, scaleMult = 1.0) {
  for (let i = 0; i < count; i++) {
    const ang = Math.random() * Math.PI * 2;
    if (kind === "gold") {
      const spd = (1.3 + Math.random() * 2.2) * scaleMult;
      const key = i % 4 === 0 ? "cyan" : "gold";
      spawnParticle(
        x + (Math.random() - 0.5) * 0.20 * scaleMult,
        y + Math.random() * 0.18 * scaleMult,
        z + (Math.random() - 0.5) * 0.20 * scaleMult,
        Math.cos(ang) * spd,
        2.4 + Math.random() * 2.4,
        Math.sin(ang) * spd,
        key,
        0.44 + Math.random() * 0.22,
        (0.95 + Math.random() * 0.65) * Math.min(2.4, scaleMult),
        6.8,
        false
      );
    } else if (kind === "pickup") {
      const spd = (1.1 + Math.random() * 1.8) * scaleMult;
      const key = SPARKLE_KEYS[i % SPARKLE_KEYS.length];
      spawnParticle(
        x + (Math.random() - 0.5) * 0.14 * scaleMult,
        y + Math.random() * 0.12 * scaleMult,
        z + (Math.random() - 0.5) * 0.14 * scaleMult,
        Math.cos(ang) * spd,
        1.8 + Math.random() * 2.0,
        Math.sin(ang) * spd,
        key,
        0.34 + Math.random() * 0.18,
        (0.75 + Math.random() * 0.55) * Math.min(2.2, scaleMult),
        7.5,
        false
      );
    } else if (kind === "spark") {
      const spd = (2.2 + Math.random() * 3.0) * scaleMult;
      const key = SPARK_KEYS[i % SPARK_KEYS.length];
      spawnParticle(
        x, y + 0.08, z,
        Math.cos(ang) * spd,
        1.6 + Math.random() * 2.8,
        Math.sin(ang) * spd,
        key,
        0.32 + Math.random() * 0.22,
        (0.85 + Math.random() * 0.6) * Math.min(2.0, scaleMult),
        12.0,
        false
      );
    } else {
      // dust puff (landing, dash, medium bump, acceleration)
      const spd = (0.7 + Math.random() * 1.4) * scaleMult;
      spawnParticle(
        x + Math.cos(ang) * 0.12 * scaleMult,
        y + 0.04,
        z + Math.sin(ang) * 0.12 * scaleMult,
        Math.cos(ang) * spd,
        0.55 + Math.random() * 1.1,
        Math.sin(ang) * spd,
        "dust",
        0.30 + Math.random() * 0.20,
        (0.9 + Math.random() * 0.55) * Math.min(2.2, scaleMult),
        2.5,
        true
      );
    }
  }
}

function updateParticles(dt) {
  for (let i = 0; i < PARTICLE_POOL_SIZE; i++) {
    const p = particlePool[i];
    if (!p.active) continue;
    p.life -= dt;
    if (p.life <= 0) {
      p.active = false;
      p.mesh.visible = false;
      continue;
    }
    p.vy -= p.grav * dt;
    p.mesh.position.x += p.vx * dt;
    p.mesh.position.y += p.vy * dt;
    p.mesh.position.z += p.vz * dt;
    if (p.mesh.position.y < 0.02) {
      p.mesh.position.y = 0.02;
      p.vy *= -0.3;
    }
    p.mesh.rotation.x += p.spin * dt;
    p.mesh.rotation.y += p.spin * 0.8 * dt;
    const t = p.life / p.maxLife;
    const s = p.grow ? p.baseScale * (1.35 - t * 0.45) * Math.min(1, t * 2.5) : p.baseScale * t;
    p.mesh.scale.setScalar(Math.max(0.01, s));
  }
}

function buildCoreAndIndicators() {
  coreMesh = new THREE.Mesh(
    new THREE.SphereGeometry(1.0, 12, 8),
    new THREE.MeshLambertMaterial({ map: textureCache.get("core"), flatShading: true })
  );
  ballVisual.add(coreMesh);

  blobShadow = new THREE.Mesh(
    new THREE.CircleGeometry(1.0, 18),
    new THREE.MeshBasicMaterial({ color: 0x06040e, transparent: true, opacity: 0.45, depthWrite: false })
  );
  blobShadow.rotation.x = -Math.PI / 2;
  blobShadow.position.y = 0.015;
  scene.add(blobShadow);

  // Clean yellow halo ring around the tiny starter ball so it's unmistakable at 18 cm!
  starterHalo = new THREE.Mesh(
    new THREE.RingGeometry(1.15, 1.52, 24),
    new THREE.MeshBasicMaterial({ color: 0xffeb40, transparent: true, opacity: 0.78, side: THREE.DoubleSide, depthWrite: false })
  );
  starterHalo.rotation.x = -Math.PI / 2;
  starterHalo.position.y = 0.022;
  scene.add(starterHalo);

  // 3D Glowing Zone Checkpoint Beacon
  beaconRing = new THREE.Mesh(
    new THREE.RingGeometry(0.9, 1.35, 24),
    new THREE.MeshBasicMaterial({ color: 0x00f2e0, transparent: true, opacity: 0.85, side: THREE.DoubleSide, depthWrite: false })
  );
  beaconRing.rotation.x = -Math.PI / 2;
  beaconRing.position.y = 0.03;
  beaconGroup.add(beaconRing);

  beaconDiamond = new THREE.Mesh(
    new THREE.OctahedronGeometry(0.45, 0),
    new THREE.MeshBasicMaterial({ color: 0xffeb40, wireframe: false })
  );
  beaconDiamond.position.y = 1.6;
  beaconGroup.add(beaconDiamond);

  initParticlePool();
}

// Runtime Map & Gameplay State
let currentMapIdx = 0;
let activeMap = MAPS[0];
let interiorColliders = [];
let activeFurniture = [];
let activeRamps = [];
let activeHazards = [];
let worldProps = [];
let attachedProps = [];
let totalRolledCount = 0;

let currentRadius = 0.06;
let horizVel = new THREE.Vector3();
let verticalVel = 0;
let currentSupportY = 0;
let currentSurfaceKind = "floor";
let currentSurfaceLabel = "";
let currentSurfaceRamp = null;
let currentSurfaceFurniture = null;
let isUnderFurniture = false;
let underFurnitureName = "";
let underFurnitureClearance = 0;
let lastUnderClearance = 0;
let lastElevationBadgeText = "";
let isGrounded = true;

let bumpCooldown = 0;
let softThudCooldown = 0;
let tooBigHintCooldown = 0;
let hitstopTimer = 0;
let dashCooldown = 0;
let dashActiveTimer = 0;
let dustEmitTimer = 0;
let skidDustTimer = 0;
let skidSfxCooldown = 0;
let pickupCombo = 0;
let pickupComboTimer = 0;
let discoverySfxCooldown = 0;
let envAudioTimer = 0;
let reviewMusicTimerId = null;
const visitedSummits = new Set();

let camYaw = 0;
let manualCamPauseTimer = 0;
let camOrbitFeedbackTimer = 0;
let camPivot = new THREE.Vector3();
let camLookAhead = new THREE.Vector3();
let camShake = 0;
let currentFov = CAM_MODES[0].fov;
let elevCamFactor = 0;
let camUnderDuck = 0;

let timeLeft = 155;
let roundActive = false;
let quotaReached = false;
let currentCheckpointIdx = 0;
let runSeed = 1995;
let tickerTimer = 0;

function getMaxSpeed(r = currentRadius) {
  return BASE_MAX_SPEED * (0.80 + r * 1.18);
}

function getSlamImpactMin(r = currentRadius) {
  return Math.max(SLAM_IMPACT_FLOOR, getMaxSpeed(r) * 1.08);
}

function updateHudElevation() {
  if (!elevationBadge) return;
  if (roundActive && isUnderFurniture) {
    const underText = `▼ UNDER ${underFurnitureName || "FURNITURE"}`;
    if (underText !== lastElevationBadgeText) {
      elevationBadge.textContent = underText;
      elevationBadge.classList.add("show", "under");
      elevationBadge.classList.remove("bridge", "ramp", "crown");
      lastElevationBadgeText = underText;
    }
    return;
  }
  const minShowY = currentSurfaceKind === "ramp" ? 0.06 : 0.14;
  if (!roundActive || currentSupportY < minShowY) {
    if (lastElevationBadgeText !== "") {
      elevationBadge.classList.remove("show", "bridge", "ramp", "crown", "under");
      lastElevationBadgeText = "";
    }
    return;
  }
  const cm = Math.round(currentSupportY * 100);
  const label = currentSurfaceLabel || (currentSurfaceKind === "bridge" ? "RULER BRIDGE" : (currentSurfaceKind === "ramp" ? "CLIMB" : "DESKTOP"));
  const text = currentSurfaceKind === "ramp" ? `▲ ${label}` : `▲ ${label} · ${cm}cm`;
  const isCrown = currentSurfaceKind === "furniture" && currentSupportY >= 0.85;
  if (text !== lastElevationBadgeText) {
    elevationBadge.textContent = text;
    elevationBadge.classList.add("show");
    elevationBadge.classList.remove("under");
    elevationBadge.classList.toggle("bridge", currentSurfaceKind === "bridge");
    elevationBadge.classList.toggle("ramp", currentSurfaceKind === "ramp");
    elevationBadge.classList.toggle("crown", isCrown);
    lastElevationBadgeText = text;
  }
}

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
  const targetCm = Math.round(activeMap.targetDiameter * 100);
  const met = diam >= activeMap.targetDiameter;
  sizeReadout.textContent = `${cm} cm`;
  sizeReadout.classList.toggle("met", met);
  if (sizeDial) sizeDial.classList.toggle("met", met);
  if (quotaTargetReadout) {
    quotaTargetReadout.textContent = met ? "QUOTA MET!" : `GOAL ${targetCm}cm`;
  }
  setSvgProgress(quotaRingFill, diam / Math.max(0.1, activeMap.targetDiameter));
  itemsReadout.textContent = `${totalRolledCount} ITEMS`;
}

function updateHudTimer() {
  const s = Math.max(0, Math.ceil(timeLeft));
  const m = Math.floor(s / 60);
  const sec = s % 60;
  timerReadout.textContent = `${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;

  const ratio = Math.max(0, Math.min(1, timeLeft / Math.max(1, activeMap.durationSec)));
  setSvgProgress(timerRingFill, ratio);

  const isUrgent = timeLeft <= 15;
  const isWarn = !isUrgent && timeLeft <= 35;
  timerReadout.classList.toggle("urgent", isUrgent);
  timerReadout.classList.toggle("warn", isWarn);
  if (timerDial) {
    timerDial.classList.toggle("urgent", isUrgent);
    timerDial.classList.toggle("warn", isWarn);
  }
  if (timerRingFill) {
    timerRingFill.classList.toggle("urgent", isUrgent);
    timerRingFill.classList.toggle("warn", isWarn);
  }
}

function updateHudSpeedAndDash(speed, maxSpd) {
  // Curved Momentum Ring around the Dash orb: cyan -> gold -> hot-pink RAM! only at Dash slam speed
  const slamMin = getSlamImpactMin();
  const barCap = Math.max(slamMin * 1.12, maxSpd * 1.28);
  const speedRatio = Math.min(1, speed / barCap);
  setSvgProgress(speedRingFill, speedRatio);

  const isRam = speed >= slamMin;
  const isCruise = !isRam && speed >= BRUSH_IMPACT_MAX;
  if (speedRingFill) {
    speedRingFill.classList.toggle("ram", isRam);
    speedRingFill.classList.toggle("cruise", isCruise);
  }
  if (speedLabel) {
    speedLabel.classList.toggle("ram", isRam);
    speedLabel.classList.toggle("cruise", isCruise);
    speedLabel.textContent = isRam ? "RAM!" : (isCruise ? "FAST" : "SPD");
  }

  // Dash orb SVG cooldown arc display
  if (dashActiveTimer > 0) {
    dashBtn.classList.add("active-boost");
    dashBtn.classList.remove("cooling");
    setSvgProgress(dashRingFill, dashActiveTimer / DASH_ACTIVE_DURATION);
    dashText.textContent = "GO!!";
  } else if (dashCooldown > 0) {
    dashBtn.classList.remove("active-boost");
    dashBtn.classList.add("cooling");
    const readyRatio = 1 - dashCooldown / DASH_COOLDOWN;
    setSvgProgress(dashRingFill, readyRatio);
    dashText.textContent = `${dashCooldown.toFixed(1)}s`;
  } else {
    dashBtn.classList.remove("active-boost", "cooling");
    setSvgProgress(dashRingFill, 1);
    dashText.textContent = "DASH";
  }
}

function updateBeaconAndCompass(nowSec) {
  const cps = activeMap.checkpoints;
  if (currentCheckpointIdx >= cps.length) {
    beaconGroup.visible = false;
    compassArrow.textContent = "★";
    compassArrow.style.transform = "none";
    compassText.textContent = "ALL ZONES REACHED! DEVOUR EVERYTHING!";
    compassDist.textContent = `${Math.round(currentRadius * 200)}cm`;
    return;
  }

  const cp = cps[currentCheckpointIdx];
  beaconGroup.visible = true;
  beaconGroup.position.set(cp.x, 0, cp.z);
  const pulse = 1.0 + Math.sin(nowSec * 5.0) * 0.14;
  beaconRing.scale.setScalar(pulse);
  beaconDiamond.position.y = 1.65 + Math.sin(nowSec * 3.5) * 0.25;
  beaconDiamond.rotation.y = nowSec * 2.2;

  const dx = cp.x - ballRoot.position.x;
  const dz = cp.z - ballRoot.position.z;
  const dist = Math.hypot(dx, dz);

  const worldAngle = Math.atan2(dx, -dz); // 0 = -Z (North)
  const relAngle = worldAngle + camYaw;
  compassArrow.textContent = "▲";
  compassArrow.style.transform = `rotate(${relAngle}rad)`;
  compassText.textContent = `ZONE ${currentCheckpointIdx + 1}/${cps.length}: ${cp.name}`;
  compassDist.textContent = `${Math.max(0, Math.round(dist))}m`;

  if (roundActive && dist <= cp.radius + currentRadius) {
    currentCheckpointIdx++;
    timeLeft += 25.0;
    updateHudTimer();
    sfx.playZoneFanfare();
    camShake = Math.min(1, camShake + 0.28);
    spawnBurst(ballRoot.position.x, ballRoot.position.y + currentRadius, ballRoot.position.z, 16, "pickup", 1.5);
    const nextHint = currentCheckpointIdx < cps.length ? cps[currentCheckpointIdx].hint : "Crush the rest of the map for S-Rank!";
    showTicker(`REACHED ${cp.name}! (+25s OVERTIME!)`, nextHint, "#ffeb40");
  }
}

function clearGroup(g) {
  while (g.children.length > 0) g.remove(g.children[0]);
}

function parseRampDir(dir) {
  if (typeof dir === "string") {
    const d = dir.toLowerCase();
    if (d === "-z" || d === "north") return { axis: "-z", yaw: 0, swapXZ: false };
    if (d === "+z" || d === "south") return { axis: "+z", yaw: Math.PI, swapXZ: false };
    if (d === "-x" || d === "west") return { axis: "-x", yaw: Math.PI / 2, swapXZ: true };
    if (d === "+x" || d === "east") return { axis: "+x", yaw: -Math.PI / 2, swapXZ: true };
  }
  return { axis: "-z", yaw: typeof dir === "number" ? dir : 0, swapXZ: false };
}

function buildMapEnvironment(map) {
  clearGroup(envGroup);
  interiorColliders = [];

  // Apply per-map distinct lighting, sky & fog (Sunset Studio, Fluorescent Office, Neon Skylight Mall!)
  const lt = map.lighting || {};
  const skyCol = lt.skyColor ?? map.skyColor ?? 0x221d2e;
  const fogCol = lt.fogColor ?? map.fogColor ?? skyCol;
  const fogNear = lt.fogNear ?? map.fogNear ?? 16;
  const fogFar = lt.fogFar ?? map.fogFar ?? 44;
  scene.background = new THREE.Color(skyCol);
  scene.fog = new THREE.Fog(fogCol, fogNear, fogFar);

  hemiLight.color.setHex(lt.hemiSky ?? lt.hemiColor ?? 0xfff8ee);
  hemiLight.groundColor.setHex(lt.hemiGround ?? 0x3b445e);
  hemiLight.intensity = lt.hemiIntensity ?? 1.08;

  dirLight.color.setHex(lt.dirColor ?? 0xfff1dc);
  dirLight.intensity = lt.dirIntensity ?? 1.38;
  if (Array.isArray(lt.dirPos) && lt.dirPos.length >= 3) {
    dirLight.position.set(lt.dirPos[0], lt.dirPos[1], lt.dirPos[2]);
  } else if (map.id === "studio") {
    dirLight.position.set(12, 13, 10); // Warm angled golden-hour sun
  } else if (map.id === "office") {
    dirLight.position.set(4, 22, 6); // Crisp overhead fluorescent
  } else {
    dirLight.position.set(8, 20, 10); // Bright Mall skylight
  }

  const half = map.halfSize;
  const size = half * 2;

  // Base floor
  const floorTex = textureCache.get(map.baseFloorTex).clone();
  floorTex.needsUpdate = true;
  floorTex.repeat.set(Math.round(size / 3.5), Math.round(size / 3.5));
  const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(size, size),
    new THREE.MeshLambertMaterial({ map: floorTex })
  );
  floor.rotation.x = -Math.PI / 2;
  envGroup.add(floor);

  // Distinct Zone Floor Patches
  for (const fp of (map.floorPatches || [])) {
    const pTex = textureCache.get(fp.tex).clone();
    pTex.needsUpdate = true;
    pTex.repeat.set(fp.rx, fp.ry);
    const patch = new THREE.Mesh(
      new THREE.PlaneGeometry(fp.w, fp.d),
      new THREE.MeshLambertMaterial({ map: pTex })
    );
    patch.rotation.x = -Math.PI / 2;
    patch.position.set(fp.x, 0.006, fp.z);
    envGroup.add(patch);
  }

  // Cozy Neo-PS1 Area Rugs (y = 0.009: above base floor & patches, below contact shadows; 1x1 UV border)
  for (const rug of (map.rugs || [])) {
    const baseTex = textureCache.get(rug.tex || "rug_accent");
    if (!baseTex) continue;
    const rTex = baseTex.clone();
    rTex.needsUpdate = true;
    rTex.repeat.set(1, 1);
    rTex.wrapS = THREE.ClampToEdgeWrapping;
    rTex.wrapT = THREE.ClampToEdgeWrapping;
    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(rug.w, rug.d),
      new THREE.MeshLambertMaterial({ map: rTex })
    );
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set(rug.x, 0.009, rug.z);
    if (rug.yaw) mesh.rotation.z = -rug.yaw;
    envGroup.add(mesh);
  }

  // Yellow Parking Lines in Mall Parking Lot (framing the 4 retro sedans along the north asphalt row)
  if (map.id === "mall") {
    const stripeMat = new THREE.MeshBasicMaterial({ color: 0xe6c84e });
    const bayEdges = [-15.4, -11.0, -6.6, -2.2, 2.2, 6.6, 11.0, 15.4];
    for (const sx of bayEdges) {
      const line = new THREE.Mesh(new THREE.PlaneGeometry(0.18, 4.6), stripeMat);
      line.rotation.x = -Math.PI / 2;
      line.position.set(sx, 0.011, -16.4);
      envGroup.add(line);
    }
  }

  // Outer Perimeter Walls
  const wallTex = textureCache.get(map.outerWallTex).clone();
  wallTex.needsUpdate = true;
  wallTex.repeat.set(Math.round(size / 4.2), 1);
  const outerMat = new THREE.MeshLambertMaterial({ map: wallTex });
  const wallGeo = new THREE.PlaneGeometry(size, map.wallHeight);
  const perim = [
    [0, map.wallHeight / 2, -half, 0],
    [0, map.wallHeight / 2, half, Math.PI],
    [-half, map.wallHeight / 2, 0, Math.PI / 2],
    [half, map.wallHeight / 2, 0, -Math.PI / 2],
  ];
  for (const [x, y, z, ry] of perim) {
    const w = new THREE.Mesh(wallGeo, outerMat);
    w.position.set(x, y, z);
    w.rotation.y = ry;
    envGroup.add(w);
  }

  // Solid Interior Partition Walls & Doorways
  for (const iw of (map.interiorWalls || [])) {
    const iTex = textureCache.get(iw.tex).clone();
    iTex.needsUpdate = true;
    iTex.repeat.set(Math.max(1, Math.round(Math.max(iw.w, iw.d) / 3.5)), 1);
    const mesh = new THREE.Mesh(
      new THREE.BoxGeometry(iw.w, iw.h, iw.d),
      new THREE.MeshLambertMaterial({ map: iTex })
    );
    mesh.position.set(iw.x, iw.h / 2, iw.z);
    envGroup.add(mesh);
    interiorColliders.push({
      minX: iw.x - iw.w / 2,
      maxX: iw.x + iw.w / 2,
      minZ: iw.z - iw.d / 2,
      maxZ: iw.z + iw.d / 2,
    });
  }

  // Glowing Framed Backlit Windows on Outer Walls
  if (map.windows && map.windows.length > 0) {
    const frameColor = map.id === "studio" ? 0x3b2a22 : (map.id === "office" ? 0x3d4454 : 0x26213a);
    const frameMat = new THREE.MeshLambertMaterial({ color: frameColor, flatShading: true });
    const sheenMat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.22, depthWrite: false });
    for (const win of map.windows) {
      const winGroup = new THREE.Group();
      const w = win.w || 2.2;
      const h = win.h || 1.5;
      const ft = 0.095;
      const fd = 0.085;

      // Luminous tinted backlit glass pane
      const glassMat = new THREE.MeshBasicMaterial({ color: win.tint ?? 0xffd9a0 });
      const glass = new THREE.Mesh(new THREE.PlaneGeometry(w, h), glassMat);
      glass.position.z = 0.012;
      winGroup.add(glass);

      // Soft warm top-to-bottom highlight streak for sunlit/neon glass depth
      const sheen = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.88, h * 0.24), sheenMat);
      sheen.position.set(0, h * 0.22, 0.018);
      winGroup.add(sheen);

      // Outer dark wood/metal frame rails + projecting windowsill
      const topRail = new THREE.Mesh(new THREE.BoxGeometry(w + ft * 2, ft, fd), frameMat);
      topRail.position.set(0, h * 0.5 + ft * 0.5, 0.025);
      winGroup.add(topRail);

      const sill = new THREE.Mesh(new THREE.BoxGeometry(w + ft * 2.6, ft * 1.15, fd * 1.65), frameMat);
      sill.position.set(0, -h * 0.5 - ft * 0.5, 0.042);
      winGroup.add(sill);

      const leftRail = new THREE.Mesh(new THREE.BoxGeometry(ft, h, fd), frameMat);
      leftRail.position.set(-w * 0.5 - ft * 0.5, 0, 0.025);
      winGroup.add(leftRail);

      const rightRail = new THREE.Mesh(new THREE.BoxGeometry(ft, h, fd), frameMat);
      rightRail.position.set(w * 0.5 + ft * 0.5, 0, 0.025);
      winGroup.add(rightRail);

      // Crisp mullion bars dividing the glass panes
      const hMullion = new THREE.Mesh(new THREE.BoxGeometry(w, 0.055, 0.036), frameMat);
      hMullion.position.set(0, h * 0.08, 0.030);
      winGroup.add(hMullion);

      if (w >= 3.2) {
        const vMull1 = new THREE.Mesh(new THREE.BoxGeometry(0.055, h, 0.036), frameMat);
        vMull1.position.set(-w / 6, 0, 0.030);
        winGroup.add(vMull1);
        const vMull2 = new THREE.Mesh(new THREE.BoxGeometry(0.055, h, 0.036), frameMat);
        vMull2.position.set(w / 6, 0, 0.030);
        winGroup.add(vMull2);
      } else {
        const vMull = new THREE.Mesh(new THREE.BoxGeometry(0.055, h, 0.036), frameMat);
        vMull.position.set(0, 0, 0.030);
        winGroup.add(vMull);
      }

      winGroup.position.set(win.x, win.y, win.z);
      winGroup.rotation.y = win.ry || 0;
      envGroup.add(winGroup);
    }
  }

  // Wall Posters
  for (const ps of (map.posters || [])) {
    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(ps.w, ps.h),
      new THREE.MeshLambertMaterial({ map: textureCache.get(ps.tex) })
    );
    mesh.position.set(ps.x, ps.y, ps.z);
    mesh.rotation.y = ps.ry;
    envGroup.add(mesh);
  }
}

function buildFurnitureAndRamps(map) {
  clearGroup(furnitureGroup);
  activeFurniture = [];
  activeRamps = [];

  // 1. Architectural Furniture
  let furnIdx = 0;
  for (const f of (map.furniture || [])) {
    const spec = FURNITURE_CATALOG[f.type];
    if (!spec) continue;
    const node = new THREE.Group();
    const mat = furnitureMatCache.get(f.type);
    for (const geom of (furnitureGeomCache.get(f.type) || [])) {
      node.add(new THREE.Mesh(geom, mat));
    }
    const yaw = f.yaw || 0;
    node.position.set(f.x, spec.h / 2, f.z);
    node.rotation.y = yaw;
    furnitureGroup.add(node);

    // Subtle grounded contact shadow beneath furniture (twin pillar shadows for open storefront_arch portals)
    let sh;
    if (f.type === "storefront_arch") {
      sh = new THREE.Group();
      const pOff = spec.w * 0.5 - 0.20;
      for (const sgn of [-1, 1]) {
        const pSh = new THREE.Mesh(rectShadowGeo, propShadowMat);
        pSh.rotation.x = -Math.PI / 2;
        pSh.position.set(sgn * pOff, 0, 0);
        pSh.scale.set(0.48, spec.d * 1.15, 1);
        sh.add(pSh);
      }
      sh.position.set(f.x, 0.011, f.z);
      sh.rotation.y = yaw;
      shadowGroup.add(sh);
    } else {
      sh = new THREE.Mesh(rectShadowGeo, propShadowMat);
      sh.rotation.x = -Math.PI / 2;
      sh.rotation.z = -yaw;
      sh.position.set(f.x, 0.011, f.z);
      sh.scale.set(spec.w * 1.04, spec.d * 1.04, 1);
      shadowGroup.add(sh);
    }

    const swapXZ = Math.abs(Math.sin(yaw)) > 0.5;
    const worldHalfW = (swapXZ ? spec.d : spec.w) / 2;
    const worldHalfD = (swapXZ ? spec.w : spec.d) / 2;

    activeFurniture.push({
      uid: `${f.type}_${furnIdx++}`,
      type: f.type,
      name: spec.name || f.type.replace(/_/g, " ").toUpperCase(),
      spec,
      node,
      shadowMesh: sh,
      x: f.x,
      z: f.z,
      yaw,
      cosY: Math.cos(yaw),
      sinY: Math.sin(yaw),
      halfW: spec.w / 2,
      halfD: spec.d / 2,
      worldHalfW,
      worldHalfD,
      topY: spec.h,
      climbable: !!spec.climbable,
      underClearance: typeof spec.underClearance === "number" ? spec.underClearance : 0,
      steppedTiers: Array.isArray(spec.steppedTiers) ? spec.steppedTiers : null,
      shelfHost: Boolean(spec.shelfHost),
      rollableSize: typeof spec.rollableSize === "number" ? spec.rollableSize : Infinity,
      growthVolume: spec.growthVolume || Math.max(0.14, spec.w * spec.h * spec.d * 0.14),
      quips: spec.quips || ["WHOLE FURNITURE ACQUIRED!", "Security deposit: OBLITERATED!", "Now THAT'S interior design!"],
      attached: false,
      popScaleAnim: 0,
      shakeCooldown: 0,
      shakeTimer: 0,
      shakeDirX: 0,
      shakeDirZ: 0,
    });
  }

  // 2. Sculpted Natural Climb Paths & Wooden Yardstick Sky-Bridges (CLIMB_CATALOG)
  const fallbackRampSpec = FURNITURE_CATALOG && FURNITURE_CATALOG.ramp_wedge
    ? FURNITURE_CATALOG.ramp_wedge
    : { w: 1.10, h: 0.42, d: 1.40 };
  const fallbackRampGeoms = furnitureGeomCache.get("ramp_wedge") || [];
  const fallbackRampMat = furnitureMatCache.get("ramp_wedge");
  const fallbackBridgeMat = fallbackRampMat
    || furnitureMatCache.get("study_desk")
    || new THREE.MeshLambertMaterial({ color: 0xc9965b, flatShading: true });

  for (const r of (map.ramps || [])) {
    const parsed = parseRampDir(r.dir);
    const lowY = r.lowY ?? 0;
    const highY = r.highY ?? fallbackRampSpec.h;
    const isBridge = Boolean(r.isBridge) || Math.abs(highY - lowY) < 0.02;
    const hSpan = Math.max(0.05, highY - lowY);
    const defaultVisual = isBridge ? "ruler" : "book_steps";
    const visualKey = (r.visual && CLIMB_CATALOG && CLIMB_CATALOG[r.visual]) ? r.visual : defaultVisual;
    const climbSpec = (CLIMB_CATALOG && (CLIMB_CATALOG[visualKey] || CLIMB_CATALOG[defaultVisual])) || null;
    const climbGeoms = climbGeomCache.get(visualKey) || climbGeomCache.get(defaultVisual) || [];
    const climbMat = climbMatCache.get(visualKey) || climbMatCache.get(defaultVisual) || null;

    const node = new THREE.Group();
    if (isBridge) {
      if (climbSpec && climbMat && climbGeoms.length > 0) {
        for (const geom of climbGeoms) node.add(new THREE.Mesh(geom, climbMat));
        // ruler_bridge.glb long axis is X (baseW = 1.30, baseH = 0.06, baseD = 0.68), origin-centered at Y=0
        const baseW = climbSpec.baseW || 1.30;
        const baseH = climbSpec.baseH || 0.06;
        const baseD = climbSpec.baseD || 0.68;
        const alongX = r.w >= r.d;
        const yaw = alongX ? 0 : Math.PI / 2;
        const sx = (alongX ? r.w : r.d) / baseW;
        const sz = (alongX ? r.d : r.w) / baseD;
        node.scale.set(sx, 1, sz);
        node.rotation.y = yaw;
        node.position.set(r.x, lowY - baseH * 0.5, r.z);
      } else {
        const plankH = 0.05;
        const plank = new THREE.Mesh(new THREE.BoxGeometry(r.w, plankH, r.d), fallbackBridgeMat);
        node.add(plank);
        node.position.set(r.x, lowY - plankH * 0.5, r.z);
      }
    } else {
      if (climbSpec && climbMat && climbGeoms.length > 0) {
        for (const geom of climbGeoms) node.add(new THREE.Mesh(geom, climbMat));
        // Natural climb models rise from Y=-baseH/2 at +Z to Y=+baseH/2 at -Z, matching parseRampDir yaw
        const baseW = climbSpec.baseW || 0.96;
        const baseH = climbSpec.baseH || 0.42;
        const baseD = climbSpec.baseD || 1.26;
        const sx = (parsed.swapXZ ? r.d : r.w) / baseW;
        const sy = hSpan / baseH;
        const sz = (parsed.swapXZ ? r.w : r.d) / baseD;
        node.scale.set(sx, sy, sz);
      } else if (fallbackRampMat && fallbackRampGeoms.length > 0) {
        for (const geom of fallbackRampGeoms) node.add(new THREE.Mesh(geom, fallbackRampMat));
        const sx = (parsed.swapXZ ? r.d : r.w) / fallbackRampSpec.w;
        const sy = hSpan / fallbackRampSpec.h;
        const sz = (parsed.swapXZ ? r.w : r.d) / fallbackRampSpec.d;
        node.scale.set(sx, sy, sz);
      } else {
        const fallback = new THREE.Mesh(
          new THREE.BoxGeometry(parsed.swapXZ ? r.d : r.w, hSpan, parsed.swapXZ ? r.w : r.d),
          new THREE.MeshLambertMaterial({ color: 0xc9965b })
        );
        node.add(fallback);
      }
      node.position.set(r.x, (lowY + highY) * 0.5, r.z);
      node.rotation.y = parsed.yaw;
    }
    furnitureGroup.add(node);

    activeRamps.push({
      x: r.x,
      z: r.z,
      w: r.w,
      d: r.d,
      halfW: r.w / 2,
      halfD: r.d / 2,
      lowY,
      highY,
      isBridge,
      visual: visualKey,
      axis: parsed.axis,
      node,
    });
  }
}

function buildHazards(map) {
  clearGroup(hazardsGroup);
  activeHazards = [];

  for (const h of (map.hazards || [])) {
    const mUrl = h.model || "./assets/models/patrol_hazard.glb";
    const tUrl = h.texture || "./assets/textures/prop_patrol_bot.png";
    const cacheKey = `${mUrl}|${tUrl}`;
    const geoms = hazardGeomCache.get(cacheKey) || [];
    const mat = hazardMatCache.get(cacheKey);

    const node = new THREE.Group();
    for (const geom of geoms) node.add(new THREE.Mesh(geom, mat));

    // Spinning red alert beacon & dual light cones on top of the patrol bot!
    const beaconSpinner = new THREE.Group();
    beaconSpinner.position.y = 0.24;

    const beaconCapMat = new THREE.MeshBasicMaterial({ color: 0xff2846 });
    const cap = new THREE.Mesh(hazardCapGeo, beaconCapMat);
    beaconSpinner.add(cap);

    const beamMat = new THREE.MeshBasicMaterial({
      color: 0xff2a48,
      transparent: true,
      opacity: 0.42,
      side: THREE.DoubleSide,
      depthWrite: false,
    });
    const beam1 = new THREE.Mesh(hazardBeamGeo, beamMat);
    beam1.rotation.z = Math.PI / 2;
    beam1.position.x = 0.46;
    beaconSpinner.add(beam1);

    const beam2 = new THREE.Mesh(hazardBeamGeo, beamMat);
    beam2.rotation.z = -Math.PI / 2;
    beam2.position.x = -0.46;
    beaconSpinner.add(beam2);

    node.add(beaconSpinner);

    const wps = h.waypoints && h.waypoints.length > 0 ? h.waypoints : [{ x: 0, z: 0 }];
    const startWp = wps[0];
    node.position.set(startWp.x, 0.20, startWp.z);
    hazardsGroup.add(node);

    // Floor danger ring around patrol bot (switches to bright gold/green when rollable!)
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0xff2e55,
      transparent: true,
      opacity: 0.65,
      side: THREE.DoubleSide,
      depthWrite: false,
    });
    const ring = new THREE.Mesh(hazardRingGeo, ringMat);
    ring.rotation.x = -Math.PI / 2;
    ring.position.set(startWp.x, 0.024, startWp.z);
    const rad = h.colliderRadius || 0.34;
    ring.scale.setScalar(rad / 0.44);
    hazardsGroup.add(ring);

    activeHazards.push({
      name: h.name || "Patrol Bot",
      quip: h.quip || "AUTHORIZED PERSONNEL ONLY!",
      waypoints: wps,
      wpIdx: wps.length > 1 ? 1 : 0,
      speed: h.speed || 2.0,
      colliderRadius: rad,
      rollableSize: h.rollableSize || 1.10,
      growthVolume: h.growthVolume || 0.08,
      node,
      beaconSpinner,
      beaconCapMat,
      ring,
      ringMat,
      attached: false,
      popScaleAnim: 0,
    });
  }
}

function createPropNode(id, x, z, yaw, surfaceY = 0, shelfHost = false, underHost = false) {
  const spec = PROP_CATALOG[id];
  const node = new THREE.Group();
  const mat = materialCache.get(id);
  for (const geom of geometryCache.get(id)) {
    node.add(new THREE.Mesh(geom, mat));
  }
  node.position.set(x, surfaceY + spec.yOffset, z);
  node.rotation.y = yaw;
  propsGroup.add(node);

  // Grounded contact shadow for medium/big props (rests cleanly on surfaceY!)
  let shadowMesh = null;
  if (spec.tier >= 1) {
    shadowMesh = new THREE.Mesh(propShadowGeo, propShadowMat);
    shadowMesh.rotation.x = -Math.PI / 2;
    shadowMesh.position.set(x, surfaceY + 0.012, z);
    shadowMesh.scale.setScalar(spec.colliderRadius * 1.15);
    shadowGroup.add(shadowMesh);
  }

  return {
    id, spec, node, shadowMesh,
    surfaceY,
    shelfHost: Boolean(shelfHost),
    underHost: Boolean(underHost),
    attached: false,
    popCooldown: 0,
    flying: false,
    shakenDrop: false,
    shakenHost: null,
    flyVel: new THREE.Vector3(),
    flySpin: new THREE.Vector3(),
    popScaleAnim: 0,
  };
}

function overlapsWall(x, z, r) {
  for (const w of interiorColliders) {
    if (x + r > w.minX && x - r < w.maxX && z + r > w.minZ && z - r < w.maxZ) return true;
  }
  return false;
}

function overlapsFurnitureOrRamp(x, z, r) {
  for (const f of activeFurniture) {
    if (Math.abs(x - f.x) < f.worldHalfW + r && Math.abs(z - f.z) < f.worldHalfD + r) return true;
  }
  for (const rp of activeRamps) {
    // Elevated sky-bridges & step-up ramps leave the floor underneath open!
    if (rp.lowY > 0.30) continue;
    if (Math.abs(x - rp.x) < rp.halfW + r && Math.abs(z - rp.z) < rp.halfD + r) return true;
  }
  return false;
}

function getPropLandingY(x, z, allowElevated = true) {
  if (!allowElevated) return 0.0;
  let y = 0.0;
  for (const f of activeFurniture) {
    if (f.attached || !f.climbable) continue;
    const dx = x - f.x;
    const dz = z - f.z;
    const lx = dx * f.cosY - dz * f.sinY;
    const lz = dx * f.sinY + dz * f.cosY;
    if (f.steppedTiers && f.steppedTiers.length > 0) {
      for (let ti = f.steppedTiers.length - 1; ti >= 0; ti--) {
        const tier = f.steppedTiers[ti];
        if (Math.abs(lx) <= tier.halfW && Math.abs(lz) <= tier.halfD) {
          y = Math.max(y, tier.h);
          break;
        }
      }
    } else if (Math.abs(lx) <= f.halfW && Math.abs(lz) <= f.halfD) {
      y = Math.max(y, f.topY);
    }
  }
  return y;
}

function populateMapProps(map, seed) {
  clearGroup(propsGroup);
  clearGroup(shadowGroup);
  while (ballVisual.children.length > 1) ballVisual.remove(ballVisual.children[ballVisual.children.length - 1]);
  worldProps = [];
  attachedProps = [];
  totalRolledCount = 0;

  // Rebuild furniture, ramps & patrol hazards cleanly each run (since furniture & bots can be rolled up!)
  buildFurnitureAndRamps(map);
  buildHazards(map);

  const rng = createRng(seed);
  const outerLim = map.halfSize - 0.55;
  const occupied = [{ x: map.spawn.x, z: map.spawn.z, r: 0.56 }];
  const isClear = (x, z, r) => {
    if (Math.abs(x) > outerLim - r || Math.abs(z) > outerLim - r) return false;
    if (overlapsWall(x, z, r + 0.14)) return false;
    if (overlapsFurnitureOrRamp(x, z, r + 0.12)) return false;
    for (const o of occupied) {
      const dx = x - o.x;
      const dz = z - o.z;
      const md = r + o.r;
      if (dx * dx + dz * dz < md * md) return false;
    }
    return true;
  };

  // 1. Hand-authored Clutter Vignettes, Tabletop/Shelf Loot, Under-Furniture Secret Stashes & Landmarks
  // Placed first so floor fixedProps register into `occupied` before starter micro-ring & zone scatter!
  for (const fp of (map.fixedProps || [])) {
    if (!PROP_CATALOG[fp.id]) continue;
    const isUnder = Boolean(fp.underHost);
    const sy = isUnder ? 0 : (fp.surfaceY || 0);
    let isShelf = Boolean(fp.shelfHost);
    // Auto-detect shelfHost if a fixed prop is placed inside a bookshelf or vhs_shelf footprint!
    if (!isShelf && !isUnder && sy > 0.05) {
      for (const f of activeFurniture) {
        if (!f.shelfHost) continue;
        const pdx = fp.x - f.x;
        const pdz = fp.z - f.z;
        const plx = pdx * f.cosY - pdz * f.sinY;
        const plz = pdx * f.sinY + pdz * f.cosY;
        if (Math.abs(plx) <= f.halfW + 0.15 && Math.abs(plz) <= f.halfD + 0.15) {
          isShelf = true;
          break;
        }
      }
    }
    const p = createPropNode(fp.id, fp.x, fp.z, fp.yaw || 0, sy, isShelf, isUnder);
    worldProps.push(p);
    // Floor fixed props block random floor scatter (underHost props sit safely under furniture;
    // tabletop/shelf props sit elevated above floor)
    if (sy < 0.05) {
      occupied.push({ x: fp.x, z: fp.z, r: p.spec.colliderRadius + (isUnder ? 0.12 : 0.18) });
    }
  }

  // 2. Starter Micro-Trail right around Spawn (stage-authentic micro-props, strictly collision-checked vs map.halfSize, walls, furniture/ramps & floor props!)
  const microIds = map.id === "mall"
    ? ["arcade_token", "penny_coin", "tamagotchi", "trial_cd"]
    : map.id === "office"
      ? ["paperclip_pile", "sticky_note", "floppy_disk", "exposure_buck"]
      : ["penny_coin", "battery_pack", "cassette_tape", "tamagotchi"];
  for (let i = 0; i < 14; i++) {
    const id = microIds[i % microIds.length];
    const spec = PROP_CATALOG[id];
    if (!spec) continue;
    const baseAng = (i / 14) * Math.PI * 2;
    const checkR = Math.max(spec.colliderRadius, 0.08) + 0.08;
    for (let attempt = 0; attempt < 28; attempt++) {
      const spread = attempt === 0 ? 0.22 : (attempt < 12 ? Math.min(Math.PI * 0.75, 0.28 + attempt * 0.14) : Math.PI * 2);
      const dist = 0.66 + rng() * (attempt < 6 ? 1.15 : (attempt < 16 ? 1.55 : 1.85));
      const ang = baseAng + (rng() - 0.5) * spread;
      const px = map.spawn.x + Math.cos(ang) * dist;
      const pz = map.spawn.z + Math.sin(ang) * dist;
      if (isClear(px, pz, checkR)) {
        const p = createPropNode(id, px, pz, rng() * Math.PI * 2, 0);
        worldProps.push(p);
        occupied.push({ x: px, z: pz, r: spec.colliderRadius + 0.08 });
        break;
      }
    }
  }

  // 3. Purposeful Zone-Scoped Clusters (strictly clear of walls, furniture & ground-level ramps!)
  for (const zone of (map.zoneSpawns || [])) {
    const [minX, maxX, minZ, maxZ] = zone.bounds;
    for (const [id, count] of zone.items) {
      const spec = PROP_CATALOG[id];
      if (!spec) continue;
      const rad = spec.colliderRadius;
      for (let k = 0; k < count; k++) {
        for (let attempt = 0; attempt < 36; attempt++) {
          const px = minX + rng() * (maxX - minX);
          const pz = minZ + rng() * (maxZ - minZ);
          if (isClear(px, pz, rad + 0.10)) {
            worldProps.push(createPropNode(id, px, pz, rng() * Math.PI * 2, 0));
            occupied.push({ x: px, z: pz, r: rad + 0.10 });
            break;
          }
        }
      }
    }
  }
}

function loadMap(idx) {
  currentMapIdx = idx;
  activeMap = MAPS[idx];
  buildMapEnvironment(activeMap);
  resetRun();
}

function resetRun() {
  if (reviewMusicTimerId !== null) {
    clearTimeout(reviewMusicTimerId);
    reviewMusicTimerId = null;
  }
  currentRadius = activeMap.startRadius;
  coreMesh.scale.setScalar(activeMap.startRadius);
  horizVel.set(0, 0, 0);
  verticalVel = 0;
  currentSupportY = 0;
  currentSurfaceKind = "floor";
  currentSurfaceLabel = "";
  currentSurfaceRamp = null;
  currentSurfaceFurniture = null;
  isUnderFurniture = false;
  underFurnitureName = "";
  underFurnitureClearance = 0;
  lastUnderClearance = 0;
  lastElevationBadgeText = "";
  if (elevationBadge) elevationBadge.classList.remove("show", "bridge", "ramp", "crown", "under");
  isGrounded = true;

  bumpCooldown = 0;
  softThudCooldown = 0;
  tooBigHintCooldown = 0;
  hitstopTimer = 0;
  dashCooldown = 0;
  dashActiveTimer = 0;
  dustEmitTimer = 0;
  skidDustTimer = 0;
  skidSfxCooldown = 0;
  pickupCombo = 0;
  pickupComboTimer = 0;
  discoverySfxCooldown = 0;
  envAudioTimer = 0;
  visitedSummits.clear();

  camYaw = 0;
  manualCamPauseTimer = 0;
  camOrbitFeedbackTimer = 0;
  camShake = 0;
  elevCamFactor = 0;
  camUnderDuck = 0;
  currentFov = CAM_MODES[camModeIdx].fov;
  camera.fov = currentFov;
  camera.updateProjectionMatrix();

  currentCheckpointIdx = 0;
  quotaReached = false;
  timeLeft = activeMap.durationSec;

  ballRoot.position.set(activeMap.spawn.x, currentRadius, activeMap.spawn.z);
  ballVisual.quaternion.identity();
  camPivot.copy(ballRoot.position);
  camLookAhead.set(0, 0, 0);

  if (typeof sfx.setEnvironmentState === "function") {
    sfx.setEnvironmentState({ elevated: false, underFurniture: false, progress: 0 });
  }

  populateMapProps(activeMap, runSeed + currentMapIdx * 97);
  updateHudSize();
  updateHudTimer();
  updateHudSpeedAndDash(0, getMaxSpeed());
  updateHudElevation();
  updateBeaconAndCompass(0);
}

// Map Selector UI on Start Screen
function renderMapPicker() {
  mapPickerEl.innerHTML = "";
  MAPS.forEach((m, idx) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "map-pill" + (idx === currentMapIdx ? " active" : "");
    btn.textContent = m.shortTitle;
    btn.addEventListener("click", () => {
      if (startBtn.disabled) return;
      loadMap(idx);
      renderMapPicker();
    });
    mapPickerEl.appendChild(btn);
  });
  const m = MAPS[currentMapIdx];
  mapBriefEl.innerHTML = `<strong>${m.title}</strong><br/>${m.subtitle}`;
}

// Floating Left-Thumb Joystick + Touchscreen Swipe-to-Orbit + Right-Click Orbit + ⟲/⟳ Buttons + Keyboard WASD & Q/E/J/L
const joy = { active: false, pointerId: -1, ox: 0, oy: 0, dx: 0, dy: 0, outX: 0, outY: 0, maxR: 76 };
const camDrag = { active: false, pointerId: -1, lastX: 0, lastY: 0, curX: 0, curY: 0, lastDelta: 0 };
const camTurnState = { leftHeld: false, leftPid: -1, rightHeld: false, rightPid: -1 };
const keys = new Set();

function triggerDash() {
  if (!roundActive || dashCooldown > 0) return;
  sfx.unlock();
  dashCooldown = DASH_COOLDOWN;
  dashActiveTimer = DASH_ACTIVE_DURATION;

  const steer = getSteerInput();
  const mag = Math.hypot(steer.x, steer.y);
  let dx = 0, dz = 0;
  if (mag > 0.08) {
    const fwdX = -Math.sin(camYaw);
    const fwdZ = -Math.cos(camYaw);
    const rgtX = Math.cos(camYaw);
    const rgtZ = -Math.sin(camYaw);
    dx = rgtX * steer.x - fwdX * steer.y;
    dz = rgtZ * steer.x - fwdZ * steer.y;
  } else if (horizVel.lengthSq() > 0.16) {
    dx = horizVel.x;
    dz = horizVel.z;
  } else {
    dx = -Math.sin(camYaw);
    dz = -Math.cos(camYaw);
  }
  const len = Math.hypot(dx, dz) || 1;
  const ux = dx / len, uz = dz / len;
  const boostSpd = Math.max(horizVel.length() + 2.35, getMaxSpeed() * 1.46);
  horizVel.set(ux * boostSpd, 0, uz * boostSpd);

  // Tactile dash burst feedback
  sfx.playDash();
  camShake = Math.min(1, camShake + 0.16);
  if (navigator.vibrate) navigator.vibrate(20);
  spawnBurst(
    ballRoot.position.x - ux * currentRadius * 0.8,
    ballRoot.position.y - currentRadius * 0.45,
    ballRoot.position.z - uz * currentRadius * 0.8,
    14,
    "dust",
    Math.max(0.85, currentRadius * 2.2)
  );
  spawnBurst(
    ballRoot.position.x - ux * currentRadius * 0.7,
    ballRoot.position.y,
    ballRoot.position.z - uz * currentRadius * 0.7,
    6,
    "pickup",
    Math.max(0.8, currentRadius * 1.8)
  );
}

dashBtn.addEventListener("pointerdown", (e) => {
  e.stopPropagation();
  e.preventDefault();
  triggerDash();
});

function bindCamTurnBtn(btn, isLeft) {
  if (!btn) return;
  const release = (e) => {
    const activePid = isLeft ? camTurnState.leftPid : camTurnState.rightPid;
    if (e && activePid !== -1 && e.pointerId !== activePid) return;
    if (isLeft) {
      camTurnState.leftHeld = false;
      camTurnState.leftPid = -1;
    } else {
      camTurnState.rightHeld = false;
      camTurnState.rightPid = -1;
    }
    btn.classList.remove("pressed");
  };
  btn.addEventListener("pointerdown", (e) => {
    e.stopPropagation();
    e.preventDefault();
    if (!roundActive) return;
    sfx.unlock();
    if (isLeft) {
      camTurnState.leftHeld = true;
      camTurnState.leftPid = e.pointerId;
    } else {
      camTurnState.rightHeld = true;
      camTurnState.rightPid = e.pointerId;
    }
    btn.classList.add("pressed");
    try { btn.setPointerCapture(e.pointerId); } catch (_) {}
  });
  btn.addEventListener("pointerup", release);
  btn.addEventListener("pointercancel", release);
  btn.addEventListener("lostpointercapture", release);
}
bindCamTurnBtn(camLeftBtn, true);
bindCamTurnBtn(camRightBtn, false);

window.addEventListener("keydown", (e) => {
  keys.add(e.code);
  if (e.code === "KeyC" && roundActive) camBtn.click();
  if (e.code === "KeyM" && !e.repeat && musicBtn) musicBtn.click();
  if (e.code === "KeyN" && !e.repeat && sfxBtn) sfxBtn.click();
  if ((e.code === "Space" || e.code === "ShiftLeft" || e.code === "ShiftRight") && roundActive && !e.repeat) {
    e.preventDefault();
    triggerDash();
  }
});
window.addEventListener("keyup", (e) => keys.delete(e.code));
window.addEventListener("blur", () => {
  keys.clear();
  releaseAllPointers();
});

threeCanvas.addEventListener("contextmenu", (e) => e.preventDefault());
wrapEl.addEventListener("contextmenu", (e) => e.preventDefault());

threeCanvas.addEventListener("pointerdown", (e) => {
  if (!roundActive) return;
  const rect = wrapEl.getBoundingClientRect();
  const lx = e.clientX - rect.left;
  const ly = e.clientY - rect.top;
  const nx = lx / Math.max(1, rect.width);
  const ny = ly / Math.max(1, rect.height);

  // 1. Desktop Right-Click drag anywhere orbits camera freely
  if (e.pointerType === "mouse" && e.button === 2) {
    if (!camDrag.active) {
      camDrag.active = true;
      camDrag.pointerId = e.pointerId;
      camDrag.lastX = e.clientX;
      camDrag.lastY = e.clientY;
      camDrag.curX = lx;
      camDrag.curY = ly;
      camDrag.lastDelta = 0;
      try { threeCanvas.setPointerCapture(e.pointerId); } catch (_) {}
    }
    return;
  }

  // Ignore touches right inside the top HUD dial strip unless a 2nd finger is orbiting
  if (ny < 0.11 && !joy.active) return;

  // 2. If rolling joystick is already held, a 2nd finger ALWAYS orbits the camera!
  //    Otherwise, upper-half or right-side playfield swipe orbits the camera,
  //    while bottom-left playfield triggers the floating rolling joystick!
  const isOrbitZone = joy.active || ny < 0.45 || nx > 0.62;
  if (isOrbitZone) {
    if (!camDrag.active) {
      camDrag.active = true;
      camDrag.pointerId = e.pointerId;
      camDrag.lastX = e.clientX;
      camDrag.lastY = e.clientY;
      camDrag.curX = lx;
      camDrag.curY = ly;
      camDrag.lastDelta = 0;
      try { threeCanvas.setPointerCapture(e.pointerId); } catch (_) {}
    }
    return;
  }

  // 3. Left/bottom-left rolling joystick
  if (!joy.active) {
    joy.active = true;
    joy.pointerId = e.pointerId;
    joy.ox = lx;
    joy.oy = ly;
    joy.dx = 0;
    joy.dy = 0;
    joy.outX = 0;
    joy.outY = 0;
    try { threeCanvas.setPointerCapture(e.pointerId); } catch (_) {}
  }
});

threeCanvas.addEventListener("pointermove", (e) => {
  if (joy.active && e.pointerId === joy.pointerId) {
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
    if (norm < 0.08) {
      joy.outX = 0;
      joy.outY = 0;
    } else {
      const scaled = (norm - 0.08) / 0.92;
      joy.outX = (dx / (dist || 1)) * scaled;
      joy.outY = (dy / (dist || 1)) * scaled;
    }
    return;
  }

  if (camDrag.active && e.pointerId === camDrag.pointerId) {
    const dx = e.clientX - camDrag.lastX;
    camDrag.lastX = e.clientX;
    camDrag.lastY = e.clientY;
    const rect = wrapEl.getBoundingClientRect();
    camDrag.curX = e.clientX - rect.left;
    camDrag.curY = e.clientY - rect.top;
    camDrag.lastDelta = dx;

    // Smooth 360° camera orbit: swipe right looks right (decreases camYaw)
    const sens = e.pointerType === "mouse" ? 0.0068 : 0.0086;
    camYaw -= dx * sens;
    manualCamPauseTimer = MANUAL_CAM_PAUSE;
    camOrbitFeedbackTimer = 0.25;
  }
});

function releaseJoy(e) {
  if (!joy.active || (e && e.pointerId !== joy.pointerId)) return;
  joy.active = false;
  joy.pointerId = -1;
  joy.dx = 0; joy.dy = 0; joy.outX = 0; joy.outY = 0;
}

function releaseCamDrag(e) {
  if (!camDrag.active || (e && e.pointerId !== camDrag.pointerId)) return;
  camDrag.active = false;
  camDrag.pointerId = -1;
  camDrag.lastDelta = 0;
}

function releaseAllPointers() {
  releaseJoy();
  releaseCamDrag();
  camTurnState.leftHeld = false;
  camTurnState.leftPid = -1;
  camTurnState.rightHeld = false;
  camTurnState.rightPid = -1;
  if (camLeftBtn) camLeftBtn.classList.remove("pressed");
  if (camRightBtn) camRightBtn.classList.remove("pressed");
}

function handlePointerEnd(e) {
  releaseJoy(e);
  releaseCamDrag(e);
}
threeCanvas.addEventListener("pointerup", handlePointerEnd);
threeCanvas.addEventListener("pointercancel", handlePointerEnd);

function drawJoystick() {
  joyCtx.clearRect(0, 0, joyCanvas.width, joyCanvas.height);
  if (!roundActive) return;

  // Subtle camera orbit arc feedback while swiping on touchscreen / right-click dragging
  if (camDrag.active || camOrbitFeedbackTimer > 0) {
    const alpha = camDrag.active ? 0.65 : Math.min(0.65, camOrbitFeedbackTimer * 2.6);
    const ox = Math.max(48, Math.min(joyCanvas.width - 48, camDrag.curX || joyCanvas.width * 0.5));
    const oy = Math.max(115, Math.min(joyCanvas.height - 130, camDrag.curY || joyCanvas.height * 0.36));
    joyCtx.save();
    joyCtx.strokeStyle = `rgba(0, 242, 224, ${alpha.toFixed(2)})`;
    joyCtx.lineWidth = 3;
    joyCtx.beginPath();
    joyCtx.arc(ox, oy, 26, Math.PI * 1.15, Math.PI * 1.85);
    joyCtx.stroke();
    joyCtx.beginPath();
    joyCtx.arc(ox, oy, 26, Math.PI * 0.15, Math.PI * 0.85);
    joyCtx.stroke();
    joyCtx.restore();
  }

  if (!joy.active) {
    const hx = joyCanvas.width * 0.24;
    const hy = joyCanvas.height * 0.80;
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 36, 0, Math.PI * 2);
    joyCtx.strokeStyle = "rgba(255,255,255,0.16)";
    joyCtx.lineWidth = 3;
    joyCtx.stroke();
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 9, 0, Math.PI * 2);
    joyCtx.fillStyle = "rgba(255,255,255,0.20)";
    joyCtx.fill();
    return;
  }

  joyCtx.beginPath();
  joyCtx.arc(joy.ox, joy.oy, joy.maxR, 0, Math.PI * 2);
  joyCtx.fillStyle = "rgba(12, 10, 26, 0.30)";
  joyCtx.fill();
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.86)";
  joyCtx.lineWidth = 3;
  joyCtx.stroke();

  const kx = joy.ox + joy.dx;
  const ky = joy.oy + joy.dy;
  joyCtx.beginPath();
  joyCtx.moveTo(joy.ox, joy.oy);
  joyCtx.lineTo(kx, ky);
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.84)";
  joyCtx.lineWidth = 3;
  joyCtx.stroke();

  joyCtx.beginPath();
  joyCtx.arc(kx, ky, 23, 0, Math.PI * 2);
  joyCtx.fillStyle = "rgba(255, 56, 143, 0.90)";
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

const _surfaceInfo = { kind: "floor", label: "", ramp: null, furniture: null };

function getClimbSurfaceLabel(visual, isBridge) {
  if (isBridge) return visual === "ruler" ? "RULER BRIDGE" : "SKY-BRIDGE";
  switch (visual) {
    case "escalator": return "MALL ESCALATOR";
    case "skateboard": return "SKATEBOARD CLIMB";
    case "book_steps": return "BOOK STEPS";
    case "binder": return "BINDER RAMP";
    case "ironing_board": return "IRONING BOARD";
    case "pallet": return "PALLET RAMP";
    default: return "CLIMB";
  }
}

function getFurnitureSurfaceLabel(type, height = 0) {
  if (type === "display_pyramid") {
    if (height >= 1.02) return "PYRAMID CROWN";
    if (height >= 0.64) return "PYRAMID TIER 2";
    return "PYRAMID TIER 1";
  }
  if (type === "mall_balcony") return "2F MALL BALCONY";
  if (type === "mall_planter") return "MALL PLANTER";
  if (type === "storefront_arch") return "STOREFRONT ARCH";
  if (type === "loft_bed") return "LOFT BED";
  if (type === "conference_table") return "BOARDROOM TABLE";
  if (type === "mall_arch_kiosk") return "MALL KIOSK ROOF";
  if (type === "drafting_table") return "WORKTABLE";
  if (type === "kitchen_island") return "KITCHEN ISLAND";
  if (type === "study_desk") return "STUDY DESK";
  if (type === "kitchen_counter") return "COUNTERTOP";
  if (type === "file_cabinet") return "FILE TOWER";
  if (type === "coffee_table") return "COFFEE TABLE";
  if (type === "dining_table") return "DINING TABLE";
  if (type === "tv_stand") return "TV CONSOLE";
  return "DESKTOP";
}

function getUnderFurnitureLabel(f) {
  switch (f.type) {
    case "mall_balcony": return "2F MALL BALCONY";
    case "loft_bed": return "LOFT BED";
    case "conference_table": return "BOARDROOM TABLE";
    case "mall_arch_kiosk": return "MALL KIOSK";
    case "drafting_table": return "WORKTABLE";
    case "study_desk": return "STUDY DESK";
    case "dining_table": return "DINING TABLE";
    case "coffee_table": return "COFFEE TABLE";
    default: return (FURN_SHORT_LABELS[f.type] || f.name || "FURNITURE").toUpperCase();
  }
}

// Compute elevated surface height under (x, z) given ballBottom = ballY - currentRadius
function getGroundY(x, z, ballBottom, surfaceOut = null) {
  let gy = 0.0;
  let kind = "floor";
  let label = "";
  let hitRamp = null;
  let hitFurniture = null;
  const ballTopEst = ballBottom + currentRadius * 2;
  // Scale natural step-up margin with ball size so giant Katamaris smoothly roll onto ankle-high furniture!
  const climbMargin = Math.max(0.24, currentRadius * 0.86);

  // 1. Natural Sculpted Climbs, Escalators & Horizontal Wooden Yardstick Sky-Bridges
  for (const r of activeRamps) {
    if (r.isBridge) {
      if (Math.abs(x - r.x) <= r.halfW + 0.08 && Math.abs(z - r.z) <= r.halfD + 0.08) {
        // Support only when near/above bridge deck so players roll freely UNDERNEATH on the floor!
        if (ballBottom >= r.lowY - 0.22 && r.lowY > gy) {
          gy = r.lowY;
          kind = "bridge";
          label = getClimbSurfaceLabel(r.visual, true);
          hitRamp = r;
          hitFurniture = null;
        }
      }
      continue;
    }

    if (Math.abs(x - r.x) <= r.halfW + 0.10 && Math.abs(z - r.z) <= r.halfD + 0.10) {
      let t = 0;
      if (r.axis === "-z") t = (r.z + r.halfD - z) / r.d;
      else if (r.axis === "+z") t = (z - (r.z - r.halfD)) / r.d;
      else if (r.axis === "-x") t = (r.x + r.halfW - x) / r.w;
      else t = (x - (r.x - r.halfW)) / r.w;
      t = Math.max(0, Math.min(1, t));
      const ry = r.lowY + t * (r.highY - r.lowY);
      if (ballBottom >= ry - Math.max(0.24, currentRadius * 0.55) && ry > gy) {
        gy = ry;
        kind = "ramp";
        label = getClimbSurfaceLabel(r.visual, false);
        hitRamp = r;
        hitFurniture = null;
      }
    }
  }

  // 2. Climbable Furniture Tabletops & Multi-Tier Stepped Landmarks
  for (const f of activeFurniture) {
    if (f.attached || !f.climbable) continue;
    // Never snap onto tabletop while rolling cleanly underneath an open-leg furniture piece!
    const uc = f.spec.underClearance || 0;
    if (uc > 0 && ballTopEst <= uc + 0.02 && ballBottom < 0.14) continue;

    const dx = x - f.x;
    const dz = z - f.z;
    const lx = dx * f.cosY - dz * f.sinY;
    const lz = dx * f.sinY + dz * f.cosY;

    if (f.steppedTiers && f.steppedTiers.length > 0) {
      // Check tiers from highest to lowest; smooth 0.12m chamfer lets players glide Tier 1 -> Tier 2 -> Tier 3 effortlessly!
      for (let ti = f.steppedTiers.length - 1; ti >= 0; ti--) {
        const tier = f.steppedTiers[ti];
        const edgeDist = Math.max(Math.abs(lx) - tier.halfW, Math.abs(lz) - tier.halfD);
        if (edgeDist <= 0.06) {
          const prevH = ti > 0 ? f.steppedTiers[ti - 1].h : 0;
          const minRequiredY = ti === 0 ? tier.h - climbMargin : Math.min(tier.h - climbMargin, prevH - 0.10);
          if (ballBottom >= minRequiredY && tier.h >= gy) {
            gy = tier.h;
            kind = "furniture";
            label = getFurnitureSurfaceLabel(f.type, tier.h);
            hitRamp = null;
            hitFurniture = f;
          }
          break;
        } else if (ti > 0 && edgeDist < 0.18) {
          const prevH = f.steppedTiers[ti - 1].h;
          if (ballBottom >= prevH - 0.10) {
            const rampT = 1.0 - (edgeDist - 0.06) / 0.12;
            const smoothY = prevH + rampT * (tier.h - prevH);
            if (smoothY >= gy) {
              gy = smoothY;
              kind = "furniture";
              label = getFurnitureSurfaceLabel(f.type, smoothY);
              hitRamp = null;
              hitFurniture = f;
            }
            break;
          }
        }
      }
      continue;
    }

    if (Math.abs(lx) <= f.halfW + 0.08 && Math.abs(lz) <= f.halfD + 0.08) {
      if (ballBottom >= f.topY - climbMargin && f.topY >= gy) {
        gy = f.topY;
        kind = "furniture";
        label = getFurnitureSurfaceLabel(f.type, f.topY);
        hitRamp = null;
        hitFurniture = f;
      }
    }
  }

  if (surfaceOut) {
    surfaceOut.kind = kind;
    surfaceOut.label = label;
    surfaceOut.ramp = hitRamp;
    surfaceOut.furniture = hitFurniture;
  }
  return gy;
}

// Smart Normal-Velocity Impact Handler (0 loss on cruising bumps & too-big props; scatter ONLY on Dash slams & Patrol Bots!)
function handleSmartImpact(nx, nz, impactInto, canScatter = true, customTitle = null, customQuip = null, maxScatter = 1) {
  if (impactInto <= 0.02) return;

  const tx = horizVel.x + nx * impactInto;
  const tz = horizVel.z + nz * impactInto;
  const contactX = ballRoot.position.x - nx * currentRadius;
  const contactZ = ballRoot.position.z - nz * currentRadius;
  const slamMin = getSlamImpactMin();

  // Tier 1: Slow / glancing brush (< 2.2 m/s into surface) -> buttery slide, ZERO loss!
  if (impactInto < BRUSH_IMPACT_MAX) {
    horizVel.set(tx, 0, tz);
    if (impactInto > 0.65 && softThudCooldown <= 0) {
      softThudCooldown = 0.25;
      sfx.playBump("soft");
    }
    return;
  }

  // Tier 2: Cruising bump (< slamMin) OR soft rubbery nudge (!canScatter on too-big props) -> ZERO scatter!
  if (!canScatter || impactInto < slamMin) {
    if (bumpCooldown > 0) {
      horizVel.set(tx, 0, tz);
      return;
    }
    bumpCooldown = 0.24;
    const bounce = Math.min(3.4, Math.max(1.35, impactInto * 0.52));
    horizVel.set(nx * bounce + tx * 0.58, 0, nz * bounce + tz * 0.58);
    camShake = Math.min(1, camShake + 0.18);
    if (navigator.vibrate) navigator.vibrate(14);
    sfx.playBump("medium");
    spawnBurst(contactX, ballRoot.position.y, contactZ, 6, "dust", Math.max(0.75, currentRadius * 1.8));
    if (customTitle) {
      showTicker(customTitle, customQuip || "Grow bigger to roll it up!", "#ffeb40");
    }
    return;
  }

  // Tier 3: Full-speed Dash slam (>= slamMin) or Patrol Bot hit -> 45ms hitstop + sparks + 1 item scatter (1-2 for bots)!
  if (bumpCooldown > 0) {
    horizVel.set(tx, 0, tz);
    return;
  }
  bumpCooldown = 0.44;
  hitstopTimer = HITSTOP_DURATION;

  const bounce = Math.min(5.2, Math.max(2.3, impactInto * 0.64));
  horizVel.set(nx * bounce + tx * 0.28, 0, nz * bounce + tz * 0.28);
  camShake = Math.min(1, camShake + 0.48);
  spawnBurst(contactX, ballRoot.position.y, contactZ, 14, "spark", Math.max(0.85, currentRadius * 2.0));

  if (canScatter && attachedProps.length > 0) {
    const dropCount = (maxScatter >= 2 && impactInto >= slamMin + 0.7 && attachedProps.length >= 2) ? 2 : 1;
    let popped = 0;
    for (let i = 0; i < dropCount && attachedProps.length > 0; i++) {
      const loose = attachedProps.pop();
      loose.attached = false;
      loose.popCooldown = 1.45;
      propsGroup.attach(loose.node);

      const ex = nx + (Math.random() - 0.5) * 1.15;
      const ez = nz + (Math.random() - 0.5) * 1.15;
      const elen = Math.hypot(ex, ez) || 1;
      const ux = ex / elen, uz = ez / elen;
      loose.node.position.set(
        ballRoot.position.x + ux * currentRadius * 0.9,
        ballRoot.position.y + 0.14,
        ballRoot.position.z + uz * currentRadius * 0.9
      );
      loose.flying = true;
      const hSpd = 2.8 + Math.random() * 1.8;
      loose.flyVel.set(ux * hSpd, 3.4 + Math.random() * 1.6, uz * hSpd);
      loose.flySpin.set((Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10);

      const vol = Math.max(Math.pow(activeMap.startRadius, 3), Math.pow(currentRadius, 3) - loose.spec.growthVolume * 0.85);
      currentRadius = Math.cbrt(vol);
      totalRolledCount = Math.max(0, totalRolledCount - 1);
      popped++;
    }
    ballRoot.position.y = Math.max(ballRoot.position.y, currentSupportY + currentRadius);
    if (navigator.vibrate) navigator.vibrate(45);
    sfx.playBump("heavy");
    const plural = popped > 1 ? "ITEMS" : "ITEM";
    showTicker(
      customTitle || `CRUNCH! -${popped} ${plural} KNOCKED LOOSE!`,
      customQuip || "Watch out for full-speed Dash slams & Patrol Bots!",
      "#ff4769"
    );
    updateHudSize();
  } else {
    if (navigator.vibrate) navigator.vibrate(26);
    sfx.playBump("heavy");
    if (customTitle) {
      showTicker(customTitle, customQuip || "Grow bigger to roll it up!", "#ff4769");
    }
  }
}

function resolveOuterWalls() {
  const limit = activeMap.halfSize - currentRadius - 0.08;
  if (ballRoot.position.x < -limit) {
    ballRoot.position.x = -limit;
    const into = -horizVel.x;
    if (into > 0) handleSmartImpact(1, 0, into, true);
  } else if (ballRoot.position.x > limit) {
    ballRoot.position.x = limit;
    const into = horizVel.x;
    if (into > 0) handleSmartImpact(-1, 0, into, true);
  }
  if (ballRoot.position.z < -limit) {
    ballRoot.position.z = -limit;
    const into = -horizVel.z;
    if (into > 0) handleSmartImpact(0, 1, into, true);
  } else if (ballRoot.position.z > limit) {
    ballRoot.position.z = limit;
    const into = horizVel.z;
    if (into > 0) handleSmartImpact(0, -1, into, true);
  }
}

function resolveInteriorWalls() {
  const r = currentRadius;
  for (const w of interiorColliders) {
    const bx = ballRoot.position.x;
    const bz = ballRoot.position.z;
    const closestX = Math.max(w.minX, Math.min(bx, w.maxX));
    const closestZ = Math.max(w.minZ, Math.min(bz, w.maxZ));
    const dx = bx - closestX;
    const dz = bz - closestZ;
    const distSq = dx * dx + dz * dz;
    if (distSq < r * r) {
      let nx = 0, nz = 0, pen = 0;
      if (distSq > 1e-6) {
        const dist = Math.sqrt(distSq);
        nx = dx / dist;
        nz = dz / dist;
        pen = r - dist;
      } else {
        const dl = Math.abs(bx - w.minX);
        const dr = Math.abs(w.maxX - bx);
        const dt = Math.abs(bz - w.minZ);
        const db = Math.abs(w.maxZ - bz);
        const m = Math.min(dl, dr, dt, db);
        if (m === dl) { nx = -1; pen = dl + r; }
        else if (m === dr) { nx = 1; pen = dr + r; }
        else if (m === dt) { nz = -1; pen = dt + r; }
        else { nz = 1; pen = db + r; }
      }
      ballRoot.position.x += nx * (pen + 0.005);
      ballRoot.position.z += nz * (pen + 0.005);
      const into = -(horizVel.x * nx + horizVel.z * nz);
      if (into > 0) handleSmartImpact(nx, nz, into, true);
    }
  }
}

function absorbFurniture(f) {
  f.attached = true;
  f.shakeTimer = 0;
  f.node.rotation.set(0, f.yaw, 0);
  if (f.shadowMesh) f.shadowMesh.visible = false;
  ballVisual.attach(f.node);

  const dir = f.node.position.clone();
  if (dir.lengthSq() < 0.001) dir.set(Math.random() - 0.5, 0.5, Math.random() - 0.5);
  dir.normalize();
  f.node.position.copy(dir.multiplyScalar(currentRadius * 0.72));
  f.popScaleAnim = 1.0;

  // Release any unattached props resting on top, hosted on shelves, or hidden underneath this furniture!
  for (const p of worldProps) {
    if (p.attached || p.flying) continue;
    const isTopOrShelf = p.surfaceY >= 0.05 || p.shelfHost;
    if (!isTopOrShelf && !p.underHost) continue;
    const pdx = p.node.position.x - f.x;
    const pdz = p.node.position.z - f.z;
    const plx = pdx * f.cosY - pdz * f.sinY;
    const plz = pdx * f.sinY + pdz * f.cosY;
    if (Math.abs(plx) <= f.halfW + 0.25 && Math.abs(plz) <= f.halfD + 0.25) {
      if (p.underHost) {
        p.underHost = false;
      }
      if (isTopOrShelf) {
        p.flying = true;
        p.shakenDrop = true;
        p.shakenHost = null;
        p.shelfHost = false;
        p.surfaceY = 0;
        if (p.shadowMesh) p.shadowMesh.visible = false;
        p.flyVel.set((Math.random() - 0.5) * 1.2, 0.8, (Math.random() - 0.5) * 1.2);
        p.flySpin.set((Math.random() - 0.5) * 5, (Math.random() - 0.5) * 5, (Math.random() - 0.5) * 5);
      }
    }
  }

  totalRolledCount++;
  const vol = Math.pow(currentRadius, 3) + f.growthVolume;
  currentRadius = Math.min(MAX_RADIUS, Math.cbrt(vol));
  ballRoot.position.y = Math.max(ballRoot.position.y, currentSupportY + currentRadius);

  pickupCombo = Math.min(12, pickupCombo + 2);
  pickupComboTimer = 1.35;
  if (navigator.vibrate) navigator.vibrate(28);
  sfx.playPickup(4, inferMaterialTag(f.type, 4), pickupCombo);
  camShake = Math.min(1, camShake + 0.36);
  spawnBurst(ballRoot.position.x, ballRoot.position.y, ballRoot.position.z, 14, "pickup", Math.max(1.2, currentRadius * 1.5));

  const quip = f.quips[Math.floor(Math.random() * f.quips.length)];
  showTicker(`+ ROLLED UP ${f.name.toUpperCase()}!`, quip, "#ffeb40");
  updateHudSize();
  checkQuotaReached();
}

function getShortFurnLabel(f) {
  return FURN_SHORT_LABELS[f.type] || f.name;
}

// Dynamic Furniture Bump-to-Shake & Under-Stash Flush: jolt furniture, drop tabletop/shelf loot,
// AND flush 2-4 hidden underHost props out onto the open floor when too big to crawl underneath!
function shakeFurniture(f, nx, nz, impactInto, isDashing) {
  f.shakeCooldown = SHAKE_COOLDOWN_SEC;
  f.shakeTimer = SHAKE_ANIM_DURATION;
  f.shakeDirX = -nx;
  f.shakeDirZ = -nz;

  // Dust puff at impact contact and along furniture top edge
  const contactX = ballRoot.position.x - nx * currentRadius;
  const contactZ = ballRoot.position.z - nz * currentRadius;
  spawnBurst(contactX, Math.min(f.topY, ballRoot.position.y + 0.08), contactZ, 7, "dust", Math.max(0.85, currentRadius * 2.0));
  spawnBurst(
    f.x + nx * Math.min(f.worldHalfW, f.worldHalfD) * 0.65,
    Math.min(f.topY + 0.04, 1.35),
    f.z + nz * Math.min(f.worldHalfW, f.worldHalfD) * 0.65,
    5,
    "dust",
    0.95
  );
  camShake = Math.min(1, camShake + (isDashing ? 0.22 : 0.14));
  if (navigator.vibrate) navigator.vibrate(isDashing ? 22 : 14);

  const diam = currentRadius * 2;
  const tooBigForUnder = f.underClearance > 0 && diam > f.underClearance;

  // Gather unattached, non-flying props resting ON TOP / ON SHELVES, plus trapped underHost stashes when too big!
  const topCandidates = [];
  const underCandidates = [];
  for (let i = 0, len = worldProps.length; i < len; i++) {
    const p = worldProps[i];
    if (p.attached || p.flying) continue;
    const isTopOrShelf = p.surfaceY > 0.1 || p.shelfHost;
    const isTrappedUnder = tooBigForUnder && p.underHost;
    if (!isTopOrShelf && !isTrappedUnder) continue;

    const pdx = p.node.position.x - f.x;
    const pdz = p.node.position.z - f.z;
    const plx = pdx * f.cosY - pdz * f.sinY;
    const plz = pdx * f.sinY + pdz * f.cosY;
    if (Math.abs(plx) <= f.halfW + 0.25 && Math.abs(plz) <= f.halfD + 0.25) {
      const bdx = p.node.position.x - ballRoot.position.x;
      const bdz = p.node.position.z - ballRoot.position.z;
      const entry = { p, plx, plz, distSq: bdx * bdx + bdz * bdz };
      if (isTopOrShelf) topCandidates.push(entry);
      else underCandidates.push(entry);
    }
  }

  const maxTopLaunch = isDashing ? 4 : (impactInto >= 2.5 ? 3 : (impactInto >= 1.85 ? 2 : 1));
  const topLaunchCount = Math.min(topCandidates.length, maxTopLaunch);
  const maxUnderFlush = isDashing ? 4 : (impactInto >= 2.2 ? 3 : 2);
  const underFlushCount = Math.min(underCandidates.length, maxUnderFlush);
  const totalLaunched = topLaunchCount + underFlushCount;

  if (typeof sfx.playFurnitureShake === "function") {
    sfx.playFurnitureShake(totalLaunched);
  } else {
    sfx.playBump("medium");
  }

  if (totalLaunched === 0) return 0;

  // Closest props to the side the player bumped tumble / flush out first!
  topCandidates.sort((a, b) => a.distSq - b.distSq);
  underCandidates.sort((a, b) => a.distSq - b.distSq);

  const launchProp = ({ p, plx, plz }, k, groupCount, isUnderFlush) => {
    // Blend outward furniture normal toward the player + subtle fan spread so items scatter cleanly
    const toPx = ballRoot.position.x - p.node.position.x;
    const toPz = ballRoot.position.z - p.node.position.z;
    const toPLen = Math.hypot(toPx, toPz) || 1;
    let dx = nx * 0.65 + (toPx / toPLen) * 0.35;
    let dz = nz * 0.65 + (toPz / toPLen) * 0.35;
    const dLen = Math.hypot(dx, dz) || 1;
    dx /= dLen;
    dz /= dLen;

    const fanAng = (k - (groupCount - 1) * 0.5) * 0.34 + (Math.random() - 0.5) * 0.14;
    const cosF = Math.cos(fanAng);
    const sinF = Math.sin(fanAng);
    const ux = dx * cosF - dz * sinF;
    const uz = dx * sinF + dz * cosF;

    // Compute local distance from prop to furniture exit edge along (ux, uz) so arc clears cleanly!
    const lux = ux * f.cosY - uz * f.sinY;
    const luz = ux * f.sinY + uz * f.cosY;
    let distToEdge = 0.45;
    const txEdge = Math.abs(lux) > 0.05 ? ((lux > 0 ? f.halfW : -f.halfW) - plx) / lux : 99;
    const tzEdge = Math.abs(luz) > 0.05 ? ((luz > 0 ? f.halfD : -f.halfD) - plz) / luz : 99;
    const rawEdge = Math.min(txEdge > 0 ? txEdge : 99, tzEdge > 0 ? tzEdge : 99);
    if (rawEdge < 5.0) distToEdge = Math.max(0.10, rawEdge);

    // Parabolic trajectory: clear edge + land cleanly on open floor near player
    const vy = isUnderFlush ? (1.70 + Math.random() * 0.65) : (2.45 + Math.random() * 1.15);
    const y0 = isUnderFlush ? 0.04 : Math.max(0.15, p.node.position.y - p.spec.yOffset);
    const tFlight = (vy + Math.sqrt(vy * vy + 2 * 16.5 * y0)) / 16.5;
    const extraClear = isUnderFlush ? 0.62 : 0.48;
    const desiredDist = distToEdge + extraClear + Math.random() * 0.42 + p.spec.colliderRadius;
    const hSpd = Math.min(5.2, Math.max(1.75, desiredDist / Math.max(0.22, tFlight)));

    p.flying = true;
    p.shakenDrop = true;
    p.shakenHost = f;
    p.shelfHost = false;
    p.underHost = false;
    p.surfaceY = 0;
    p.popCooldown = 0.12;
    if (p.shadowMesh) p.shadowMesh.visible = false;
    p.flyVel.set(ux * hSpd, vy, uz * hSpd);
    p.flySpin.set((Math.random() - 0.5) * 9, (Math.random() - 0.5) * 9, (Math.random() - 0.5) * 9);

    spawnBurst(p.node.position.x, p.node.position.y + 0.06, p.node.position.z, isUnderFlush ? 4 : 3, isUnderFlush ? "gold" : "pickup", 0.78);
  };

  for (let k = 0; k < topLaunchCount; k++) {
    launchProp(topCandidates[k], k, topLaunchCount, false);
  }
  for (let k = 0; k < underFlushCount; k++) {
    launchProp(underCandidates[k], k, underFlushCount, true);
  }

  const label = getShortFurnLabel(f);
  const noun = totalLaunched === 1 ? "item" : "items";
  if (underFlushCount > 0 && topLaunchCount === 0) {
    showTicker(
      `FLUSHED! ${underFlushCount} hidden ${underFlushCount === 1 ? "stash" : "stashes"} slid from under ${label}!`,
      "Too big to crawl under? Bumping tables flushes hidden floor loot right out!",
      "#ffeb40"
    );
  } else if (underFlushCount > 0) {
    showTicker(
      `SHAKEN & FLUSHED! ${totalLaunched} ${noun} popped out of ${label}!`,
      "Top loot dropped AND hidden under-stashes flushed onto the floor!",
      "#ffeb40"
    );
  } else {
    showTicker(
      `SHAKEN! -${topLaunchCount} ${noun} tumbled off ${label}!`,
      isDashing ? "MEGA SHAKE! Sweep 'em up off the floor!" : "Roll 'em up! Dash into furniture to shake up to 4 items loose!",
      "#ffeb40"
    );
  }
  return totalLaunched;
}

// Ensure a shaken prop landing on the floor never ends up trapped underneath its furniture footprint
function pushPropClearOfFurniture(p, wallLim) {
  const rad = p.spec.colliderRadius + 0.14;
  for (const f of activeFurniture) {
    if (f.attached || f.topY < 0.25 || f.type === "storefront_arch") continue;
    const dx = p.node.position.x - f.x;
    const dz = p.node.position.z - f.z;
    const lx = dx * f.cosY - dz * f.sinY;
    const lz = dx * f.sinY + dz * f.cosY;
    if (Math.abs(lx) < f.halfW + rad && Math.abs(lz) < f.halfD + rad) {
      const penX = (f.halfW + rad) - Math.abs(lx);
      const penZ = (f.halfD + rad) - Math.abs(lz);
      let nlx = lx, nlz = lz;
      if (penX < penZ) nlx = (lx >= 0 ? 1 : -1) * (f.halfW + rad);
      else nlz = (lz >= 0 ? 1 : -1) * (f.halfD + rad);
      const wx = f.x + nlx * f.cosY + nlz * f.sinY;
      const wz = f.z - nlx * f.sinY + nlz * f.cosY;
      p.node.position.x = Math.max(-wallLim, Math.min(wallLim, wx));
      p.node.position.z = Math.max(-wallLim, Math.min(wallLim, wz));
    }
  }
}

function isOnRampToSurface(x, z, r, targetTopY, ballBottom) {
  for (const rp of activeRamps) {
    if (rp.highY < targetTopY - 0.08) continue;
    if (ballBottom < rp.lowY - 0.18) continue;
    if (Math.abs(x - rp.x) <= rp.halfW + r + 0.14 && Math.abs(z - rp.z) <= rp.halfD + r + 0.14) {
      return true;
    }
  }
  return false;
}

function resolveFurnitureCollisions(dt) {
  let r = currentRadius;
  let diam = r * 2;
  let ballBottom = ballRoot.position.y - r;
  let ballTop = ballRoot.position.y + r;
  let underFurn = null;

  for (const f of activeFurniture) {
    if (f.popScaleAnim > 0) {
      f.popScaleAnim = Math.max(0, f.popScaleAnim - dt * 5.0);
      f.node.scale.setScalar(1.0 + Math.sin(f.popScaleAnim * Math.PI) * 0.22);
    }
    if (f.shakeCooldown > 0) {
      f.shakeCooldown = Math.max(0, f.shakeCooldown - dt);
    }
    if (!f.attached && f.shakeTimer > 0) {
      f.shakeTimer = Math.max(0, f.shakeTimer - dt);
      if (f.shakeTimer > 0) {
        const t = f.shakeTimer / SHAKE_ANIM_DURATION;
        const osc = Math.sin(t * Math.PI * 6.0) * t;
        const crossOsc = Math.cos(t * Math.PI * 5.0) * t;
        f.node.position.set(
          f.x + f.shakeDirX * osc * 0.055 - f.shakeDirZ * crossOsc * 0.025,
          f.spec.h / 2 + Math.abs(osc) * 0.028,
          f.z + f.shakeDirZ * osc * 0.055 + f.shakeDirX * crossOsc * 0.025
        );
        f.node.rotation.set(
          osc * 0.06 * f.shakeDirZ,
          f.yaw + osc * 0.032,
          -osc * 0.06 * f.shakeDirX
        );
      } else {
        f.node.position.set(f.x, f.spec.h / 2, f.z);
        f.node.rotation.set(0, f.yaw, 0);
      }
    }
    if (f.attached) continue;

    // Transform ball center into furniture local frame
    const dx = ballRoot.position.x - f.x;
    const dz = ballRoot.position.z - f.z;
    const lx = dx * f.cosY - dz * f.sinY;
    const lz = dx * f.sinY + dz * f.cosY;

    // Visually honest furniture roll-up (PICKUP_RATIO = 1.02 + generous +0.08 reach for skinny lamps/plants/cabinets!)
    if (roundActive && diam * PICKUP_RATIO >= f.rollableSize && ballBottom < f.topY + 0.35) {
      const cX = Math.max(-f.halfW, Math.min(lx, f.halfW));
      const cZ = Math.max(-f.halfD, Math.min(lz, f.halfD));
      const eatR = r + 0.08;
      if ((lx - cX) * (lx - cX) + (lz - cZ) * (lz - cZ) < eatR * eatR) {
        absorbFurniture(f);
        r = currentRadius;
        diam = r * 2;
        ballBottom = ballRoot.position.y - r;
        ballTop = ballRoot.position.y + r;
        continue;
      }
    }

    const uc = f.spec.underClearance || 0;

    // OPEN MALL STOREFRONT PORTAL (storefront_arch): breeze freely through the wide 2.6m shop doorway
    // with ZERO camera duck; collide only with the twin outer tiled side pillars!
    if (f.type === "storefront_arch" && uc > 0 && ballTop <= uc + 0.05 && ballBottom < 0.35) {
      const pillarHalfW = 0.20;
      const pillarHalfD = f.halfD;
      const pillarCenter = lx >= 0 ? (f.halfW - pillarHalfW) : -(f.halfW - pillarHalfW);
      const plx = lx - pillarCenter;
      const cpx = Math.max(-pillarHalfW, Math.min(plx, pillarHalfW));
      const cpz = Math.max(-pillarHalfD, Math.min(lz, pillarHalfD));
      const pdx = plx - cpx;
      const pdz = lz - cpz;
      const pDistSq = pdx * pdx + pdz * pdz;
      if (pDistSq < r * r) {
        let lnx = 0, lnz = 0, pen = 0;
        if (pDistSq > 1e-6) {
          const dist = Math.sqrt(pDistSq);
          lnx = pdx / dist;
          lnz = pdz / dist;
          pen = r - dist;
        } else {
          lnx = plx >= 0 ? 1 : -1;
          pen = pillarHalfW - Math.abs(plx) + r;
        }
        const nx = lnx * f.cosY + lnz * f.sinY;
        const nz = -lnx * f.sinY + lnz * f.cosY;
        ballRoot.position.x += nx * (pen + 0.005);
        ballRoot.position.z += nz * (pen + 0.005);
        const into = -(horizVel.x * nx + horizVel.z * nz);
        if (into > 0) handleSmartImpact(nx, nz, into, true);
      }
      continue;
    }

    // TRUE OVER-AND-UNDER: Roll FREELY UNDERNEATH tables, desks, loft beds, conference tables, mall kiosks & 2F balconies!
    if (uc > 0 && uc < 1.8 && ballTop <= uc + 0.02 && ballBottom < 0.14) {
      if (Math.abs(lx) <= f.halfW + 0.02 && Math.abs(lz) <= f.halfD + 0.02) {
        if (!underFurn || uc < (underFurn.spec.underClearance || Infinity)) {
          underFurn = f;
        }
      }
      continue;
    }

    let colHalfW = f.halfW;
    let colHalfD = f.halfD;

    // Vertical clearance check: stepped multi-tier landmarks & climbable furniture!
    // Scale step-up margin with ball radius so giant Katamaris smoothly roll onto ankle-high tables!
    if (f.steppedTiers && f.steppedTiers.length > 0) {
      const tier0 = f.steppedTiers[0];
      const rampAssist = isOnRampToSurface(ballRoot.position.x, ballRoot.position.z, r, tier0.h, ballBottom);
      const stepTol0 = Math.max(rampAssist ? 0.28 : 0.24, r * 0.86);
      let blockingTier = null;
      if (ballBottom < tier0.h - stepTol0) {
        blockingTier = tier0;
      } else {
        for (let ti = 1; ti < f.steppedTiers.length; ti++) {
          const prevTier = f.steppedTiers[ti - 1];
          const tier = f.steppedTiers[ti];
          // Once on Tier i-1, never snag against Tier i so Tier 1 -> Tier 2 -> Tier 3 climbs effortlessly!
          if (ballBottom < prevTier.h - 0.12 && ballBottom < tier.h - Math.max(0.24, r * 0.86)) {
            blockingTier = tier;
            break;
          }
        }
      }
      if (!blockingTier) continue;
      colHalfW = blockingTier.halfW;
      colHalfD = blockingTier.halfD;
    } else if (f.climbable) {
      const rampAssist = isOnRampToSurface(ballRoot.position.x, ballRoot.position.z, r, f.topY, ballBottom);
      const climbMargin = Math.max(rampAssist ? 0.28 : 0.24, r * 0.86);
      if (ballBottom >= f.topY - climbMargin) {
        continue;
      }
    } else if (ballBottom >= f.topY - 0.04) {
      continue;
    }

    const closestX = Math.max(-colHalfW, Math.min(lx, colHalfW));
    const closestZ = Math.max(-colHalfD, Math.min(lz, colHalfD));
    const ddx = lx - closestX;
    const ddz = lz - closestZ;
    const distSq = ddx * ddx + ddz * ddz;

    if (distSq < r * r) {
      // Can we roll up the entire piece of furniture?!
      if (roundActive && diam * PICKUP_RATIO >= f.rollableSize && ballBottom < f.topY + 0.35) {
        absorbFurniture(f);
        r = currentRadius;
        diam = r * 2;
        ballBottom = ballRoot.position.y - r;
        ballTop = ballRoot.position.y + r;
        continue;
      }

      // Solid OBB push-out in local space -> transform normal back to world space
      let lnx = 0, lnz = 0, pen = 0;
      const wasStrictlyInside = distSq <= 1e-6;
      if (!wasStrictlyInside) {
        const dist = Math.sqrt(distSq);
        lnx = ddx / dist;
        lnz = ddz / dist;
        pen = r - dist;
      } else {
        const dl = Math.abs(lx + colHalfW);
        const dr = Math.abs(colHalfW - lx);
        const dtSide = Math.abs(lz + colHalfD);
        const dbSide = Math.abs(colHalfD - lz);
        const m = Math.min(dl, dr, dtSide, dbSide);
        if (m === dl) { lnx = -1; pen = dl + r; }
        else if (m === dr) { lnx = 1; pen = dr + r; }
        else if (m === dtSide) { lnz = -1; pen = dtSide + r; }
        else { lnz = 1; pen = dbSide + r; }
      }

      const nx = lnx * f.cosY + lnz * f.sinY;
      const nz = -lnx * f.sinY + lnz * f.cosY;
      ballRoot.position.x += nx * (pen + 0.005);
      ballRoot.position.z += nz * (pen + 0.005);

      // If the player just outgrew underClearance while scooping loot underneath, pop out gently with zero scatter!
      if (wasStrictlyInside && uc > 0 && isUnderFurniture) {
        const outSpd = Math.max(1.4, horizVel.length() * 0.65);
        horizVel.set(nx * outSpd, 0, nz * outSpd);
        continue;
      }

      const into = -(horizVel.x * nx + horizVel.z * nz);
      const isDashing = dashActiveTimer > 0;
      let shookLoot = 0;
      let shookAny = false;
      const canShake = SHAKABLE_FURNITURE.has(f.type) || f.underClearance > 0 || f.shelfHost;

      if (
        roundActive &&
        canShake &&
        f.shakeCooldown <= 0 &&
        (into >= SHAKE_IMPACT_MIN || (isDashing && into >= 0.25))
      ) {
        shookLoot = shakeFurniture(f, nx, nz, Math.max(into, isDashing ? 2.6 : into), isDashing);
        shookAny = true;
      }

      if (into > 0) {
        if (shookLoot > 0) {
          // Rewarding tactile bounce with ZERO self-scatter when intentionally shaking/flushing loot from furniture!
          const tx = horizVel.x + nx * into;
          const tz = horizVel.z + nz * into;
          const bounce = Math.min(2.8, Math.max(1.25, into * 0.52));
          horizVel.set(nx * bounce + tx * 0.52, 0, nz * bounce + tz * 0.52);
          bumpCooldown = Math.max(bumpCooldown, 0.24);
        } else if (shookAny && into < BRUSH_IMPACT_MAX) {
          const tx = horizVel.x + nx * into;
          const tz = horizVel.z + nz * into;
          horizVel.set(nx * 1.15 + tx * 0.65, 0, nz * 1.15 + tz * 0.65);
          bumpCooldown = Math.max(bumpCooldown, 0.20);
        } else {
          handleSmartImpact(nx, nz, into, true);
        }
      }
    }
  }

  const nextUnder = Boolean(underFurn);
  if (nextUnder !== isUnderFurniture) {
    isUnderFurniture = nextUnder;
    if (roundActive && typeof sfx.playUnderDuck === "function") {
      sfx.playUnderDuck(isUnderFurniture);
    }
  }
  if (underFurn) {
    underFurnitureName = getUnderFurnitureLabel(underFurn);
    underFurnitureClearance = underFurn.spec.underClearance || 0;
    lastUnderClearance = underFurnitureClearance;
  } else {
    underFurnitureName = "";
    underFurnitureClearance = 0;
  }
}

function absorbHazard(h) {
  h.attached = true;
  h.ring.visible = false;
  h.beaconSpinner.visible = false;
  ballVisual.attach(h.node);

  const dir = h.node.position.clone();
  if (dir.lengthSq() < 0.001) dir.set(Math.random() - 0.5, 0.5, Math.random() - 0.5);
  dir.normalize();
  h.node.position.copy(dir.multiplyScalar(currentRadius * 0.80));
  h.popScaleAnim = 1.0;

  totalRolledCount++;
  const vol = Math.pow(currentRadius, 3) + h.growthVolume;
  currentRadius = Math.min(MAX_RADIUS, Math.cbrt(vol));
  ballRoot.position.y = Math.max(ballRoot.position.y, currentSupportY + currentRadius);

  pickupCombo = Math.min(12, pickupCombo + 3);
  pickupComboTimer = 1.5;
  if (navigator.vibrate) navigator.vibrate(32);
  sfx.playPickup(4, "heavy", pickupCombo);
  camShake = Math.min(1, camShake + 0.35);
  spawnBurst(ballRoot.position.x, ballRoot.position.y, ballRoot.position.z, 18, "pickup", Math.max(1.2, currentRadius * 1.8));
  showTicker(`+ ROLLED UP ${h.name.toUpperCase()}!`, "WHO'S PATROLLING WHO NOW?!", "#52ff8f");
  updateHudSize();
  checkQuotaReached();
}

function updateHazards(dt, nowSec) {
  let diam = currentRadius * 2;
  let ballBottom = ballRoot.position.y - currentRadius;

  for (const h of activeHazards) {
    if (h.popScaleAnim > 0) {
      h.popScaleAnim = Math.max(0, h.popScaleAnim - dt * 5.0);
      h.node.scale.setScalar(1.0 + Math.sin(h.popScaleAnim * Math.PI) * 0.28);
    }
    if (h.attached) continue;

    // Spin alert beacon & pulse warning ring
    h.beaconSpinner.rotation.y += dt * 7.5;
    const canEat = diam * PICKUP_RATIO >= h.rollableSize;
    h.ringMat.color.setHex(canEat ? 0x52ff8f : 0xff2e55);
    h.beaconCapMat.color.setHex(canEat ? 0x52ff8f : (Math.sin(nowSec * 14) > 0 ? 0xff2846 : 0xffaa00));
    h.ring.scale.setScalar((h.colliderRadius / 0.44) * (1.0 + Math.sin(nowSec * 6.0) * 0.10));

    // Patrol along waypoint loop
    if (h.waypoints.length > 1) {
      const target = h.waypoints[h.wpIdx];
      const dx = target.x - h.node.position.x;
      const dz = target.z - h.node.position.z;
      const dist = Math.hypot(dx, dz);
      if (dist < 0.14) {
        h.wpIdx = (h.wpIdx + 1) % h.waypoints.length;
      } else {
        const step = Math.min(dist, h.speed * dt);
        h.node.position.x += (dx / dist) * step;
        h.node.position.z += (dz / dist) * step;
        // patrol_hazard.glb faces +Z -> atan2(dx, dz) aligns +Z with travel direction
        const targetYaw = Math.atan2(dx, dz);
        let diff = targetYaw - h.node.rotation.y;
        while (diff > Math.PI) diff -= Math.PI * 2;
        while (diff < -Math.PI) diff += Math.PI * 2;
        h.node.rotation.y += diff * Math.min(1, dt * 8.0);
      }
    }
    h.ring.position.set(h.node.position.x, 0.024, h.node.position.z);

    if (!roundActive) continue;

    // Check interaction with Katamari (respecting vertical height so elevated tables stay safe!)
    const dx = ballRoot.position.x - h.node.position.x;
    const dz = ballRoot.position.z - h.node.position.z;
    const distSq = dx * dx + dz * dz;
    const reach = currentRadius + h.colliderRadius * 0.92;
    if (distSq <= reach * reach && ballBottom < 0.55) {
      if (canEat) {
        absorbHazard(h);
        diam = currentRadius * 2;
        ballBottom = ballRoot.position.y - currentRadius;
      } else {
        const dist = Math.sqrt(distSq) || 0.001;
        const nx = dx / dist;
        const nz = dz / dist;
        const push = reach - dist + 0.04;
        ballRoot.position.x += nx * push;
        ballRoot.position.z += nz * push;
        const neededCm = Math.ceil((h.rollableSize / PICKUP_RATIO) * 100);
        // Active hazard strike ALWAYS counts as a heavy hit (1-2 items scatter while small)!
        handleSmartImpact(
          nx, nz,
          Math.max(getSlamImpactMin() + 0.2, horizVel.length() + 2.2),
          true,
          `${h.name.toUpperCase()} BUSTED YOU!`,
          `${h.quip} (Grow to ${neededCm} cm to roll it up!)`,
          2
        );
      }
    }
  }
}

function checkQuotaReached() {
  if (!quotaReached && currentRadius * 2 >= activeMap.targetDiameter) {
    quotaReached = true;
    sfx.playQuotaFanfare();
    camShake = Math.min(1, camShake + 0.35);
    spawnBurst(ballRoot.position.x, ballRoot.position.y + currentRadius, ballRoot.position.z, 20, "pickup", 1.8);
    showTicker(
      `QUOTA CRUSHED! (${Math.round(activeMap.targetDiameter * 100)} cm)`,
      "Keep rolling for S-Rank & devour whole furniture!",
      "#52ff8f"
    );
  }
}

function absorbProp(p) {
  const wasUnderStash = Boolean(p.underHost);
  p.underHost = false;
  p.attached = true;
  p.flying = false;
  if (p.shadowMesh) p.shadowMesh.visible = false;
  const worldPos = p.node.position.clone();
  ballVisual.attach(p.node);

  const dir = p.node.position.clone();
  if (dir.lengthSq() < 0.001) dir.set(Math.random() - 0.5, 0.5, Math.random() - 0.5);
  dir.normalize();
  const embed = Math.max(currentRadius * 0.84, currentRadius - p.spec.colliderRadius * 0.24);
  p.node.position.copy(dir.multiplyScalar(embed));
  p.popScaleAnim = 1.0;

  attachedProps.push(p);
  totalRolledCount++;
  const vol = Math.pow(currentRadius, 3) + p.spec.growthVolume;
  currentRadius = Math.min(MAX_RADIUS, Math.cbrt(vol));
  ballRoot.position.y = Math.max(ballRoot.position.y, currentSupportY + currentRadius);

  // Combo pitch scaling!
  pickupCombo = Math.min(12, pickupCombo + 1);
  pickupComboTimer = 1.25;

  if (navigator.vibrate) navigator.vibrate(wasUnderStash ? 18 : 12);
  sfx.playPickup(p.spec.tier, inferMaterialTag(p.id, p.spec.tier), pickupCombo);
  if (p.spec.tier >= 4) camShake = Math.min(1, camShake + 0.34);

  const burstCount = p.spec.tier >= 3 ? 10 : 5;
  spawnBurst(worldPos.x, worldPos.y + 0.05, worldPos.z, burstCount, "pickup", Math.max(0.7, currentRadius * 2.1));

  const quip = p.spec.quips[Math.floor(Math.random() * p.spec.quips.length)];
  const comboTag = pickupCombo >= 4 ? ` [x${pickupCombo}]` : "";
  if (wasUnderStash) {
    if (discoverySfxCooldown <= 0) {
      discoverySfxCooldown = 2.4;
      if (typeof sfx.playDiscovery === "function") sfx.playDiscovery();
      spawnBurst(worldPos.x, worldPos.y + 0.08, worldPos.z, 12, "gold", Math.max(0.9, currentRadius * 2.2));
    }
    showTicker(`HIDDEN STASH! + ${p.spec.name}${comboTag}`, quip, "#ffeb40");
  } else {
    showTicker(`+ ${p.spec.name}${comboTag}`, quip, p.spec.tier >= 4 ? "#ffeb40" : "#00f2e0");
  }
  updateHudSize();
  checkQuotaReached();
}

function finishRound() {
  roundActive = false;
  releaseAllPointers();
  sfx.updateRollHum(0, false, false, 0);

  const diam = currentRadius * 2;
  const cm = Math.round(diam * 100);
  const won = diam >= activeMap.targetDiameter;

  if (typeof sfx.setEnvironmentState === "function") {
    sfx.setEnvironmentState({
      elevated: false,
      underFurniture: false,
      progress: Math.max(0, diam / Math.max(0.1, activeMap.targetDiameter)),
    });
  }

  let grade = "F - EVICTED";
  let roast = "Landlord kept your deposit AND billed you for breathing.";
  if (diam >= activeMap.sRankDiameter) {
    grade = "S - SYNERGY OVERLORD";
    roast = "Total real-estate liquidation! Management rewards you with 1 cold slice of pizza.";
  } else if (diam >= activeMap.targetDiameter) {
    grade = "A - QUOTA CRUSHER";
    roast = "Quota cleared! Next map is ready for hostile acquisition.";
  } else if (diam >= activeMap.targetDiameter * 0.68) {
    grade = "B - UNPAID INTERN";
    roast = "Solid hustle, zero equity. Climb the ramps & bust the next barricade for bigger loot!";
  }

  endMapTitle.textContent = `${activeMap.shortTitle} — REVIEW`;
  endGrade.textContent = grade;
  endStats.textContent = `SIZE: ${cm} cm | ITEMS: ${totalRolledCount} | ZONES: ${currentCheckpointIdx}/${activeMap.checkpoints.length}`;
  endRoast.textContent = roast;
  nextMapBtn.textContent = currentMapIdx < MAPS.length - 1 ? "NEXT MAP →" : "PLAY MAP 1 ↺";
  endOverlay.classList.remove("hidden");
  sfx.playRoundEnd(won);

  if (reviewMusicTimerId !== null) clearTimeout(reviewMusicTimerId);
  reviewMusicTimerId = setTimeout(() => {
    reviewMusicTimerId = null;
    if (!roundActive) sfx.startMusic("review");
  }, 1350);
}

function startRound() {
  if (reviewMusicTimerId !== null) {
    clearTimeout(reviewMusicTimerId);
    reviewMusicTimerId = null;
  }
  sfx.unlock();
  sfx.startMusic(activeMap.id);
  roundActive = true;
  showTicker(activeMap.title, activeMap.checkpoints[0].hint, "#ffeb40");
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

nextMapBtn.addEventListener("click", () => {
  endOverlay.classList.add("hidden");
  const nextIdx = (currentMapIdx + 1) % MAPS.length;
  loadMap(nextIdx);
  renderMapPicker();
  startRound();
});

// Simulation Loop
const _up = new THREE.Vector3(0, 1, 0);
const _rollAxis = new THREE.Vector3();
const _rollQuat = new THREE.Quaternion();
const _wishDir = new THREE.Vector3();
const _perpVel = new THREE.Vector3();
const _desiredCamPos = new THREE.Vector3();
const _lookTarget = new THREE.Vector3();
const _tmpVec = new THREE.Vector3();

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
  if (softThudCooldown > 0) softThudCooldown = Math.max(0, softThudCooldown - dt);
  if (tooBigHintCooldown > 0) tooBigHintCooldown = Math.max(0, tooBigHintCooldown - dt);
  if (dashCooldown > 0) dashCooldown = Math.max(0, dashCooldown - dt);
  if (dashActiveTimer > 0) dashActiveTimer = Math.max(0, dashActiveTimer - dt);
  if (skidDustTimer > 0) skidDustTimer = Math.max(0, skidDustTimer - dt);
  if (skidSfxCooldown > 0) skidSfxCooldown = Math.max(0, skidSfxCooldown - dt);
  if (manualCamPauseTimer > 0) manualCamPauseTimer = Math.max(0, manualCamPauseTimer - dt);
  if (camOrbitFeedbackTimer > 0) camOrbitFeedbackTimer = Math.max(0, camOrbitFeedbackTimer - dt);
  if (pickupComboTimer > 0) {
    pickupComboTimer -= dt;
    if (pickupComboTimer <= 0) pickupCombo = 0;
  }
  if (discoverySfxCooldown > 0) discoverySfxCooldown = Math.max(0, discoverySfxCooldown - dt);

  // Tactile 45ms Hitstop freeze-frame on heavy head-on slams!
  if (hitstopTimer > 0) {
    hitstopTimer = Math.max(0, hitstopTimer - dt);
    updateParticles(dt * 0.35);
    if (camShake > 0.001) {
      const amt = camShake * camShake * 0.22;
      camera.position.x += (Math.random() * 2 - 1) * amt * 0.45;
      camera.position.y += (Math.random() * 2 - 1) * amt * 0.45;
    }
    renderer.render(scene, camera);
    drawJoystick();
    return;
  }

  if (roundActive) {
    timeLeft -= dt;
    updateHudTimer();
    if (timeLeft <= 0) finishRound();
  }

  // 0. Manual Camera Turn Input (Q/E, J/L, and one-handed ⟲/⟳ buttons — applied before steering!)
  let camTurnDir = 0;
  if (roundActive) {
    if (camTurnState.leftHeld || keys.has("KeyQ") || keys.has("KeyJ")) camTurnDir += 1;
    if (camTurnState.rightHeld || keys.has("KeyE") || keys.has("KeyL")) camTurnDir -= 1;
    if (camTurnDir !== 0) {
      camYaw += camTurnDir * MANUAL_CAM_TURN_SPEED * dt;
      manualCamPauseTimer = MANUAL_CAM_PAUSE;
    }
  }

  // 1. Snappy, Joyful Weighted Katamari Momentum Physics (~1.2–1.5s build-up, clean coast, crisp braking!)
  const steer = getSteerInput();
  const rawMag = Math.min(1, Math.hypot(steer.x, steer.y));
  const maxSpd = getMaxSpeed();
  const sizeT = Math.min(1, Math.max(0, (currentRadius - 0.06) / 1.59));
  const curSpd = horizVel.length();

  if (rawMag > 0.02) {
    // Balanced analog thumbstick curve pow(mag, 1.38) blending weighty Katamari poise with crisp control
    const curvedMag = Math.pow(rawMag, 1.38);
    const fwdX = -Math.sin(camYaw);
    const fwdZ = -Math.cos(camYaw);
    const rgtX = Math.cos(camYaw);
    const rgtZ = -Math.sin(camYaw);
    const dirX = rgtX * steer.x - fwdX * steer.y;
    const dirZ = rgtZ * steer.x - fwdZ * steer.y;
    const dLen = Math.hypot(dirX, dirZ) || 1;
    _wishDir.set(dirX / dLen, 0, dirZ / dLen);

    const targetSpd = maxSpd * curvedMag;
    const vAlong = horizVel.dot(_wishDir);
    _perpVel.copy(horizVel).addScaledVector(_wishDir, -vAlong);

    // Weighted Katamari build-up: 3.10 -> 2.32 m/s² scaling with mass,
    // tactile launch off the line (0.68 + 0.32 * ratio), ~1.6–2.2s to cruising speed
    const speedRatio = Math.min(1, Math.max(0, vAlong / Math.max(0.1, maxSpd)));
    const massAccel = BASE_ACCEL - sizeT * MASS_ACCEL_DROP;
    const effAccel = massAccel * (0.68 + 0.32 * speedRatio);

    let nextAlong = vAlong;
    if (vAlong < targetSpd) {
      const isBraking = vAlong < -0.05;
      const rate = isBraking ? BRAKE_DECEL : effAccel;
      nextAlong = Math.min(targetSpd, vAlong + rate * dt);

      // Tiny carpet skid dust puff + soft brake skid SFX when counter-steer braking from real rolling speed!
      if (isBraking && vAlong < -0.45 && roundActive && isGrounded) {
        if (skidDustTimer <= 0) {
          skidDustTimer = 0.09;
          spawnBurst(
            ballRoot.position.x,
            ballRoot.position.y - currentRadius * 0.86,
            ballRoot.position.z,
            2,
            "dust",
            Math.max(0.55, currentRadius * 1.45)
          );
        }
        if (vAlong < -0.85 && skidSfxCooldown <= 0) {
          skidSfxCooldown = 0.28;
          sfx.playBrakeSkid();
        }
      }
    } else if (vAlong > targetSpd && dashActiveTimer <= 0) {
      // Smooth coast down from dash or eased thumbstick
      nextAlong = Math.max(targetSpd, vAlong - DECEL * dt);
    }

    // Tactile carving inertia when arcing turns at speed
    const perpLen = _perpVel.length();
    if (perpLen > 0.001) {
      const carveDecel = (4.0 - sizeT * 0.65) * dt;
      if (perpLen <= carveDecel) _perpVel.set(0, 0, 0);
      else _perpVel.multiplyScalar((perpLen - carveDecel) / perpLen);
    }

    horizVel.copy(_perpVel).addScaledVector(_wishDir, nextAlong);
  } else if (curSpd > 0.001) {
    // Clean, controlled rolling coast when releasing the stick
    const coastLoss = (DECEL + curSpd * 0.08) * dt;
    if (curSpd <= coastLoss) horizVel.set(0, 0, 0);
    else horizVel.multiplyScalar((curSpd - coastLoss) / curSpd);
  }

  // Subtle acceleration / dash rolling dust puffs
  const postSteerSpd = horizVel.length();
  if (roundActive && isGrounded && (dashActiveTimer > 0 || (rawMag > 0.78 && postSteerSpd > 1.4 && postSteerSpd < maxSpd * 0.90))) {
    dustEmitTimer -= dt;
    if (dustEmitTimer <= 0) {
      dustEmitTimer = dashActiveTimer > 0 ? 0.045 : 0.16;
      spawnBurst(
        ballRoot.position.x,
        ballRoot.position.y - currentRadius * 0.85,
        ballRoot.position.z,
        dashActiveTimer > 0 ? 2 : 1,
        "dust",
        Math.max(0.65, currentRadius * 1.6)
      );
    }
  }

  // 2. Gentle Bridge / Escalator / Ramp Centering Assist + Horizontal Move + Pre-Lift + Collisions
  // Keeps portrait thumbstick rolling breezy across wide sky-bridges & mall escalators without fighting deliberate turns!
  if (roundActive && isGrounded && currentSurfaceRamp) {
    const rmp = currentSurfaceRamp;
    const alongX = rmp.isBridge ? (rmp.w >= rmp.d) : (rmp.axis === "-x" || rmp.axis === "+x");
    const ax = alongX ? 1 : 0;
    const az = alongX ? 0 : 1;
    const spd = horizVel.length();
    if (spd > 0.35) {
      const velAlign = Math.abs(horizVel.x * ax + horizVel.z * az) / spd;
      const steerAlign = rawMag > 0.12 ? Math.abs(_wishDir.x * ax + _wishDir.z * az) : 1.0;
      if (velAlign > 0.62 && steerAlign > 0.58) {
        const off = alongX ? (ballRoot.position.z - rmp.z) : (ballRoot.position.x - rmp.x);
        const halfLat = Math.max(0.18, (alongX ? rmp.halfD : rmp.halfW) * 0.72);
        const normOff = Math.max(-1, Math.min(1, off / halfLat));
        const guideSpd = rmp.isBridge ? 0.72 : 0.50;
        const nudge = -normOff * guideSpd * dt;
        const latDamp = Math.max(0, 1 - 2.4 * dt);
        if (alongX) {
          ballRoot.position.z += nudge;
          if (off * horizVel.z > 0) horizVel.z *= latDamp;
        } else {
          ballRoot.position.x += nudge;
          if (off * horizVel.x > 0) horizVel.x *= latDamp;
        }
      }
    }
  }

  const preX = ballRoot.position.x;
  const preZ = ballRoot.position.z;
  ballRoot.position.x += horizVel.x * dt;
  ballRoot.position.z += horizVel.z * dt;

  // Lift smoothly when climbing a ramp/escalator/bridge BEFORE furniture side-checks so mounting decks is 100% buttery
  const preSupportY = getGroundY(ballRoot.position.x, ballRoot.position.z, ballRoot.position.y - currentRadius);
  if (preSupportY + currentRadius > ballRoot.position.y) {
    ballRoot.position.y = preSupportY + currentRadius;
    verticalVel = Math.max(0, verticalVel);
  }

  resolveOuterWalls();
  resolveInteriorWalls();
  resolveFurnitureCollisions(dt);

  // 3. Elevated Surfaces, Natural Climbs, Escalators, Yardstick Bridges & Smooth Gravity (-18 m/s²)
  const ballBottom = ballRoot.position.y - currentRadius;
  currentSupportY = getGroundY(ballRoot.position.x, ballRoot.position.z, ballBottom, _surfaceInfo);
  currentSurfaceKind = _surfaceInfo.kind;
  currentSurfaceLabel = _surfaceInfo.label;
  currentSurfaceRamp = _surfaceInfo.ramp;
  currentSurfaceFurniture = _surfaceInfo.furniture;
  const targetBallY = currentSupportY + currentRadius;

  if (ballRoot.position.y > targetBallY + 0.015) {
    isGrounded = false;
    verticalVel -= GRAVITY * dt;
    ballRoot.position.y += verticalVel * dt;
    if (ballRoot.position.y <= targetBallY) {
      const impactV = -verticalVel;
      ballRoot.position.y = targetBallY;
      verticalVel = 0;
      isGrounded = true;
      if (impactV > 1.6) {
        // Crisp landing dust puff + soft thump!
        spawnBurst(
          ballRoot.position.x,
          currentSupportY + 0.03,
          ballRoot.position.z,
          8,
          "dust",
          Math.max(0.85, currentRadius * 2.2)
        );
        sfx.playLanding(Math.min(1, impactV / 6.5));
        camShake = Math.min(1, camShake + Math.min(0.16, impactV * 0.025));
      }
    }
  } else {
    ballRoot.position.y = targetBallY;
    verticalVel = 0;
    isGrounded = true;
  }

  // Summit Celebration: first time reaching a high landmark (>= 0.85m) per landmark per run!
  if (
    roundActive &&
    isGrounded &&
    currentSurfaceKind === "furniture" &&
    currentSurfaceFurniture &&
    currentSupportY >= 0.85 &&
    !visitedSummits.has(currentSurfaceFurniture.uid)
  ) {
    visitedSummits.add(currentSurfaceFurniture.uid);
    if (typeof sfx.playSummitChime === "function") sfx.playSummitChime();
    camShake = Math.min(1, camShake + 0.14);
    spawnBurst(
      ballRoot.position.x,
      ballRoot.position.y + currentRadius * 0.65,
      ballRoot.position.z,
      18,
      "gold",
      Math.max(1.0, currentRadius * 2.1)
    );
    const summitCm = Math.round(currentSupportY * 100);
    showTicker(
      `★ SUMMIT REACHED: ${currentSurfaceLabel}! (${summitCm}cm)`,
      "Panoramic high-altitude view unlocked — sweep the rooftop loot!",
      "#ffeb40"
    );
  }

  // 4. Patrolling Moving Hazards
  updateHazards(dt, now * 0.001);

  // 5. Lean 60 FPS Props Sweep (visually honest PICKUP_RATIO = 1.02, zero tabletop ghosting, fresh live bounds!)
  let diam = currentRadius * 2;
  const wallLim = activeMap.halfSize - 0.65;
  let ballX = ballRoot.position.x;
  let ballY = ballRoot.position.y;
  let ballZ = ballRoot.position.z;
  let ballBottomY = ballY - currentRadius;
  let ballTopY = ballY + currentRadius;
  for (let i = 0, len = worldProps.length; i < len; i++) {
    const p = worldProps[i];
    if (p.popScaleAnim > 0) {
      p.popScaleAnim = Math.max(0, p.popScaleAnim - dt * 6.0);
      p.node.scale.setScalar(1.0 + Math.sin(p.popScaleAnim * Math.PI) * 0.28);
    }
    if (p.attached) continue;
    if (p.popCooldown > 0) p.popCooldown = Math.max(0, p.popCooldown - dt);

    if (p.flying) {
      p.flyVel.y -= 16.5 * dt;
      p.node.position.addScaledVector(p.flyVel, dt);
      p.node.rotation.x += p.flySpin.x * dt;
      p.node.rotation.y += p.flySpin.y * dt;
      p.node.rotation.z += p.flySpin.z * dt;
      p.node.position.x = Math.max(-wallLim, Math.min(wallLim, p.node.position.x));
      p.node.position.z = Math.max(-wallLim, Math.min(wallLim, p.node.position.z));
      const landSurface = getPropLandingY(p.node.position.x, p.node.position.z, !p.shakenDrop);
      const minY = landSurface + p.spec.yOffset;
      if (p.node.position.y <= minY) {
        p.node.position.y = minY;
        p.surfaceY = landSurface;
        if (Math.abs(p.flyVel.y) > 1.8) {
          p.flyVel.y = -p.flyVel.y * 0.35;
          p.flyVel.x *= 0.65;
          p.flyVel.z *= 0.65;
        } else {
          p.flying = false;
          if (p.shakenDrop) {
            p.node.rotation.x = 0;
            p.node.rotation.z = 0;
            pushPropClearOfFurniture(p, wallLim);
            p.shakenDrop = false;
            p.shakenHost = null;
          }
          if (p.shadowMesh) {
            p.shadowMesh.position.set(p.node.position.x, landSurface + 0.012, p.node.position.z);
            p.shadowMesh.visible = true;
          }
        }
      }
      continue;
    }

    if (!roundActive) continue;

    const pos = p.node.position;
    const rad = p.spec.colliderRadius;
    const canEat = p.popCooldown <= 0 && p.spec.itemSize <= diam * PICKUP_RATIO;

    // Tabletop barrier: NEVER bounce off or vacuum props sitting ON TOP of a solid wood tabletop from underneath!
    if (isUnderFurniture && p.surfaceY >= Math.max(0.25, underFurnitureClearance - 0.05)) continue;
    if (p.surfaceY > 0.1 && !p.shelfHost && ballTopY <= p.surfaceY - 0.04) continue;

    // Honest tactile edible pickup reach (lumpy visual silhouette + bookshelf/VHS side sweep + low tabletop sweep!)
    let eatReach = currentRadius * 1.06 + Math.max(rad, 0.06);
    if (p.shelfHost && ballTopY >= pos.y - 0.15) {
      eatReach += 0.28;
    } else if (p.surfaceY > 0.1 && ballTopY >= p.surfaceY + 0.05 && currentRadius >= p.surfaceY * 0.55) {
      eatReach += 0.14;
    }
    const solidReach = currentRadius + rad * 0.85;
    const broadReach = canEat ? (eatReach + 0.06) : solidReach;

    // Fast AABB broad-phase rejection
    const dx = ballX - pos.x;
    if (dx > broadReach || dx < -broadReach) continue;
    const dz = ballZ - pos.z;
    if (dz > broadReach || dz < -broadReach) continue;

    // True sphere vertical envelope against prop bottom..top
    const propBottom = pos.y - p.spec.yOffset;
    const propTop = pos.y + Math.max(rad, p.spec.yOffset);
    if (canEat) {
      if (p.shelfHost) {
        if (ballTopY < pos.y - 0.15 || ballBottomY - 0.14 > propTop) continue;
      } else {
        if (ballBottomY - 0.14 > propTop || ballTopY + 0.14 < propBottom) continue;
      }
    } else {
      // Shelf props sit inside shelf OBB (which already handles solid bounce & Bump-to-Shake!)
      if (p.shelfHost) continue;
      if (ballBottomY > propTop + 0.04 || ballTopY < propBottom - 0.04) continue;
    }

    const distSq = dx * dx + dz * dz;
    if (canEat) {
      if (distSq <= eatReach * eatReach) {
        absorbProp(p);
        // Refresh ball size & bounds immediately after growth!
        diam = currentRadius * 2;
        ballX = ballRoot.position.x;
        ballY = ballRoot.position.y;
        ballZ = ballRoot.position.z;
        ballBottomY = ballY - currentRadius;
        ballTopY = ballY + currentRadius;
      } else if (
        Math.abs(currentSupportY - p.surfaceY) < 0.16 &&
        distSq <= (eatReach + 0.06) * (eatReach + 0.06)
      ) {
        // Subtle tactile magnetic pull-in when brushing right against an edible prop on the same surface
        const pull = Math.min(0.55, dt * 8.5);
        pos.x += dx * pull;
        pos.z += dz * pull;
        if (p.shadowMesh) {
          p.shadowMesh.position.x = pos.x;
          p.shadowMesh.position.z = pos.z;
        }
      }
    } else if (p.popCooldown <= 0 && distSq <= solidReach * solidReach) {
      // Soft rubbery nudge on too-big props (NO rage-inducing scatter!)
      const dist = Math.sqrt(distSq) || 0.001;
      const nx = dx / dist, nz = dz / dist;
      const push = solidReach - dist + 0.015;
      ballRoot.position.x += nx * push;
      ballRoot.position.z += nz * push;
      ballX = ballRoot.position.x;
      ballZ = ballRoot.position.z;
      const into = -(horizVel.x * nx + horizVel.z * nz);
      if (into > 0) {
        let hintTitle = null;
        let hintQuip = null;
        if (into >= 2.1 && tooBigHintCooldown <= 0) {
          tooBigHintCooldown = 3.2;
          const neededCm = Math.ceil((p.spec.itemSize / PICKUP_RATIO) * 100);
          hintTitle = `TOO BIG! ${p.spec.name.toUpperCase()} (${neededCm} cm)`;
          hintQuip = `Roll smaller clutter first — grow to ${neededCm} cm to gobble it up!`;
        }
        handleSmartImpact(nx, nz, into, false, hintTitle, hintQuip);
      }
    }
  }

  // 6. Visual ball rolling + grounded contact shadow + tiny-ball locator halo + particles
  const mx = ballRoot.position.x - preX;
  const mz = ballRoot.position.z - preZ;
  const movedDist = Math.hypot(mx, mz);
  if (movedDist > 0.0003 && currentRadius > 0.03) {
    _rollAxis.set(mx / movedDist, 0, mz / movedDist).cross(_up).negate().normalize();
    _rollQuat.setFromAxisAngle(_rollAxis, movedDist / currentRadius);
    ballVisual.quaternion.premultiply(_rollQuat);
  }

  const heightAboveGround = Math.max(0, ballRoot.position.y - currentRadius - currentSupportY);
  const shadowScale = currentRadius * 1.18 * Math.max(0.55, 1.0 - heightAboveGround * 0.35);
  blobShadow.position.set(ballRoot.position.x, currentSupportY + 0.014, ballRoot.position.z);
  blobShadow.scale.setScalar(shadowScale);

  const haloAlpha = Math.max(0, Math.min(0.78, (0.26 - currentRadius) * 4.5));
  starterHalo.visible = haloAlpha > 0.03;
  if (starterHalo.visible) {
    starterHalo.position.set(ballRoot.position.x, currentSupportY + 0.018, ballRoot.position.z);
    const minHaloR = Math.max(currentRadius, 0.075);
    starterHalo.scale.setScalar(minHaloR * (1.16 + Math.sin(now * 0.009) * 0.10));
    starterHalo.material.opacity = haloAlpha;
  }

  updateParticles(dt);

  // Update speed-reactive audio rumble, adaptive music environment state (~15Hz), & HUD indicators
  const finalSpd = horizVel.length();
  const speedRatio = Math.min(1.5, finalSpd / Math.max(1, maxSpd));
  sfx.updateRollHum(
    roundActive ? speedRatio : 0,
    Boolean(isGrounded && roundActive),
    dashActiveTimer > 0,
    Math.min(1, currentRadius / 1.4)
  );
  envAudioTimer -= dt;
  if (envAudioTimer <= 0) {
    envAudioTimer = 1 / 15;
    if (typeof sfx.setEnvironmentState === "function") {
      sfx.setEnvironmentState({
        elevated: Boolean(roundActive && currentSupportY > 0.35),
        underFurniture: Boolean(roundActive && isUnderFurniture),
        progress: Math.max(0, (currentRadius * 2) / Math.max(0.1, activeMap.targetDiameter)),
      });
    }
  }
  updateHudSpeedAndDash(finalSpd, maxSpd);
  updateHudElevation();

  // 7. Dramatic Katamari Scale-Responsive POV Camera + Toned-Down Passive Follow (never fights manual aim!)
  if (manualCamPauseTimer <= 0 && !camDrag.active && Math.abs(steer.x) > 0.28 && steer.y < 0.65) {
    camYaw -= steer.x * AUTO_FOLLOW_YAW_RATE * dt;
  }
  _tmpVec.copy(horizVel).multiplyScalar(0.16);
  camLookAhead.lerp(_tmpVec, Math.min(1, 5.0 * dt));
  _tmpVec.copy(ballRoot.position).add(camLookAhead);
  camPivot.lerp(_tmpVec, Math.min(1, 9.2 * dt));

  const cm = CAM_MODES[camModeIdx];
  const fovBonus = Math.min(5.5, Math.max(0, speedRatio - 0.55) * 6.5 + (dashActiveTimer > 0 ? 2.5 : 0));
  const targetFov = cm.fov + fovBonus;
  currentFov += (targetFov - currentFov) * Math.min(1, 8.0 * dt);
  if (Math.abs(camera.fov - currentFov) > 0.02) {
    camera.fov = currentFov;
    camera.updateProjectionMatrix();
  }

  // High-altitude panoramic vantage: when up on a 0.76–1.48m desk, loft bed, island, or kiosk roof,
  // subtly raise & pitch CAM: LOW down so overlooking the room below feels breathtaking!
  const targetElevT = Math.max(0, Math.min(1, (currentSupportY - 0.30) / 0.85));
  elevCamFactor += (targetElevT - elevCamFactor) * Math.min(1, 4.5 * dt);
  const elevHeightBoost = camModeIdx === 0 ? elevCamFactor * 0.44 : (camModeIdx === 1 ? elevCamFactor * 0.22 : 0);
  const elevDistBoost = camModeIdx === 0 ? elevCamFactor * 0.26 : (camModeIdx === 1 ? elevCamFactor * 0.12 : 0);
  const elevLookDrop = camModeIdx === 0 ? elevCamFactor * 0.20 : (camModeIdx === 1 ? elevCamFactor * 0.10 : 0);

  // Smooth Under-Furniture Camera Duck: gently dip & pull closer underneath low tables/loft beds
  // so tabletops never obscure the Katamari while scooping hidden stashes!
  const targetUnderDuck = (roundActive && isUnderFurniture) ? 1 : 0;
  const duckLerpRate = targetUnderDuck > camUnderDuck ? 6.5 : 5.0;
  camUnderDuck += (targetUnderDuck - camUnderDuck) * Math.min(1, duckLerpRate * dt);

  const baseDist = cm.baseDist + currentRadius * cm.distPerR + elevDistBoost;
  const baseHeight = cm.baseH + currentRadius * cm.hPerR + elevHeightBoost;
  const duckDistScale = camModeIdx === 2 ? 0.42 : (camModeIdx === 1 ? 0.32 : 0.22);
  const dist = baseDist * (1 - camUnderDuck * duckDistScale);
  const duckTargetH = Math.min(
    baseHeight,
    Math.max(0.13 + currentRadius * 0.72, (lastUnderClearance > 0 ? lastUnderClearance - 0.10 - currentRadius : 0.22))
  );
  const height = baseHeight + (duckTargetH - baseHeight) * camUnderDuck;
  const lookYMult = cm.lookYMult * (1 - camUnderDuck * 0.35);

  let sx = 0, sy = 0;
  if (camShake > 0.001) {
    const amt = camShake * camShake * 0.18;
    sx = (Math.random() * 2 - 1) * amt;
    sy = (Math.random() * 2 - 1) * amt;
    camShake = Math.max(0, camShake - dt * 2.6);
  }

  const camBound = activeMap.halfSize - 0.50;
  _desiredCamPos.set(
    Math.max(-camBound, Math.min(camBound, camPivot.x + Math.sin(camYaw) * dist + sx)),
    camPivot.y + height + sy,
    Math.max(-camBound, Math.min(camBound, camPivot.z + Math.cos(camYaw) * dist))
  );
  const camLerpSpeed = (camDrag.active || camTurnDir !== 0) ? 14.5 : 8.5;
  camera.position.lerp(_desiredCamPos, Math.min(1, camLerpSpeed * dt));
  _lookTarget.set(camPivot.x, camPivot.y + currentRadius * lookYMult - elevLookDrop, camPivot.z);
  camera.lookAt(_lookTarget);

  updateBeaconAndCompass(now * 0.001);
  renderer.render(scene, camera);
  drawJoystick();
}

// Boot
renderMapPicker();
preloadAllAssets()
  .then((totalModels) => {
    buildCoreAndIndicators();
    loadMap(0);
    loadingStatus.textContent = `Ready! ${totalModels} Neo-PS1 models, furniture, rugs, windows & bots`;
    startBtn.textContent = "CLOCK IN (START)";
    startBtn.disabled = false;
    requestAnimationFrame(animate);
  })
  .catch((err) => {
    console.error(err);
    loadingStatus.textContent = "Asset load error: " + err.message;
  });
