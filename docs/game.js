import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { PROP_CATALOG, MAPS } from "./maps.js";

/**
 * Late-Stage Katamari '95 — v2 Multi-Zone & Dramatic POV Build
 * - 3 distinct multi-zone maps with interior partition walls, doorways,
 *   size-gated barricades, and glowing Zone Beacons (+15s overtime each).
 * - 32 low-poly UV-mapped .glb props spanning 28 cm tiny start to 290+ cm cars.
 * - Calm, color-balanced matte floors + Hemisphere/Directional shading +
 *   contact shadows + crisp Neo-PS1 render sharpness (zero visual blur!).
 * - Dramatic low over-the-shoulder Katamari POV + CAM: LOW / MID / HIGH toggle.
 */

const MAX_RADIUS = 1.65; // 330 cm max diameter
const BASE_MAX_SPEED = 5.1;
const ACCEL = 16.5;
const DECEL = 11.5;
const BUMP_KNOCKOFF_SPEED = 3.2;

// 3 Camera POV presets (LOW = authentic close low-angle Katamari scale feel!)
const CAM_MODES = [
  { label: "LOW", fov: 54, baseDist: 0.95, distPerR: 4.15, baseH: 0.44, hPerR: 2.10, lookYMult: 1.05 },
  { label: "MID", fov: 58, baseDist: 1.55, distPerR: 4.45, baseH: 1.08, hPerR: 2.55, lookYMult: 0.60 },
  { label: "HIGH", fov: 62, baseDist: 2.35, distPerR: 4.85, baseH: 2.05, hPerR: 3.10, lookYMult: 0.25 },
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

class RetroAudio {
  constructor() { this.ctx = null; }
  unlock() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) this.ctx = new AC();
    }
    if (this.ctx && this.ctx.state === "suspended") this.ctx.resume().catch(() => {});
  }
  playPickup(tier) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = "square";
    const base = 340 + tier * 70 + Math.random() * 40;
    osc.frequency.setValueAtTime(base, now);
    osc.frequency.exponentialRampToValueAtTime(base * (tier >= 3 ? 1.85 : 1.5), now + 0.085);
    gain.gain.setValueAtTime(0.075, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.105);
    osc.connect(gain).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.11);
  }
  playBump(scattered) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = scattered ? "sawtooth" : "triangle";
    osc.frequency.setValueAtTime(scattered ? 185 : 135, now);
    osc.frequency.exponentialRampToValueAtTime(42, now + (scattered ? 0.21 : 0.12));
    gain.gain.setValueAtTime(scattered ? 0.13 : 0.09, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + (scattered ? 0.23 : 0.13));
    osc.connect(gain).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.24);
  }
  playArpeggio(notes) {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    notes.forEach((freq, i) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = "square";
      osc.frequency.setValueAtTime(freq, now + i * 0.075);
      gain.gain.setValueAtTime(0.085, now + i * 0.075);
      gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.075 + 0.095);
      osc.connect(gain).connect(this.ctx.destination);
      osc.start(now + i * 0.075);
      osc.stop(now + i * 0.075 + 0.1);
    });
  }
}

// DOM Refs
const wrapEl = document.getElementById("game-wrap");
const threeCanvas = document.getElementById("three-canvas");
const joyCanvas = document.getElementById("joy-canvas");
const joyCtx = joyCanvas.getContext("2d");
const crtOverlay = document.getElementById("crt-overlay");
const crtBtn = document.getElementById("crt-btn");
const camBtn = document.getElementById("cam-btn");
const sizeReadout = document.getElementById("size-readout");
const quotaFill = document.getElementById("quota-bar-fill");
const itemsReadout = document.getElementById("items-readout");
const timerReadout = document.getElementById("timer-readout");
const compassArrow = document.getElementById("compass-arrow");
const compassText = document.getElementById("compass-text");
const compassDist = document.getElementById("compass-dist");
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

const sfx = new RetroAudio();

// Renderer with crisp Neo-PS1 sharpness (no blurry sub-240p soup!)
const renderer = new THREE.WebGLRenderer({ canvas: threeCanvas, antialias: false, powerPreference: "high-performance" });
renderer.outputColorSpace = THREE.SRGBColorSpace;
let crtEnabled = true;
let camModeIdx = 0; // Default: LOW dramatic Katamari POV

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(CAM_MODES[0].fov, 9 / 16, 0.08, 95);

