import * as THREE from "three";

const W = 1440;
const H = 2560;
const FPS = 60;
const DURATION = 18.0;
const TOTAL_FRAMES = Math.round(DURATION * FPS); // 1080 frames — tight 18s viral pacing!

const VP_X = 36;
const VP_Y = 34;
const VP_W = 1368;
const VP_H = 1544;
const GL_X = 38;
const GL_Y = 116;
const GL_W = 1364;
const GL_H = 1380;

const outCanvas = document.getElementById("out-canvas");
const ctx = outCanvas.getContext("2d", { alpha: false });

const glCanvas = document.createElement("canvas");
glCanvas.width = GL_W;
glCanvas.height = GL_H;

const bloomCanvas = document.createElement("canvas");
bloomCanvas.width = 341;
bloomCanvas.height = 345;
const bloomCtx = bloomCanvas.getContext("2d", { alpha: false });

async function postLog(msg) {
  try {
    await fetch("/log", { method: "POST", body: String(msg) });
  } catch (_) {}
}
window.addEventListener("error", (e) => postLog(`WINDOW_ERROR: ${e.message}`));
window.addEventListener("unhandledrejection", (e) => postLog(`PROMISE_ERROR: ${e.reason}`));

function clamp01(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
function smoothstep(x) { const u = clamp01(x); return u * u * (3 - 2 * u); }
function easeOutCubic(x) { const u = clamp01(x); return 1 - Math.pow(1 - u, 3); }
function easeInOutCubic(x) {
  const u = clamp01(x);
  return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
}

function seededRng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

// ---------------------------------------------------------------------------
// 1. Three.js Renderer, Royal Indigo Om Shanti Om Night Sky & 3D Pearl Moon
// ---------------------------------------------------------------------------
const renderer = new THREE.WebGLRenderer({
  canvas: glCanvas,
  antialias: true,
  alpha: false,
  preserveDrawingBuffer: true,
});
renderer.setSize(GL_W, GL_H, false);
renderer.setPixelRatio(1);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x070714);

const camera = new THREE.PerspectiveCamera(38, GL_W / GL_H, 0.1, 45);
camera.position.set(0, 0.04, 3.35);

// Soft Moonlit Back-Glow Halo
const haloMat = new THREE.ShaderMaterial({
  transparent: true,
  depthWrite: false,
  blending: THREE.AdditiveBlending,
  uniforms: {
    uGlow: { value: 0.7 },
  },
  vertexShader: `
    varying vec2 vUv;
    void main() {
      vUv = uv;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    }
  `,
  fragmentShader: `
    uniform float uGlow;
    varying vec2 vUv;
    void main() {
      float d = length(vUv - 0.5) * 2.0;
      float g = exp(-d * d * 3.2) * smoothstep(1.0, 0.15, d);
      vec3 col = mix(vec3(0.42, 0.36, 0.78), vec3(0.96, 0.68, 0.82), smoothstep(0.9, 0.1, d));
      gl_FragColor = vec4(col * g * uGlow, g * uGlow);
    }
  `,
});
const haloPlane = new THREE.Mesh(new THREE.PlaneGeometry(3.8, 3.8), haloMat);
haloPlane.position.set(0, 0.0, -0.9);
scene.add(haloPlane);

// 3D Pearl-Silver Full Moon with Procedural Lunar Maria + 189-Language Calligraphy
const moonUniforms = {
  uTime: { value: 0 },
  uWordsAlpha: { value: 0.0 },
  uIndiaMix: { value: 0.0 },
  uWorldAtlas: { value: null },
  uIndiaAtlas: { value: null },
};

