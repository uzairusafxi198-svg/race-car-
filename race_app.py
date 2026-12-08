import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ABUZAR - Turbo Racer",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
            max-width: 1100px;
        }
        .abuzar-hero {
            text-align: center;
            margin-bottom: 0.7rem;
            padding: 0.6rem 1.2rem;
            border-radius: 18px;
            background: radial-gradient(circle at top, #172554 0%, #070b14 100%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            box-shadow: 0 14px 32px rgba(0, 0, 0, 0.45);
        }
        .abuzar-title {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            font-size: clamp(2.8rem, 6.8vw, 5rem);
            font-weight: 900;
            letter-spacing: 0.24em;
            margin: 0;
            line-height: 1.05;
            background: linear-gradient(90deg, #ef4444, #facc15, #38bdf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-transform: uppercase;
        }
        .abuzar-subtitle {
            color: #94a3b8;
            font-size: 0.9rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            margin-top: 0.25rem;
            font-weight: 700;
        }
    </style>
    <div class="abuzar-hero">
        <h1 class="abuzar-title">ABUZAR</h1>
        <div class="abuzar-subtitle">Turbo Racer &bull; Highway Street Sprint</div>
    </div>
    """,
    unsafe_allow_html=True,
)

RACE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>ABUZAR Turbo Racers</title>
<style>
  :root {
    --bg: #070b14;
    --panel: rgba(15, 23, 42, 0.88);
    --border: rgba(255, 255, 255, 0.14);
    --accent: #38bdf8;
    --gold: #facc15;
    --danger: #ef4444;
    --text: #f8fafc;
    --muted: #94a3b8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }

  body {
    background: transparent;
    color: var(--text);
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    padding: 4px;
    overflow: hidden;
  }

  .game-wrapper {
    position: relative;
    width: 100%;
    max-width: 490px;
    aspect-ratio: 3 / 4;
    max-height: 650px;
    border-radius: 22px;
    overflow: hidden;
    border: 2px solid var(--border);
    box-shadow: 0 22px 50px rgba(0, 0, 0, 0.65);
    background: #111827;
  }

  canvas {
    display: block;
    width: 100%;
    height: 100%;
  }

  .hud {
    position: absolute;
    top: 12px;
    left: 12px;
    right: 12px;
    display: flex;
    justify-content: space-between;
    gap: 8px;
    pointer-events: none;
    z-index: 10;
  }

  .hud-box {
    background: var(--panel);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 7px 12px;
    min-width: 90px;
    text-align: center;
  }

  .hud-label {
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    font-weight: 800;
  }

  .hud-val {
    font-size: 17px;
    font-weight: 900;
    color: #fff;
  }

  .nitro-bar-wrap {
    width: 100%;
    height: 6px;
    background: rgba(255,255,255,0.12);
    border-radius: 4px;
    margin-top: 4px;
    overflow: hidden;
  }

  .nitro-bar {
    height: 100%;
    width: 100%;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    transition: width 0.08s linear;
  }

  .touch-controls {
    position: absolute;
    bottom: 14px;
    left: 14px;
    right: 14px;
    display: flex;
    justify-content: space-between;
    z-index: 15;
    pointer-events: none;
  }

  .touch-group {
    display: flex;
    gap: 10px;
    pointer-events: auto;
  }

  .t-btn {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    background: rgba(15, 23, 42, 0.72);
    border: 1.5px solid rgba(255,255,255,0.22);
    color: #fff;
    font-size: 20px;
    font-weight: 900;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    backdrop-filter: blur(6px);
  }
  .t-btn:active { background: rgba(56, 189, 248, 0.45); transform: scale(0.94); }

  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(7, 11, 20, 0.86);
    backdrop-filter: blur(8px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
    z-index: 25;
    gap: 14px;
  }

  .overlay h2 {
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 0.06em;
  }

  .overlay p {
    color: var(--muted);
    font-size: 13.5px;
    max-width: 340px;
    line-height: 1.5;
  }

  .controls-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    justify-content: center;
    margin: 4px 0;
  }

  select, .btn {
    padding: 11px 16px;
    border-radius: 12px;
    font-weight: 800;
    font-size: 13.5px;
    border: 1px solid var(--border);
    cursor: pointer;
  }

  select {
    background: #0f172a;
    color: #fff;
  }

  .btn-start {
    background: linear-gradient(135deg, #ef4444, #dc2626);
    color: #fff;
    border: none;
    box-shadow: 0 8px 20px rgba(239, 68, 68, 0.45);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 12px 28px;
  }
  .btn-start:hover { filter: brightness(1.1); transform: translateY(-1px); }

  .hidden { display: none !important; }
</style>
</head>
<body>

<div class="game-wrapper">
  <div class="hud">
    <div class="hud-box">
      <div class="hud-label">Score</div>
      <div id="scoreVal" class="hud-val">0</div>
    </div>
    <div class="hud-box">
      <div class="hud-label">Speed</div>
      <div id="speedVal" class="hud-val">0 km/h</div>
    </div>
    <div class="hud-box">
      <div class="hud-label">Nitro</div>
      <div class="nitro-bar-wrap"><div id="nitroBar" class="nitro-bar"></div></div>
    </div>
  </div>

  <canvas id="gameCanvas" width="480" height="640"></canvas>

  <div class="touch-controls">
    <div class="touch-group">
      <button class="t-btn" id="btnLeft">◀</button>
      <button class="t-btn" id="btnRight">▶</button>
    </div>
    <div class="touch-group">
      <button class="t-btn" id="btnNitro" style="border-color:#38bdf8; color:#38bdf8;">⚡</button>
    </div>
  </div>

  <div id="menuOverlay" class="overlay">
    <div style="font-size:46px;">🏎️</div>
    <h2 id="menuTitle">STREET SPRINT</h2>
    <p id="menuDesc">
      Click inside the track, then steer with <strong>← / →</strong> (or <strong>A / D</strong>) and hold <strong>Space / Shift</strong> for Nitro.
    </p>
    <div class="controls-row">
      <select id="difficultySelect">
        <option value="easy">Easy Traffic</option>
        <option value="medium" selected>Medium Traffic</option>
        <option value="hard">Hard — Extreme Rush</option>
      </select>
      <select id="carColorSelect">
        <option value="#ef4444">Crimson GT</option>
        <option value="#38bdf8">Cobalt Interceptor</option>
        <option value="#22c55e">Venom Green</option>
        <option value="#facc15">Solar Yellow</option>
      </select>
    </div>
    <button id="startBtn" class="btn btn-start">Start Race</button>
  </div>
</div>

<script>
(() => {
  const canvas = document.getElementById('gameCanvas');
  const ctx = canvas.getContext('2d');

  const scoreEl = document.getElementById('scoreVal');
  const speedEl = document.getElementById('speedVal');
  const nitroBarEl = document.getElementById('nitroBar');
  const menuOverlay = document.getElementById('menuOverlay');
  const menuTitle = document.getElementById('menuTitle');
  const menuDesc = document.getElementById('menuDesc');
  const startBtn = document.getElementById('startBtn');
  const diffSelect = document.getElementById('difficultySelect');
  const colorSelect = document.getElementById('carColorSelect');

  const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  function beep(freq, type = 'sine', dur = 0.08, vol = 0.12) {
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(vol, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + dur);
  }

  const ROAD_LEFT = 65;
  const ROAD_RIGHT = canvas.width - 65;
  const ROAD_WIDTH = ROAD_RIGHT - ROAD_LEFT;
  const LANES = 4;
  const LANE_WIDTH = ROAD_WIDTH / LANES;

  const keys = { left: false, right: false, nitro: false };

  let running = false;
  let score = 0;
  let bestScore = 0;
  let roadOffset = 0;
  let baseSpeed = 5.5;
  let spawnRate = 65;
  let frameCount = 0;

  const player = {
    x: canvas.width / 2 - 22,
    y: canvas.height - 125,
    w: 44,
    h: 78,
    vx: 0,
    nitro: 100,
    color: '#ef4444'
  };

  let enemies = [];
  let pickups = [];
  const ENEMY_COLORS = ['#64748b', '#eab308', '#8b5cf6', '#ec4899', '#14b8a6', '#f97316'];

  function resetGame() {
    const diff = diffSelect.value;
    if (diff === 'easy') { baseSpeed = 4.6; spawnRate = 82; }
    else if (diff === 'hard') { baseSpeed = 7.2; spawnRate = 46; }
    else { baseSpeed = 5.8; spawnRate = 62; }

    player.color = colorSelect.value;
    player.x = canvas.width / 2 - player.w / 2;
    player.vx = 0;
    player.nitro = 100;

    score = 0;
    frameCount = 0;
    enemies = [];
    pickups = [];
    running = true;
    menuOverlay.classList.add('hidden');
    window.focus();
    requestAnimationFrame(loop);
  }

  function spawnEntities() {
    if (frameCount % spawnRate === 0) {
      const lane = Math.floor(Math.random() * LANES);
      const x = ROAD_LEFT + lane * LANE_WIDTH + (LANE_WIDTH - 44) / 2;
      const tooClose = enemies.some(e => Math.abs(e.x - x) < 35 && e.y < 140);
      if (!tooClose) {
        enemies.push({
          x,
          y: -95,
          w: 44,
          h: 78,
          speed: baseSpeed * (0.45 + Math.random() * 0.3),
          color: ENEMY_COLORS[Math.floor(Math.random() * ENEMY_COLORS.length)]
        });
      }
    }

    if (frameCount % 95 === 0) {
      const lane = Math.floor(Math.random() * LANES);
      const x = ROAD_LEFT + lane * LANE_WIDTH + LANE_WIDTH / 2;
      const type = Math.random() < 0.35 ? 'nitro' : 'coin';
      pickups.push({ x, y: -30, r: 13, type });
    }
  }

  function drawCar(x, y, w, h, color, isPlayer = false, boosting = false) {
    ctx.save();
    ctx.fillStyle = 'rgba(0,0,0,0.42)';
    ctx.beginPath();
    ctx.roundRect(x + 4, y + 6, w, h, 10);
    ctx.fill();

    if (isPlayer && boosting) {
      ctx.fillStyle = Math.random() > 0.5 ? '#38bdf8' : '#facc15';
      ctx.beginPath();
      ctx.moveTo(x + 10, y + h);
      ctx.lineTo(x + w / 2, y + h + 22 + Math.random() * 14);
      ctx.lineTo(x + w - 10, y + h);
      ctx.closePath();
      ctx.fill();
    }

    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, 10);
    ctx.fill();

    ctx.fillStyle = 'rgba(255,255,255,0.22)';
    ctx.fillRect(x + w / 2 - 4, y + 2, 8, h - 4);

    ctx.fillStyle = '#0f172a';
    ctx.beginPath();
    ctx.roundRect(x + 6, y + 16, w - 12, 18, 4);
    ctx.roundRect(x + 7, y + h - 24, w - 14, 12, 3);
    ctx.fill();

    ctx.fillStyle = isPlayer ? '#fef08a' : '#f87171';
    ctx.fillRect(x + 5, y + 2, 8, 4);
    ctx.fillRect(x + w - 13, y + 2, 8, 4);
    ctx.restore();
  }

  function drawRoad(currentSpeed) {
    ctx.fillStyle = '#064e3b';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = '#1e293b';
    ctx.fillRect(ROAD_LEFT, 0, ROAD_WIDTH, canvas.height);

    roadOffset = (roadOffset + currentSpeed) % 48;
    for (let y = -48; y < canvas.height + 48; y += 24) {
      const isRed = Math.floor((y + roadOffset) / 24) % 2 === 0;
      ctx.fillStyle = isRed ? '#ef4444' : '#f8fafc';
      ctx.fillRect(ROAD_LEFT - 10, y + roadOffset, 10, 24);
      ctx.fillRect(ROAD_RIGHT, y + roadOffset, 10, 24);
    }

    ctx.strokeStyle = 'rgba(255, 255, 255, 0.45)';
    ctx.lineWidth = 3;
    ctx.setLineDash([24, 24]);
    ctx.lineDashOffset = -roadOffset;

    for (let i = 1; i < LANES; i++) {
      const lx = ROAD_LEFT + i * LANE_WIDTH;
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx, canvas.height);
      ctx.stroke();
    }
    ctx.setLineDash([]);
  }

  function checkCollision(a, b) {
    const pad = 5;
    return (
      a.x + pad < b.x + b.w - pad &&
      a.x + a.w - pad > b.x + pad &&
      a.y + pad < b.y + b.h - pad &&
      a.y + a.h - pad > b.y + pad
    );
  }

  function endGame() {
    running = false;
    beep(130, 'sawtooth', 0.35, 0.22);
    if (score > bestScore) bestScore = score;
    menuTitle.textContent = 'CRASHED!';
    menuDesc.innerHTML = `Final Score: <strong>${score}</strong> &bull; Best: <strong>${bestScore}</strong><br/>Choose settings and race again!`;
    startBtn.textContent = 'Race Again';
    menuOverlay.classList.remove('hidden');
  }

  function loop() {
    if (!running) return;
    frameCount++;

    const boosting = keys.nitro && player.nitro > 1;
    if (boosting) player.nitro = Math.max(0, player.nitro - 0.65);
    else player.nitro = Math.min(100, player.nitro + 0.14);

    const difficultyRamp = Math.min(4.5, score / 1800);
    const currentSpeed = (baseSpeed + difficultyRamp) * (boosting ? 1.55 : 1);

    const accel = 0.85;
    if (keys.left) player.vx -= accel;
    if (keys.right) player.vx += accel;
    player.vx *= 0.86;
    player.x += player.vx;

    if (player.x < ROAD_LEFT + 4) { player.x = ROAD_LEFT + 4; player.vx = 0; }
    if (player.x + player.w > ROAD_RIGHT - 4) { player.x = ROAD_RIGHT - 4 - player.w; player.vx = 0; }

    drawRoad(currentSpeed);
    spawnEntities();

    for (let i = pickups.length - 1; i >= 0; i--) {
      const pk = pickups[i];
      pk.y += currentSpeed * 0.92;

      ctx.beginPath();
      ctx.arc(pk.x, pk.y, pk.r, 0, Math.PI * 2);
      ctx.fillStyle = pk.type === 'nitro' ? '#38bdf8' : '#facc15';
      ctx.fill();
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2;
      ctx.stroke();

      ctx.fillStyle = '#0f172a';
      ctx.font = 'bold 12px sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(pk.type === 'nitro' ? '⚡' : '$', pk.x, pk.y + 1);

      const box = { x: pk.x - pk.r, y: pk.y - pk.r, w: pk.r * 2, h: pk.r * 2 };
      if (checkCollision(player, box)) {
        if (pk.type === 'nitro') {
          player.nitro = Math.min(100, player.nitro + 38);
          beep(740, 'triangle', 0.12, 0.14);
        } else {
          score += 100;
          beep(880, 'sine', 0.09, 0.12);
        }
        pickups.splice(i, 1);
        continue;
      }

      if (pk.y > canvas.height + 40) pickups.splice(i, 1);
    }

    for (let i = enemies.length - 1; i >= 0; i--) {
      const e = enemies[i];
      e.y += currentSpeed - e.speed * 0.45;
      drawCar(e.x, e.y, e.w, e.h, e.color, false, false);

      if (checkCollision(player, e)) {
        endGame();
        return;
      }

      if (e.y > canvas.height + 100) {
        enemies.splice(i, 1);
        score += 25;
      }
    }

    drawCar(player.x, player.y, player.w, player.h, player.color, true, boosting);

    if (frameCount % 5 === 0) score += boosting ? 3 : 1;
    scoreEl.textContent = score;
    speedEl.textContent = `${Math.round(currentSpeed * 24)} km/h`;
    nitroBarEl.style.width = `${player.nitro}%`;

    requestAnimationFrame(loop);
  }

  window.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') keys.left = true;
    if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') keys.right = true;
    if (e.code === 'Space' || e.key === 'Shift') {
      if (running) e.preventDefault();
      keys.nitro = true;
    }
  });

  window.addEventListener('keyup', (e) => {
    if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') keys.left = false;
    if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') keys.right = false;
    if (e.code === 'Space' || e.key === 'Shift') keys.nitro = false;
  });

  const bindHold = (id, prop) => {
    const el = document.getElementById(id);
    el.addEventListener('pointerdown', (e) => { e.preventDefault(); keys[prop] = true; });
    el.addEventListener('pointerup', () => keys[prop] = false);
    el.addEventListener('pointerleave', () => keys[prop] = false);
  };
  bindHold('btnLeft', 'left');
  bindHold('btnRight', 'right');
  bindHold('btnNitro', 'nitro');

  startBtn.addEventListener('click', resetGame);
})();
</script>
</body>
</html>
"""

components.html(RACE_HTML, height=675, scrolling=False)