// Balanced 3-point-style Hemisphere + Warm Sun lighting for strong 3D face separation
const hemiLight = new THREE.HemisphereLight(0xfff8ee, 0x3b445e, 1.05);
scene.add(hemiLight);

const dirLight = new THREE.DirectionalLight(0xfff1dc, 1.35);
dirLight.position.set(10, 18, 9);
scene.add(dirLight);

function resize() {
  const w = wrapEl.clientWidth;
  const h = wrapEl.clientHeight;
  // Crisp Neo-PS1 resolution (0.95 keeps texels blocky via NearestFilter without blur!)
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
  camera.fov = m.fov;
  camera.updateProjectionMatrix();
});

// Asset Caches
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
      materialCache.set(
        id,
        new THREE.MeshLambertMaterial({
          map: tex,
          flatShading: true,
          emissive: spec.emissive > 0 ? new THREE.Color(0xffffff) : new THREE.Color(0x000000),
          emissiveMap: spec.emissive > 0 ? tex : null,
          emissiveIntensity: spec.emissive,
        })
      );
      geometryCache.set(id, geoms);
      loaded++;
      loadingStatus.textContent = `Loaded ${loaded}/${ids.length} Neo-PS1 .glb props...`;
    })
  );
}

// Scene Groups
const envGroup = new THREE.Group();
const propsGroup = new THREE.Group();
const shadowGroup = new THREE.Group();
const beaconGroup = new THREE.Group();
scene.add(envGroup, shadowGroup, propsGroup, beaconGroup);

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
const propShadowMat = new THREE.MeshBasicMaterial({ color: 0x0b0a14, transparent: true, opacity: 0.34, depthWrite: false });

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

  // Clean yellow halo ring around the tiny starter ball so it's unmistakable when 28 cm!
  starterHalo = new THREE.Mesh(
    new THREE.RingGeometry(1.15, 1.48, 24),
    new THREE.MeshBasicMaterial({ color: 0xffeb40, transparent: true, opacity: 0.72, side: THREE.DoubleSide, depthWrite: false })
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
}

// Runtime Map & Gameplay State
let currentMapIdx = 0;
let activeMap = MAPS[0];
let interiorColliders = [];
let worldProps = [];
let attachedProps = [];
let currentRadius = 0.14;
let horizVel = new THREE.Vector3();
let bumpCooldown = 0;
let camYaw = 0;
let camPivot = new THREE.Vector3();
let camLookAhead = new THREE.Vector3();
let camShake = 0;
let timeLeft = 105;
let roundActive = false;
let quotaReached = false;
let currentCheckpointIdx = 0;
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
  const targetCm = Math.round(activeMap.targetDiameter * 100);
  sizeReadout.textContent = `${cm} cm`;
  sizeReadout.classList.toggle("met", diam >= activeMap.targetDiameter);
  quotaFill.style.width = `${Math.min(100, (diam / activeMap.targetDiameter) * 100)}%`;
  itemsReadout.textContent = `QUOTA: ${targetCm} cm | ITEMS: ${attachedProps.length}`;
}