const moonMat = new THREE.ShaderMaterial({
  uniforms: moonUniforms,
  vertexShader: `
    varying vec2 vUv;
    varying vec3 vNormalW;
    varying vec3 vPosW;
    varying vec3 vLocal;
    void main() {
      vUv = uv;
      vLocal = position;
      vec4 wp = modelMatrix * vec4(position, 1.0);
      vPosW = wp.xyz;
      vNormalW = normalize(mat3(modelMatrix) * normal);
      gl_Position = projectionMatrix * viewMatrix * wp;
    }
  `,
  fragmentShader: `
    uniform float uTime;
    uniform float uWordsAlpha;
    uniform float uIndiaMix;
    uniform sampler2D uWorldAtlas;
    uniform sampler2D uIndiaAtlas;

    varying vec2 vUv;
    varying vec3 vNormalW;
    varying vec3 vPosW;
    varying vec3 vLocal;

    // Smooth 3D value noise for subtle realistic lunar maria & pearl glow
    float hash3(vec3 p) {
      p = fract(p * 0.3183099 + vec3(0.1, 0.2, 0.3));
      p *= 17.0;
      return fract(p.x * p.y * p.z * (p.x + p.y + p.z));
    }
    float noise3(vec3 x) {
      vec3 i = floor(x);
      vec3 f = fract(x);
      f = f * f * (3.0 - 2.0 * f);
      return mix(
        mix(mix(hash3(i + vec3(0,0,0)), hash3(i + vec3(1,0,0)), f.x),
            mix(hash3(i + vec3(0,1,0)), hash3(i + vec3(1,1,0)), f.x), f.y),
        mix(mix(hash3(i + vec3(0,0,1)), hash3(i + vec3(1,0,1)), f.x),
            mix(hash3(i + vec3(0,1,1)), hash3(i + vec3(1,1,1)), f.x), f.y),
        f.z
      );
    }
    float fbm(vec3 p) {
      float v = 0.0;
      float a = 0.5;
      for (int i = 0; i < 4; i++) {
        v += a * noise3(p);
        p *= 2.05;
        a *= 0.5;
      }
      return v;
    }

    void main() {
      vec3 N = normalize(vNormalW);
      vec3 V = normalize(cameraPosition - vPosW);
      vec3 L = normalize(vec3(1.2, 1.4, 2.4));

      float ndl = max(dot(N, L), 0.0);
      float fresnel = pow(1.0 - max(dot(N, V), 0.0), 2.5);

      // Dreamy dark-indigo & pearl-silver lunar maria surface (keeps calligraphy ultra readable!)
      float maria = fbm(vLocal * 2.8);
      vec3 lunarDark = vec3(0.065, 0.068, 0.145);
      vec3 lunarPearl = vec3(0.18, 0.17, 0.29);
      vec3 baseCol = mix(lunarDark, lunarPearl, smoothstep(0.35, 0.78, maria)) * (0.55 + 0.65 * ndl);

      // Luminous Champagne-Rose & Moonlit Silver Fresnel rim
      vec3 rimCol = mix(vec3(0.84, 0.80, 1.0), vec3(0.98, 0.72, 0.84), 0.55);
      baseCol += rimCol * fresnel * 0.92;

      // Equirectangular global 189-language wrap (Three.js flipY=true -> use vUv.y directly!)
      vec2 wUv = vec2(fract(vUv.x), vUv.y);
      vec3 wTex = texture2D(uWorldAtlas, wUv).rgb;

      // Front-facing planar projection for razor-sharp India close-up (zero polar distortion!)
      vec2 iUv = vec2(clamp(vLocal.x * 0.58 + 0.5, 0.0, 1.0), clamp(vLocal.y * 0.58 + 0.5, 0.0, 1.0));
      float frontMask = smoothstep(-0.05, 0.35, vLocal.z);
      vec3 iTex = texture2D(uIndiaAtlas, iUv).rgb * frontMask;

      vec3 textCol = mix(wTex, iTex, uIndiaMix);
      float faceVis = 0.52 + 0.48 * max(dot(N, V), 0.0);
      vec3 col = baseCol + textCol * uWordsAlpha * (1.32 * faceVis);

      col = col / (1.0 + col * 0.18);
      gl_FragColor = vec4(col, 1.0);
    }
  `,
});

const moonGroup = new THREE.Group();
const moonMesh = new THREE.Mesh(new THREE.SphereGeometry(1.0, 96, 96), moonMat);
moonGroup.add(moonMesh);

// Tilted 3D Orbiting Stardust Ring (2,800 champagne-gold & rose-silver particles!)
const RING_COUNT = 2800;
const rRand = seededRng(20261223);
const ringPos = new Float32Array(RING_COUNT * 3);
const ringSeed = new Float32Array(RING_COUNT);
for (let i = 0; i < RING_COUNT; i++) {
  const ang = rRand() * Math.PI * 2;
  const rad = 1.24 + rRand() * 0.62;
  const thick = (rRand() - 0.5) * 0.06;
  ringPos[i * 3 + 0] = Math.cos(ang) * rad;
  ringPos[i * 3 + 1] = thick;
  ringPos[i * 3 + 2] = Math.sin(ang) * rad;
  ringSeed[i] = rRand();
}
const ringGeo = new THREE.BufferGeometry();
ringGeo.setAttribute("position", new THREE.BufferAttribute(ringPos, 3));
ringGeo.setAttribute("aSeed", new THREE.BufferAttribute(ringSeed, 1));
const ringMat = new THREE.ShaderMaterial({
  transparent: true,
  depthWrite: false,
  blending: THREE.AdditiveBlending,
  uniforms: {
    uTime: { value: 0 },
    uAlpha: { value: 0.0 },
  },
  vertexShader: `
    attribute float aSeed;
    uniform float uTime;
    varying float vSeed;
    void main() {
      vSeed = aSeed;
      vec4 mv = modelViewMatrix * vec4(position, 1.0);
      gl_PointSize = (5.0 + 11.0 * aSeed) * (3.0 / max(1.0, -mv.z));
      gl_Position = projectionMatrix * mv;
    }
  `,
  fragmentShader: `
    uniform float uTime;
    uniform float uAlpha;
    varying float vSeed;
    void main() {
      float d = length(gl_PointCoord - 0.5) * 2.0;
      if (d > 1.0) discard;
      float g = pow(1.0 - d, 2.2);
      float tw = 0.55 + 0.45 * sin(uTime * 3.8 + vSeed * 25.0);
      vec3 c1 = vec3(1.00, 0.88, 0.72); // Champagne Starlight
      vec3 c2 = vec3(0.98, 0.68, 0.82); // Cinema Rose
      vec3 col = mix(c1, c2, vSeed);
      gl_FragColor = vec4(col * g * tw * uAlpha, g * tw * uAlpha);
    }
  `,
});
const ringGroup = new THREE.Group();
ringGroup.rotation.set(0.36, 0.0, -0.24);
const ringPoints = new THREE.Points(ringGeo, ringMat);
ringGroup.add(ringPoints);
scene.add(ringGroup);
scene.add(moonGroup);

// 900 Twinkling Starfield Background
const STAR_COUNT = 900;
const sRand = seededRng(881223);
const starPos = new Float32Array(STAR_COUNT * 3);
const starSeed = new Float32Array(STAR_COUNT);
for (let i = 0; i < STAR_COUNT; i++) {
  starPos[i * 3 + 0] = (sRand() - 0.5) * 14.0;
  starPos[i * 3 + 1] = (sRand() - 0.5) * 14.0;
  starPos[i * 3 + 2] = -3.0 - sRand() * 10.0;
  starSeed[i] = sRand();
}
const starGeo = new THREE.BufferGeometry();
starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
starGeo.setAttribute("aSeed", new THREE.BufferAttribute(starSeed, 1));
const starMat = new THREE.ShaderMaterial({
  transparent: true,
  depthWrite: false,
  blending: THREE.AdditiveBlending,
  uniforms: { uTime: { value: 0 } },
  vertexShader: `
    attribute float aSeed;
    varying float vSeed;
    void main() {
      vSeed = aSeed;
      gl_PointSize = 3.5 + 5.5 * aSeed;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    }
  `,
  fragmentShader: `
    uniform float uTime;
    varying float vSeed;
    void main() {
      float d = length(gl_PointCoord - 0.5) * 2.0;
      if (d > 1.0) discard;
      float tw = 0.45 + 0.55 * sin(uTime * 2.6 + vSeed * 31.0);
      vec3 col = mix(vec3(0.84, 0.86, 1.0), vec3(1.0, 0.85, 0.92), vSeed);
      gl_FragColor = vec4(col * (1.0 - d) * tw * 0.85, (1.0 - d) * tw * 0.85);
    }
  `,
});
scene.add(new THREE.Points(starGeo, starMat));

// ---------------------------------------------------------------------------
// 2. Tight 18.00s Viral Camera Keyframes (India at 8.5..13.0s, Quote at 13.0..18.0s!)
// ---------------------------------------------------------------------------
// [t, camX, camY, camZ, lookX, lookY, moonRotY]
const CAM_KEYS = [
  [0.0,   0.00,  0.04, 3.45,  0.00,  0.00, -0.50], // Dreamy pearl moon hook
  [3.5,   0.12,  0.06, 3.15,  0.00,  0.00,  0.10], // Words + stardust ring ignite
  [8.2,  -0.08,  0.02, 2.75,  0.00,  0.00,  0.42], // Approaching India close-up
  [9.4,   0.00,  0.04, 1.92,  0.00,  0.02,  0.00], // Razor-sharp India Close-Up (8.5..13s!)
  [12.6,  0.05, -0.02, 1.98,  0.00,  0.00,  0.08], // Glide across Hindi/Marathi/Punjabi/Urdu
  [14.2,  0.00, -0.18, 3.40,  0.00, -0.22,  0.18], // Pull-back over glowing Moon + Ring for Quote
  [18.0,  0.00, -0.18, 3.55,  0.00, -0.22,  0.48], // Gentle final hold
];