function updateHudTimer() {
  const s = Math.max(0, Math.ceil(timeLeft));
  const m = Math.floor(s / 60);
  const sec = s % 60;
  timerReadout.textContent = `${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
  timerReadout.classList.toggle("urgent", timeLeft <= 15);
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

  // Rotate compass arrow relative to camera forward direction
  const worldAngle = Math.atan2(dx, -dz); // 0 = -Z (North)
  const relAngle = worldAngle + camYaw;
  compassArrow.textContent = "▲";
  compassArrow.style.transform = `rotate(${relAngle}rad)`;
  compassText.textContent = `ZONE ${currentCheckpointIdx + 1}/${cps.length}: ${cp.name}`;
  compassDist.textContent = `${Math.max(0, Math.round(dist))}m`;

  // Trigger Checkpoint Reached!
  if (roundActive && dist <= cp.radius + currentRadius) {
    currentCheckpointIdx++;
    timeLeft += 15.0;
    updateHudTimer();
    sfx.playArpeggio([523.25, 659.25, 783.99, 1046.5]);
    camShake = Math.min(1, camShake + 0.28);
    const nextHint = currentCheckpointIdx < cps.length ? cps[currentCheckpointIdx].hint : "Crush the rest of the map for S-Rank!";
    showTicker(`REACHED ${cp.name}! (+15s BONUS)`, nextHint, "#ffeb40");
  }
}

function clearGroup(g) {
  while (g.children.length > 0) g.remove(g.children[0]);
}

function buildMapEnvironment(map) {
  clearGroup(envGroup);
  interiorColliders = [];

  scene.background = new THREE.Color(map.skyColor);
  scene.fog = new THREE.Fog(map.fogColor, map.fogNear, map.fogFar);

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

  // Distinct Zone Floor Patches (Kitchen linoleum, Parking Lot asphalt, etc.)
  for (const fp of map.floorPatches) {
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

  // Yellow Parking Lines in Mall Parking Lot for extra visual storytelling
  if (map.id === "mall") {
    const stripeMat = new THREE.MeshBasicMaterial({ color: 0xdcc04c });
    for (let sx = -10; sx <= 10; sx += 4) {
      const line = new THREE.Mesh(new THREE.PlaneGeometry(0.18, 4.4), stripeMat);
      line.rotation.x = -Math.PI / 2;
      line.position.set(sx, 0.011, -10.5);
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

  // Solid Interior Partition Walls & Doorways (real 3D boxes + AABB colliders!)
  for (const iw of map.interiorWalls) {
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

  // Wall Posters
  for (const ps of map.posters) {
    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(ps.w, ps.h),
      new THREE.MeshLambertMaterial({ map: textureCache.get(ps.tex) })
    );
    mesh.position.set(ps.x, ps.y, ps.z);
    mesh.rotation.y = ps.ry;
    envGroup.add(mesh);
  }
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

  // Subtle grounded contact shadow for medium/big props so they pop cleanly off floor!
  let shadowMesh = null;
  if (spec.tier >= 1) {
    shadowMesh = new THREE.Mesh(propShadowGeo, propShadowMat);
    shadowMesh.rotation.x = -Math.PI / 2;
    shadowMesh.position.set(x, 0.012, z);
    shadowMesh.scale.setScalar(spec.colliderRadius * 1.15);
    shadowGroup.add(shadowMesh);
  }

  return {
    id, spec, node, shadowMesh,
    attached: false,
    popCooldown: 0,
    flying: false,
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

function populateMapProps(map, seed) {
  clearGroup(propsGroup);
  clearGroup(shadowGroup);
  while (ballVisual.children.length > 1) ballVisual.remove(ballVisual.children[ballVisual.children.length - 1]);
  worldProps = [];
  attachedProps = [];

  const rng = createRng(seed);
  const occupied = [{ x: map.spawn.x, z: map.spawn.z, r: 0.72 }];
  const isClear = (x, z, r) => {
    if (overlapsWall(x, z, r + 0.15)) return false;
    for (const o of occupied) {
      const dx = x - o.x;
      const dz = z - o.z;
      const md = r + o.r;
      if (dx * dx + dz * dz < md * md) return false;
    }
    return true;
  };

  // 1. Starter Micro-Trail Donut right around Spawn (instant dopamine at 28 cm!)
  const microIds = map.id === "mall"
    ? ["arcade_token", "penny_coin", "floppy_disk", "trial_cd"]
    : map.id === "office"
      ? ["sticky_note", "penny_coin", "floppy_disk", "battery_pack"]
      : ["penny_coin", "battery_pack", "sticky_note", "floppy_disk"];
  for (let i = 0; i < 16; i++) {
    const ang = (i / 16) * Math.PI * 2 + (rng() - 0.5) * 0.2;
    const dist = 0.85 + rng() * 1.35;
    const px = map.spawn.x + Math.cos(ang) * dist;
    const pz = map.spawn.z + Math.sin(ang) * dist;
    const id = microIds[i % microIds.length];
    if (!overlapsWall(px, pz, 0.25)) {
      const p = createPropNode(id, px, pz, rng() * Math.PI * 2);
      worldProps.push(p);
      occupied.push({ x: px, z: pz, r: p.spec.colliderRadius + 0.08 });
    }
  }

  // 2. Hand-placed Gate Barricades & Climax Landmark Props
  for (const fp of map.fixedProps) {
    const p = createPropNode(fp.id, fp.x, fp.z, fp.yaw);
    worldProps.push(p);
    occupied.push({ x: fp.x, z: fp.z, r: p.spec.colliderRadius + 0.25 });
  }

  // 3. Zone-Scoped Props
  for (const zone of map.zoneSpawns) {
    const [minX, maxX, minZ, maxZ] = zone.bounds;
    for (const [id, count] of zone.items) {
      const rad = PROP_CATALOG[id].colliderRadius;
      for (let k = 0; k < count; k++) {
        for (let attempt = 0; attempt < 34; attempt++) {
          const px = minX + rng() * (maxX - minX);
          const pz = minZ + rng() * (maxZ - minZ);
          if (isClear(px, pz, rad + 0.12)) {
            worldProps.push(createPropNode(id, px, pz, rng() * Math.PI * 2));
            occupied.push({ x: px, z: pz, r: rad + 0.12 });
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
  currentRadius = activeMap.startRadius;
  coreMesh.scale.setScalar(activeMap.startRadius);
  horizVel.set(0, 0, 0);
  bumpCooldown = 0;
  camYaw = 0;
  camShake = 0;
  currentCheckpointIdx = 0;
  quotaReached = false;
  timeLeft = activeMap.durationSec;

  ballRoot.position.set(activeMap.spawn.x, currentRadius, activeMap.spawn.z);
  ballVisual.quaternion.identity();
  camPivot.copy(ballRoot.position);
  camLookAhead.set(0, 0, 0);

  populateMapProps(activeMap, runSeed + currentMapIdx * 97);
  updateHudSize();
  updateHudTimer();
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

// Floating One-Thumb Joystick + Keyboard WASD
const joy = { active: false, pointerId: -1, ox: 0, oy: 0, dx: 0, dy: 0, outX: 0, outY: 0, maxR: 76 };
const keys = new Set();

window.addEventListener("keydown", (e) => {
  keys.add(e.code);
  if (e.code === "KeyC" && roundActive) camBtn.click();
});
window.addEventListener("keyup", (e) => keys.delete(e.code));

threeCanvas.addEventListener("pointerdown", (e) => {
  if (!roundActive || joy.active) return;
  const rect = wrapEl.getBoundingClientRect();
  const lx = e.clientX - rect.left;
  const ly = e.clientY - rect.top;
  if (ly < rect.height * 0.19) return;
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
  if (norm < 0.1) { joy.outX = 0; joy.outY = 0; }
  else {
    const scaled = (norm - 0.1) / 0.9;
    joy.outX = (dx / (dist || 1)) * scaled;
    joy.outY = (dy / (dist || 1)) * scaled;
  }
});

function releaseJoy(e) {
  if (!joy.active || (e && e.pointerId !== joy.pointerId)) return;
  joy.active = false;
  joy.pointerId = -1;
  joy.dx = 0; joy.dy = 0; joy.outX = 0; joy.outY = 0;
}
threeCanvas.addEventListener("pointerup", releaseJoy);
threeCanvas.addEventListener("pointercancel", releaseJoy);

function drawJoystick() {
  joyCtx.clearRect(0, 0, joyCanvas.width, joyCanvas.height);
  if (!roundActive) return;
  if (!joy.active) {
    const hx = joyCanvas.width * 0.5;
    const hy = joyCanvas.height * 0.80;
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 40, 0, Math.PI * 2);
    joyCtx.strokeStyle = "rgba(255,255,255,0.18)";
    joyCtx.lineWidth = 3;
    joyCtx.stroke();
    joyCtx.beginPath();
    joyCtx.arc(hx, hy, 10, 0, Math.PI * 2);
    joyCtx.fillStyle = "rgba(255,255,255,0.22)";
    joyCtx.fill();
    return;
  }
  joyCtx.beginPath();
  joyCtx.arc(joy.ox, joy.oy, joy.maxR, 0, Math.PI * 2);
  joyCtx.fillStyle = "rgba(12, 10, 26, 0.32)";
  joyCtx.fill();
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.88)";
  joyCtx.lineWidth = 3;
  joyCtx.stroke();

  const kx = joy.ox + joy.dx;
  const ky = joy.oy + joy.dy;
  joyCtx.beginPath();
  joyCtx.moveTo(joy.ox, joy.oy);
  joyCtx.lineTo(kx, ky);
  joyCtx.strokeStyle = "rgba(255, 235, 64, 0.85)";
  joyCtx.lineWidth = 3;
  joyCtx.stroke();

  joyCtx.beginPath();
  joyCtx.arc(kx, ky, 24, 0, Math.PI * 2);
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

function resolveInteriorWalls(preSpeed) {
  const bx = ballRoot.position.x;
  const bz = ballRoot.position.z;
  const r = currentRadius;
  for (const w of interiorColliders) {
    const closestX = Math.max(w.minX, Math.min(bx, w.maxX));
    const closestZ = Math.max(w.minZ, Math.min(bz, w.maxZ));
    const dx = ballRoot.position.x - closestX;
    const dz = ballRoot.position.z - closestZ;
    const distSq = dx * dx + dz * dz;
    if (distSq < r * r) {
      let nx = 0, nz = 0, pen = 0;
      if (distSq > 1e-6) {
        const dist = Math.sqrt(distSq);
        nx = dx / dist;
        nz = dz / dist;
        pen = r - dist;
      } else {
        // Fallback push out nearest side
        const dl = Math.abs(ballRoot.position.x - w.minX);
        const dr = Math.abs(w.maxX - ballRoot.position.x);
        const dt = Math.abs(ballRoot.position.z - w.minZ);
        const db = Math.abs(w.maxZ - ballRoot.position.z);
        const m = Math.min(dl, dr, dt, db);
        if (m === dl) { nx = -1; pen = dl + r; }
        else if (m === dr) { nx = 1; pen = dr + r; }
        else if (m === dt) { nz = -1; pen = dt + r; }
        else { nz = 1; pen = db + r; }
      }
      ballRoot.position.x += nx * (pen + 0.005);
      ballRoot.position.z += nz * (pen + 0.005);
      const into = -(horizVel.x * nx + horizVel.z * nz);
      if (into > 1.5 && bumpCooldown <= 0) {
        handleHardBump(nx, nz, Math.max(into, preSpeed * 0.7), false);
      } else if (into > 0) {
        horizVel.x += nx * into;
        horizVel.z += nz * into;
      }
    }
  }
}

function absorbProp(p) {
  p.attached = true;
  p.flying = false;
  if (p.shadowMesh) p.shadowMesh.visible = false;
  ballVisual.attach(p.node);

  const dir = p.node.position.clone();
  if (dir.lengthSq() < 0.001) dir.set(Math.random() - 0.5, 0.5, Math.random() - 0.5);
  dir.normalize();
  const embed = Math.max(currentRadius * 0.85, currentRadius - p.spec.colliderRadius * 0.25);
  p.node.position.copy(dir.multiplyScalar(embed));
  p.popScaleAnim = 1.0;

  attachedProps.push(p);
  const vol = Math.pow(currentRadius, 3) + p.spec.growthVolume;
  currentRadius = Math.min(MAX_RADIUS, Math.cbrt(vol));
  ballRoot.position.y = currentRadius;

  if (navigator.vibrate) navigator.vibrate(14);
  sfx.playPickup(p.spec.tier);
  if (p.spec.tier >= 4) camShake = Math.min(1, camShake + 0.34);

  const quip = p.spec.quips[Math.floor(Math.random() * p.spec.quips.length)];
  showTicker(`+ ${p.spec.name}`, quip, p.spec.tier >= 4 ? "#ffeb40" : "#00f2e0");
  updateHudSize();

  if (!quotaReached && currentRadius * 2 >= activeMap.targetDiameter) {
    quotaReached = true;
    sfx.playArpeggio([523.25, 659.25, 783.99, 1046.5]);
    camShake = Math.min(1, camShake + 0.35);
    showTicker(`QUOTA CRUSHED! (${Math.round(activeMap.targetDiameter * 100)} cm)`, "Keep rolling for S-Rank & unlock the next map!", "#52ff8f");
  }
}

function handleHardBump(nx, nz, impactSpeed, canScatter = true) {
  bumpCooldown = 0.42;
  const maxSpd = BASE_MAX_SPEED * (0.85 + currentRadius * 0.72);
  const bounceSpd = Math.min(6.0, Math.max(2.0, impactSpeed * 0.68));
  horizVel.set(nx * bounceSpd, 0, nz * bounceSpd);

  const strength = Math.min(1, Math.max(0.25, impactSpeed / maxSpd));
  camShake = Math.min(1, camShake + strength * 0.38);

  if (canScatter && impactSpeed >= BUMP_KNOCKOFF_SPEED && attachedProps.length > 0) {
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
      const ux = ex / elen, uz = ez / elen;
      loose.node.position.set(
        ballRoot.position.x + ux * currentRadius * 0.9,
        ballRoot.position.y + 0.15,
        ballRoot.position.z + uz * currentRadius * 0.9
      );
      loose.flying = true;
      const hSpd = 3.0 + Math.random() * 1.9;
      loose.flyVel.set(ux * hSpd, 3.5 + Math.random() * 1.6, uz * hSpd);
      loose.flySpin.set((Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10);

      const vol = Math.max(Math.pow(activeMap.startRadius, 3), Math.pow(currentRadius, 3) - loose.spec.growthVolume * 0.85);
      currentRadius = Math.cbrt(vol);
      popped++;
    }
    ballRoot.position.y = currentRadius;
    if (navigator.vibrate) navigator.vibrate(45);
    sfx.playBump(true);
    camShake = Math.min(1, camShake + 0.42);
    const plural = popped > 1 ? "ITEMS" : "ITEM";
    showTicker(`OUCH! -${popped} ${plural} KNOCKED LOOSE!`, "Too big right now — grow bigger before ramming!", "#ff4769");
    updateHudSize();
  } else {
    if (navigator.vibrate) navigator.vibrate(18);
    sfx.playBump(false);
  }
}

function finishRound() {
  roundActive = false;
  releaseJoy();
  const diam = currentRadius * 2;
  const cm = Math.round(diam * 100);
  const won = diam >= activeMap.targetDiameter;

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
    roast = "Solid hustle, zero equity. Bust through the next zone barricade for bigger loot!";
  }

  endMapTitle.textContent = `${activeMap.shortTitle} — REVIEW`;
  endGrade.textContent = grade;
  endStats.textContent = `SIZE: ${cm} cm | ITEMS: ${attachedProps.length} | ZONES: ${currentCheckpointIdx}/${activeMap.checkpoints.length}`;
  endRoast.textContent = roast;
  nextMapBtn.textContent = currentMapIdx < MAPS.length - 1 ? "NEXT MAP →" : "PLAY MAP 1 ↺";
  endOverlay.classList.remove("hidden");
  sfx.playArpeggio(won ? [523.25, 659.25, 783.99, 1046.5] : [392, 349.23, 311.13, 261.63]);
}

function startRound() {
  sfx.unlock();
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
    if (timeLeft <= 0) finishRound();
  }

  // 1. Steering & velocity
  const steer = getSteerInput();
  const mag = Math.hypot(steer.x, steer.y);
  const maxSpd = BASE_MAX_SPEED * (0.84 + currentRadius * 0.72);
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

  // 2. Move Katamari & resolve outer + interior partition walls
  const preX = ballRoot.position.x;
  const preZ = ballRoot.position.z;
  const preSpeed = horizVel.length();
  ballRoot.position.x += horizVel.x * dt;
  ballRoot.position.z += horizVel.z * dt;
  ballRoot.position.y = currentRadius;

  const limit = activeMap.halfSize - currentRadius - 0.1;
  if (ballRoot.position.x < -limit) { ballRoot.position.x = -limit; horizVel.x = Math.max(0, horizVel.x); }
  else if (ballRoot.position.x > limit) { ballRoot.position.x = limit; horizVel.x = Math.min(0, horizVel.x); }
  if (ballRoot.position.z < -limit) { ballRoot.position.z = -limit; horizVel.z = Math.max(0, horizVel.z); }
  else if (ballRoot.position.z > limit) { ballRoot.position.z = limit; horizVel.z = Math.min(0, horizVel.z); }

  resolveInteriorWalls(preSpeed);

  // 3. Props update, pickup sweep & oversized bounce
  const diam = currentRadius * 2;
  const wallLim = activeMap.halfSize - 0.7;
  for (const p of worldProps) {
    if (p.popCooldown > 0) p.popCooldown = Math.max(0, p.popCooldown - dt);

    if (p.popScaleAnim > 0) {
      p.popScaleAnim = Math.max(0, p.popScaleAnim - dt * 6.0);
      p.node.scale.setScalar(1.0 + Math.sin(p.popScaleAnim * Math.PI) * 0.28);
    }

    if (p.flying) {
      p.flyVel.y -= 16.0 * dt;
      p.node.position.addScaledVector(p.flyVel, dt);
      p.node.rotation.x += p.flySpin.x * dt;
      p.node.rotation.y += p.flySpin.y * dt;
      p.node.rotation.z += p.flySpin.z * dt;
      p.node.position.x = Math.max(-wallLim, Math.min(wallLim, p.node.position.x));
      p.node.position.z = Math.max(-wallLim, Math.min(wallLim, p.node.position.z));
      if (p.node.position.y <= p.spec.yOffset) {
        p.node.position.y = p.spec.yOffset;
        if (Math.abs(p.flyVel.y) > 1.8) {
          p.flyVel.y = -p.flyVel.y * 0.35;
          p.flyVel.x *= 0.65;
          p.flyVel.z *= 0.65;
        } else {
          p.flying = false;
          if (p.shadowMesh) {
            p.shadowMesh.position.set(p.node.position.x, 0.012, p.node.position.z);
            p.shadowMesh.visible = true;
          }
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
        const dist = Math.sqrt(distSq) || 0.001;
        const nx = dx / dist, nz = dz / dist;
        const push = reach - dist + 0.02;
        ballRoot.position.x += nx * push;
        ballRoot.position.z += nz * push;
        if (bumpCooldown <= 0) handleHardBump(nx, nz, Math.max(preSpeed, horizVel.length()), true);
      }
    }
  }

  // 4. Visual ball rolling + contact shadow + tiny-ball locator halo
  const mx = ballRoot.position.x - preX;
  const mz = ballRoot.position.z - preZ;
  const movedDist = Math.hypot(mx, mz);
  if (movedDist > 0.0004 && currentRadius > 0.04) {
    _rollAxis.set(mx / movedDist, 0, mz / movedDist).cross(_up).negate().normalize();
    _rollQuat.setFromAxisAngle(_rollAxis, movedDist / currentRadius);
    ballVisual.quaternion.premultiply(_rollQuat);
  }
  blobShadow.position.x = ballRoot.position.x;
  blobShadow.position.z = ballRoot.position.z;
  blobShadow.scale.setScalar(currentRadius * 1.18);

  const haloAlpha = Math.max(0, Math.min(0.7, (0.34 - currentRadius) * 3.5));
  starterHalo.visible = haloAlpha > 0.03;
  if (starterHalo.visible) {
    starterHalo.position.x = ballRoot.position.x;
    starterHalo.position.z = ballRoot.position.z;
    starterHalo.scale.setScalar(currentRadius * (1.05 + Math.sin(now * 0.008) * 0.08));
    starterHalo.material.opacity = haloAlpha;
  }

  // 5. Dramatic Katamari Scale-Responsive POV Camera
  if (Math.abs(steer.x) > 0.24 && steer.y < 0.65) {
    camYaw -= steer.x * 1.75 * dt;
  }
  camLookAhead.lerp(horizVel.clone().multiplyScalar(0.16), Math.min(1, 5.0 * dt));
  camPivot.lerp(ballRoot.position.clone().add(camLookAhead), Math.min(1, 9.0 * dt));

  const cm = CAM_MODES[camModeIdx];
  const dist = cm.baseDist + currentRadius * cm.distPerR;
  const height = cm.baseH + currentRadius * cm.hPerR;
  let sx = 0, sy = 0;
  if (camShake > 0.001) {
    const amt = camShake * camShake * 0.18;
    sx = (Math.random() * 2 - 1) * amt;
    sy = (Math.random() * 2 - 1) * amt;
    camShake = Math.max(0, camShake - dt * 2.5);
  }

  const camBound = activeMap.halfSize - 0.55;
  _desiredCamPos.set(
    Math.max(-camBound, Math.min(camBound, camPivot.x + Math.sin(camYaw) * dist + sx)),
    camPivot.y + height + sy,
    Math.max(-camBound, Math.min(camBound, camPivot.z + Math.cos(camYaw) * dist))
  );
  camera.position.lerp(_desiredCamPos, Math.min(1, 8.0 * dt));
  _lookTarget.set(camPivot.x, camPivot.y + currentRadius * cm.lookYMult, camPivot.z);
  camera.lookAt(_lookTarget);

  updateBeaconAndCompass(now * 0.001);
  renderer.render(scene, camera);
  drawJoystick();
}

// Boot
renderMapPicker();
preloadAllAssets()
  .then(() => {
    buildCoreAndIndicators();
    loadMap(0);
    loadingStatus.textContent = "Ready! 32 Neo-PS1 .glb props & 3 multi-zone maps";
    startBtn.textContent = "CLOCK IN (START)";
    startBtn.disabled = false;
    requestAnimationFrame(animate);
  })
  .catch((err) => {
    console.error(err);
    loadingStatus.textContent = "Asset load error: " + err.message;
  });