function evalCam(t) {
  if (t <= CAM_KEYS[0][0]) return CAM_KEYS[0].slice(1);
  if (t >= CAM_KEYS[CAM_KEYS.length - 1][0]) return CAM_KEYS[CAM_KEYS.length - 1].slice(1);
  for (let i = 0; i < CAM_KEYS.length - 1; i++) {
    const a = CAM_KEYS[i];
    const b = CAM_KEYS[i + 1];
    if (t >= a[0] && t <= b[0]) {
      const u = easeInOutCubic((t - a[0]) / Math.max(1e-5, b[0] - a[0]));
      return a.slice(1).map((v, j) => v + (b[j + 1] - v) * u);
    }
  }
  return CAM_KEYS[0].slice(1);
}

function roundRectPath(c, x, y, w, h, r) {
  c.beginPath();
  c.moveTo(x + r, y);
  c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r);
  c.closePath();
}

function drawSplitFrame(t, list) {
  const [cx, cy, cz, lx, ly, mRotY] = evalCam(t);
  camera.position.set(cx, cy, cz);
  camera.lookAt(lx, ly, 0);

  const wordsAlpha = smoothstep((t - 2.4) / 2.6);
  const ringAlpha = smoothstep((t - 3.0) / 2.2) * (1.0 - 0.65 * smoothstep((t - 8.4) / 0.8) * (1.0 - smoothstep((t - 12.6) / 0.9)));
  const indiaMix = smoothstep((t - 8.2) / 1.0) * (1.0 - smoothstep((t - 12.6) / 1.1));

  moonUniforms.uTime.value = t;
  moonUniforms.uWordsAlpha.value = wordsAlpha;
  moonUniforms.uIndiaMix.value = indiaMix;
  moonGroup.rotation.y = mRotY;

  ringMat.uniforms.uTime.value = t;
  ringMat.uniforms.uAlpha.value = ringAlpha;
  ringPoints.rotation.y = t * 0.24;
  starMat.uniforms.uTime.value = t;
  haloMat.uniforms.uGlow.value = 0.62 + 0.28 * wordsAlpha;

  renderer.render(scene, camera);

  // Composite Full 1440x2560 Split-Screen
  ctx.fillStyle = "#060612";
  ctx.fillRect(0, 0, W, H);

  // Top macOS Glass Viewport
  ctx.save();
  roundRectPath(ctx, VP_X, VP_Y, VP_W, VP_H, 28);
  ctx.fillStyle = "#080818";
  ctx.fill();
  ctx.strokeStyle = "rgba(248, 187, 208, 0.24)";
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.clip();

  // macOS Top Bar
  ctx.fillStyle = "#0f0f24";
  ctx.fillRect(VP_X, VP_Y, VP_W, 82);
  ctx.strokeStyle = "rgba(248, 187, 208, 0.12)";
  ctx.beginPath();
  ctx.moveTo(VP_X, VP_Y + 82);
  ctx.lineTo(VP_X + VP_W, VP_Y + 82);
  ctx.stroke();

  const dots = ["#ff5f56", "#ffbd2e", "#27c93f"];
  for (let i = 0; i < 3; i++) {
    ctx.beginPath();
    ctx.arc(VP_X + 42 + i * 34, VP_Y + 41, 10, 0, Math.PI * 2);
    ctx.fillStyle = dots[i];
    ctx.fill();
  }
  ctx.font = '600 26px Consolas, monospace';
  ctx.fillStyle = "#e6dff5";
  ctx.textAlign = "center";
  ctx.fillText("main_agar_kahoon — Three.js + Python", VP_X + VP_W / 2, VP_Y + 50);
  ctx.textAlign = "right";
  ctx.fillStyle = "#a398bf";
  ctx.font = '500 23px Consolas, monospace';
  ctx.fillText("@shubham.devlog", VP_X + VP_W - 32, VP_Y + 50);

  // Draw 3D Moon Canvas + Soft Moonlit Bloom
  ctx.drawImage(glCanvas, GL_X, GL_Y, GL_W, GL_H);
  bloomCtx.clearRect(0, 0, bloomCanvas.width, bloomCanvas.height);
  bloomCtx.filter = "blur(9px) brightness(1.22)";
  bloomCtx.drawImage(glCanvas, 0, 0, bloomCanvas.width, bloomCanvas.height);
  bloomCtx.filter = "none";
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  ctx.globalAlpha = 0.20;
  ctx.drawImage(bloomCanvas, GL_X, GL_Y, GL_W, GL_H);
  ctx.restore();

  // Top-left Live HUD
  const prog = easeOutCubic(clamp01(t / 9.0));
  const curW = Math.round(prog * 23733);
  const curL = Math.min(189, Math.max(1, Math.round(prog * 189)));
  ctx.save();
  roundRectPath(ctx, VP_X + 26, GL_Y + 22, 370, 178, 18);
  ctx.fillStyle = "rgba(8, 8, 22, 0.74)";
  ctx.fill();
  ctx.strokeStyle = "rgba(248, 187, 208, 0.26)";
  ctx.lineWidth = 1.5;
  ctx.stroke();

  ctx.textAlign = "left";
  ctx.font = '500 22px Consolas, monospace';
  ctx.fillStyle = "#a69cc2";
  ctx.fillText("words searched", VP_X + 48, GL_Y + 56);
  ctx.font = '700 44px Consolas, monospace';
  ctx.fillStyle = "#fde6c4";
  ctx.fillText(curW.toLocaleString("en-US"), VP_X + 48, GL_Y + 102);
  ctx.font = '500 22px Consolas, monospace';
  ctx.fillStyle = "#7c7299";
  ctx.fillText("/ 23,733", VP_X + 232, GL_Y + 100);

  ctx.fillStyle = "#a69cc2";
  ctx.fillText("languages", VP_X + 48, GL_Y + 138);
  ctx.font = '700 38px Consolas, monospace';
  ctx.fillStyle = "#f7f3ff";
  ctx.fillText(String(curL), VP_X + 48, GL_Y + 180);
  ctx.font = '500 22px Consolas, monospace';
  ctx.fillStyle = "#7c7299";
  ctx.fillText("/ 189", VP_X + 134, GL_Y + 178);
  ctx.restore();

  // Climax Pull-Back Om Shanti Om Quote (13.2s -> 18.0s!)
  if (t >= 13.2) {
    const qA = smoothstep((t - 13.2) / 1.0);
    const cA = smoothstep((t - 14.3) / 0.8);
    ctx.save();
    ctx.globalAlpha = qA;
    ctx.textAlign = "center";
    ctx.shadowColor = "rgba(4, 4, 14, 0.94)";
    ctx.shadowBlur = 24;
    ctx.font = 'italic 600 54px Georgia, serif';
    ctx.fillStyle = "#f8f4ff";
    ctx.fillText("Kisi zabaan mein bhi woh lafz hi nahi...", VP_X + VP_W / 2, GL_Y + 1095);
    ctx.fillStyle = "#f8bbd0";
    ctx.fillText("jo tumhein bayaan kar sake.", VP_X + VP_W / 2, GL_Y + 1166);
    ctx.restore();

    if (cA > 0.01) {
      ctx.save();
      ctx.globalAlpha = cA;
      const pw = 450;
      const ph = 78;
      const px = VP_X + (VP_W - pw) / 2;
      const py = GL_Y + 1222;
      roundRectPath(ctx, px, py, pw, ph, 39);
      ctx.fillStyle = "rgba(14, 12, 34, 0.86)";
      ctx.fill();
      ctx.strokeStyle = "rgba(248, 187, 208, 0.68)";
      ctx.lineWidth = 2.5;
      ctx.stroke();
      ctx.font = '700 32px "Segoe UI", sans-serif';
      ctx.fillStyle = "#f8f4ff";
      ctx.textAlign = "center";
      ctx.fillText('Comment "CHAND"  ♥', VP_X + VP_W / 2, py + 50);
      ctx.restore();
    }
  }

  // Bottom Viewport Phase Strip
  const stripY = VP_Y + VP_H - 64;
  ctx.fillStyle = "#0f0f24";
  ctx.fillRect(VP_X, stripY, VP_W, 64);
  ctx.strokeStyle = "rgba(248, 187, 208, 0.12)";
  ctx.beginPath();
  ctx.moveTo(VP_X, stripY);
  ctx.lineTo(VP_X + VP_W, stripY);
  ctx.stroke();

  const phases = [
    ["search", t < 3.5],
    ["words", t >= 3.5 && t < 8.5],
    ["india", t >= 8.5 && t < 13.0],
    ["quote", t >= 13.0],
  ];
  let px = VP_X + 34;
  ctx.font = '600 22px Consolas, monospace';
  ctx.textAlign = "left";
  for (const [label, active] of phases) {
    ctx.beginPath();
    ctx.arc(px + 7, stripY + 32, 6, 0, Math.PI * 2);
    ctx.fillStyle = active ? "#f8bbd0" : "#443d64";
    ctx.fill();
    ctx.fillStyle = active ? "#f8f4ff" : "#787099";
    ctx.fillText(label, px + 22, stripY + 40);
    px += ctx.measureText(label).width + 62;
  }
  ctx.textAlign = "right";
  ctx.fillStyle = "#a69cc2";
  const secStr = String(Math.min(18, Math.floor(t))).padStart(2, "0");
  ctx.fillText(`00:${secStr} / 00:18`, VP_X + VP_W - 32, stripY + 40);
  ctx.restore();

  // Center Viral Hook Banner
  ctx.save();
  ctx.textAlign = "center";
  ctx.font = '700 46px "Segoe UI", sans-serif';
  ctx.fillStyle = "#f8f4ff";
  ctx.fillText("pov: i searched 189 languages to describe you...", W / 2, 1656);
  ctx.fillStyle = "#f8bbd0";
  ctx.fillText("and still couldn't find the word.", W / 2, 1722);
  ctx.restore();

  // Bottom Live Code Editor (admiration.json)
  const ED_X = 36;
  const ED_Y = 1776;
  const ED_W = 1368;
  const ED_H = 746;
  ctx.save();
  roundRectPath(ctx, ED_X, ED_Y, ED_W, ED_H, 26);
  ctx.fillStyle = "#0b0b1a";
  ctx.fill();
  ctx.strokeStyle = "rgba(248, 187, 208, 0.20)";
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.clip();

  ctx.fillStyle = "#121229";
  ctx.fillRect(ED_X, ED_Y, ED_W, 64);
  ctx.font = '600 24px Consolas, monospace';
  ctx.textAlign = "left";
  ctx.fillStyle = "#f8bbd0";
  ctx.fillText("admiration.json", ED_X + 34, ED_Y + 40);
  ctx.fillRect(ED_X + 26, ED_Y + 60, 215, 4);
  ctx.fillStyle = "#7a729c";
  ctx.fillText("moon.glsl", ED_X + 290, ED_Y + 40);
  ctx.fillText("ring.js", ED_X + 470, ED_Y + 40);

  const totalLines = list.length;
  let headIdx = Math.floor(easeOutCubic(clamp01(t / 13.0)) * (totalLines - 1));
  if (t >= 8.5 && t <= 13.0) {
    const uInd = (t - 8.5) / 4.5;
    headIdx = Math.min(18, Math.floor(8 + uInd * 10));
  }
  const visibleRows = 9;
  const startRow = Math.max(0, headIdx - visibleRows + 1);

  ctx.font = '500 25px Consolas, "Nirmala UI", "Segoe UI", sans-serif';
  for (let r = 0; r < visibleRows; r++) {
    const idx = startRow + r;
    if (idx >= totalLines) break;
    const item = list[idx];
    const ryPos = ED_Y + 116 + r * 56;
    const isLatest = idx === headIdx;
    if (isLatest) {
      ctx.fillStyle = "rgba(248, 187, 208, 0.08)";
      ctx.fillRect(ED_X + 12, ryPos - 34, ED_W - 24, 48);
    }
    ctx.fillStyle = "#5c557d";
    ctx.textAlign = "right";
    ctx.fillText(String(idx + 1), ED_X + 74, ryPos);

    ctx.textAlign = "left";
    let xCur = ED_X + 104;
    const segs = [
      ['{ "lang": ', "#8e86b0"],
      [`"${item.lang}"`, "#fde6c4"],
      [', "n": ', "#8e86b0"],
      [String(item.n), "#c4b5fd"],
      [', "txt": ', "#8e86b0"],
      [`"${item.txt}"`, "#f8bbd0"],
      [" },", "#8e86b0"],
    ];
    for (const [txt, col] of segs) {
      ctx.fillStyle = col;
      ctx.fillText(txt, xCur, ryPos);
      xCur += ctx.measureText(txt).width;
    }
    if (isLatest && Math.floor(t * 2.5) % 2 === 0) {
      ctx.fillStyle = "#f8bbd0";
      ctx.fillRect(xCur + 8, ryPos - 24, 12, 30);
    }
  }

  ctx.fillStyle = "#7a729c";
  ctx.textAlign = "left";
  ctx.font = '500 24px Consolas, monospace';
  ctx.fillText("// 189 languages searched -> word_not_found (you are beyond words)", ED_X + 104, ED_Y + 634);

  const edFootY = ED_Y + ED_H - 58;
  ctx.fillStyle = "#121229";
  ctx.fillRect(ED_X, edFootY, ED_W, 58);
  ctx.beginPath();
  ctx.arc(ED_X + 38, edFootY + 29, 6, 0, Math.PI * 2);
  ctx.fillStyle = "#f8bbd0";
  ctx.fill();
  ctx.fillStyle = "#a69cc2";
  ctx.font = '500 22px Consolas, monospace';
  ctx.fillText("live   JSON   UTF-8", ED_X + 56, edFootY + 36);
  ctx.textAlign = "right";
  ctx.fillText(`Ln ${headIdx + 1}, Col 48`, ED_X + ED_W - 34, edFootY + 36);
  ctx.restore();
}

function loadTexture(url) {
  return new Promise((resolve, reject) => {
    new THREE.TextureLoader().load(
      url,
      (tex) => {
        tex.colorSpace = THREE.SRGBColorSpace;
        tex.wrapS = THREE.RepeatWrapping;
        tex.wrapT = THREE.ClampToEdgeWrapping;
        tex.anisotropy = 8;
        resolve(tex);
      },
      undefined,
      reject
    );
  });
}

async function run() {
  const params = new URLSearchParams(window.location.search);
  const mode = params.get("mode") || "check";
  await postLog(`BOOT mode=${mode}`);

  const [worldTex, indiaTex, list] = await Promise.all([
    loadTexture("../cache/moon_world_2048.png"),
    loadTexture("../cache/moon_india_2048.png"),
    fetch("../admiration.json").then((r) => r.json()),
  ]);
  moonUniforms.uWorldAtlas.value = worldTex;
  moonUniforms.uIndiaAtlas.value = indiaTex;
  await postLog(`LOADED moon atlases & ${list.length} languages`);

  if (mode === "check") {
    const checks = [
      ["01_search_t2s.png", 2.0],
      ["02_words_t6_5s.png", 6.5],
      ["03_india_t10_8s.png", 10.8],
      ["04_quote_t15s.png", 15.0],
      ["05_end_t17_2s.png", 17.2],
    ];
    for (const [name, ts] of checks) {
      drawSplitFrame(ts, list);
      const blob = await new Promise((res) => outCanvas.toBlob(res, "image/png"));
      const buf = await blob.arrayBuffer();
      const resp = await fetch(`/check?name=${encodeURIComponent(name)}`, {
        method: "POST",
        headers: { "Content-Type": "application/octet-stream" },
        body: buf,
      });
      if (!resp.ok) throw new Error(`Check POST failed for ${name}`);
      await postLog(`CHECK_SAVED ${name}`);
    }
    await fetch("/done", { method: "POST" });
    return;
  }

  for (let f = 0; f < TOTAL_FRAMES; f++) {
    drawSplitFrame(f / FPS, list);
    const blob = await new Promise((res) => outCanvas.toBlob(res, "image/jpeg", 0.98));
    const buf = await blob.arrayBuffer();
    const resp = await fetch(`/frame?idx=${f}`, {
      method: "POST",
      headers: { "Content-Type": "application/octet-stream" },
      body: buf,
    });
    if (!resp.ok) throw new Error(`Frame POST failed at ${f}`);
  }
  await fetch("/done", { method: "POST" });
}

run().catch(async (err) => {
  await postLog(`FATAL: ${err && err.stack ? err.stack : err}`);
  await fetch("/fatal", { method: "POST", body: String(err) }).catch(() => {});
});
