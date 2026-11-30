// ================= T02 «Nərdivan» səhnəsi =================
const INK = '#1F2A3D', GREEN = '#26D67F';
const PAL_BOY = { skin: '#E3A97F', shirt: '#2F7DE1', pants: '#2F3B55', shoes: '#F4F4F4', hair: '#2B1E16', far: .8 };
const PAL_GIRL = { skin: '#EDB892', shirt: '#F06C8B', pants: '#3B3350', shoes: '#F4F4F4', hair: '#5A3422', far: .8 };
const NST = 31, WALLX = NST * SW, ROOF = NST * RISE;          // divar 9.3 m, dam 5.58 m
const WIN = [WALLX + .35, 3.75, 1.1, 1.15];                     // pəncərə x, y, w, h
const LB = [WALLX - 1.0, 0], LTOP = [WALLX - .02, 4.15];       // nərdivan
const LLEN = Math.hypot(LTOP[0] - LB[0], LTOP[1]), A0 = Math.atan2(LTOP[0] - LB[0], LTOP[1]);
const GIRL_X = LB[0] - .62, CAR_STOP = 1.6;
const TT = T.times;
T.climb = t => 2.9 * eio(clamp(t / TT.climbEnd));
const pt = (p, a) => [LB[0] + Math.sin(a) * p, LB[1] + Math.cos(a) * p];  // nərdivan üzrə nöqtə (bucaq a)
const shiftP = (p, dx) => { p.hip[0] += dx; p.fN[0] += dx; p.fF[0] += dx; return p; };

function dayAt(t) { const D = T.days; let d = D[0][1]; for (let i = 0; i < D.length - 1; i++) { const [a, d0] = D[i], [b, d1] = D[i + 1]; if (t >= a) { let u = clamp((t - a) / (b - a)); u = u * u * (3 - 2 * u); d = d0 + (d1 - d0) * u; } } return d; }

// ---------- kamera ----------
function cam(cx, cy, s) { C = { cx, cy, s, ox: 0, oy: 0, w: W, h: H }; }
function camAt(t) {
  if (t >= TT.herUp && t < TT.wide) { const u = eio(seg(t, TT.herUp + .2, TT.wide - .1)); return cam(lerp(.4, 1.4, u), lerp(1.5, 4.6, u), lerp(240, 175, u)); }
  if (t >= TT.build && t < TT.herUp) { const n = Math.min(NST, stepsAt(t)), x = Math.max(-.45, (n - 1.15) * SW), k = eio(seg(t, TT.top, TT.herUp)); return cam(lerp(x + .5, WALLX + .6, k), n * RISE + 1.1 + .2 * k, 230); }
  if (t >= TT.wide) { const u = eio(seg(t, TT.wide, TT.wide + 1.4)); return cam(lerp(WALLX + .6, 5.4, u), lerp(ROOF + 1.3, 5.6, u), Math.exp(lerp(Math.log(230), Math.log(92), u))); }
  const K = T.cams; let a = K[0];
  for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0]) a = K[i];
  const i = K.indexOf(a), b = K[i + 1];
  if (!b || b[4] === 'cut') return cam(a[1], a[2], a[3]);
  const u = eio(seg(t, a[0], b[0]));
  cam(lerp(a[1], b[1], u), lerp(a[2], b[2], u), Math.exp(lerp(Math.log(a[3]), Math.log(b[3]), u)));
}

// ---------- fon ----------
function sky(t) {
  const rain = rainAt(t), dusk = bump(t, 9.8, 1.6), dawn = seg(t, 19.6, 21.5);
  const top = dawn > 0 ? mixC('#7FC4F0', '#F7A86B', dawn) : mixC('#7FC4F0', '#5D6F8A', clamp(dusk * .9 + rain * .8));
  const bot = dawn > 0 ? mixC('#DDF1FB', '#FFE2A8', dawn) : mixC('#DDF1FB', '#A9B4C2', clamp(dusk * .9 + rain * .8));
  const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); X.fillStyle = g; X.fillRect(0, 0, W, H);
  if (dawn > 0) { X.globalAlpha = dawn; const sx0 = sx(WALLX + 6), sy0 = sy(ROOF + 1.2 + 3 * dawn); const sg = X.createRadialGradient(sx0, sy0, 0, sx0, sy0, C.s * 3.5); sg.addColorStop(0, 'rgba(255,236,170,1)'); sg.addColorStop(.12, 'rgba(255,214,120,.9)'); sg.addColorStop(1, 'rgba(255,190,110,0)'); X.fillStyle = sg; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }
  // uzaq şəhər (paralaks)
  for (const [k, col, hmax, par] of [[0, '#B9C7D6', 7, .25], [1, '#9FB0C4', 4.5, .45]]) {
    X.fillStyle = mixC(col, '#8A93A3', clamp(rain + dusk * .6)); const pc = C.cx * (1 - par);
    for (let i = -30; i < 60; i++) { const bx = i * 1.6 + pc, bh = 1.5 + R(i * 7 + k) * hmax, bw = 1.1 + R(i + 3) * .5;
      const x0 = sx(bx), x1 = sx(bx + bw); if (x1 < 0 || x0 > W) continue; X.fillRect(x0, sy(bh), x1 - x0, sy(0) - sy(bh) + 2); }
  }
  // yer
  X.fillStyle = mixC('#CFC6B8', '#8F8C88', clamp(rain + dusk * .5)); X.fillRect(0, sy(0), W, H - sy(0));
  X.fillStyle = mixC('#B5AB9C', '#77746F', clamp(rain + dusk * .5)); X.fillRect(0, sy(0), W, C.s * .08);
}
function mixC(a, b, u) { const h = s => [1, 3, 5].map(i => parseInt(s.substr(i, 2), 16)); const A = h(a), B = h(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], clamp(u)))).join(',')})`; }

function building(t) {
  const x0 = sx(WALLX), x1 = sx(WALLX + 8), y0 = sy(ROOF), yb = sy(0);
  X.fillStyle = '#C9744F'; X.fillRect(x0, y0, x1 - x0, yb - y0);
  X.strokeStyle = 'rgba(120,55,35,.35)'; X.lineWidth = Math.max(1, C.s * .012);
  for (let r = 0; r * .18 < ROOF; r++) { const yy = sy(r * .18); X.beginPath(); X.moveTo(x0, yy); X.lineTo(x1, yy); X.stroke();
    for (let c = 0; c < 30; c++) { const xx = sx(WALLX + c * .42 + (r % 2) * .21); if (xx > x0 && xx < x1) { X.beginPath(); X.moveTo(xx, yy); X.lineTo(xx, sy(r * .18 + .18)); X.stroke(); } } }
  X.fillStyle = '#A85E3E'; X.fillRect(x0 - C.s * .12, y0 - C.s * .2, x1 - x0 + C.s * .12, C.s * .22);   // parapet
  // pəncərə (arzu): isti işıq
  const [wx, wy, ww, wh] = WIN, glow = .8 + .2 * Math.sin(t * 2);
  const g = X.createRadialGradient(sx(wx + ww / 2), sy(wy + wh / 2), 0, sx(wx + ww / 2), sy(wy + wh / 2), C.s * 1.6);
  g.addColorStop(0, `rgba(255,214,120,${.55 * glow})`); g.addColorStop(1, 'rgba(255,214,120,0)'); X.fillStyle = g; X.fillRect(sx(wx - 1.5), sy(wy + wh + 1.5), C.s * (ww + 3), C.s * (wh + 3));
  X.fillStyle = '#FFE08A'; X.fillRect(sx(wx), sy(wy + wh), C.s * ww, C.s * wh);
  X.fillStyle = '#F7C04A'; X.fillRect(sx(wx), sy(wy + wh), C.s * ww * .18, C.s * wh); X.fillRect(sx(wx + ww * .82), sy(wy + wh), C.s * ww * .18, C.s * wh);
  X.strokeStyle = '#FFFFFF'; X.lineWidth = C.s * .06; X.strokeRect(sx(wx), sy(wy + wh), C.s * ww, C.s * wh);
  X.fillStyle = '#F4F1EA'; X.fillRect(sx(wx - .08), sy(wy) , C.s * (ww + .16), C.s * .08);
}

// ---------- nərdivan ----------
function ladder(a) {
  const rail = off => { const p0 = pt(0, a), p1 = pt(LLEN, a), nx = -Math.cos(a) * off, ny = Math.sin(a) * off; X.beginPath(); X.moveTo(sx(p0[0] + nx), sy(p0[1] + ny)); X.lineTo(sx(p1[0] + nx), sy(p1[1] + ny)); X.stroke(); };
  X.lineCap = 'round';
  X.strokeStyle = '#8A6A45'; X.lineWidth = C.s * .055; rail(.11);
  X.strokeStyle = '#B8915E'; X.lineWidth = C.s * .045;
  for (let r = .3; r < LLEN - .05; r += .3) { const p = pt(r, a), q = [p[0] - Math.cos(a) * .11, p[1] + Math.sin(a) * .11]; X.beginPath(); X.moveTo(sx(p[0]), sy(p[1])); X.lineTo(sx(q[0]), sy(q[1])); X.stroke(); }
  X.strokeStyle = '#C99F6A'; X.lineWidth = C.s * .06; rail(0);
}
function ladderPose(L) {   // L: ayağın nərdivan üzrə mövqeyi (m)
  const d = [Math.sin(A0), Math.cos(A0)], n = [-Math.cos(A0), Math.sin(A0)], u = L / .6, feet = [];
  for (let i = 0; i < 2; i++) {
    const c = u + i * .5, k = Math.floor(c), f = c - k, P = j => (2 * j - i + 1) * .3;
    let r = P(k), lift = 0; if (f > .5) { const v = (f - .5) / .5; r = lerp(P(k), P(k + 1), eio(v)); lift = .12 * Math.sin(Math.PI * v); }
    feet.push([LB[0] + d[0] * r + n[0] * (.05 + lift), d[1] * r + n[1] * (.05 + lift) + ANK * .5, A0 * .5]);
  }
  const mid = (feet[0][1] + feet[1][1]) / 2 / d[1];
  const hip = [LB[0] + d[0] * (mid + .78) + n[0] * .3, d[1] * (mid + .78) + n[1] * .3];
  const lean = A0 + .08, sh = [hip[0] + Math.sin(lean) * TOR, hip[1] + Math.cos(lean) * TOR];
  const hand = i => { const r = (feet[1 - i][1] / d[1]) + 1.25; const p = [LB[0] + d[0] * r + n[0] * .06, d[1] * r + n[1] * .06]; return [p[0] - sh[0], p[1] - sh[1]]; };
  return { hip, lean, head: .12, fN: feet[0], fF: feet[1], hN: hand(0), hF: hand(1) };
}

// ---------- maşın ----------
function car(cx, t) {
  const p = (u, v) => [sx(cx + u), sy(v)], s = C.s;
  X.fillStyle = 'rgba(0,0,0,.15)'; X.beginPath(); X.ellipse(sx(cx), sy(0), s * 2.1, s * .12, 0, 0, 7); X.fill();
  X.fillStyle = '#E8343F'; X.beginPath(); X.moveTo(...p(-2.1, .35)); X.lineTo(...p(-2.15, .75)); X.quadraticCurveTo(...p(-1.6, .95), ...p(-.9, 1.0));
  X.quadraticCurveTo(...p(-.3, 1.45), ...p(.5, 1.42)); X.quadraticCurveTo(...p(1.2, 1.4), ...p(1.55, .95)); X.quadraticCurveTo(...p(2.15, .9), ...p(2.2, .6)); X.lineTo(...p(2.15, .35)); X.closePath(); X.fill();
  X.fillStyle = '#26324A'; X.beginPath(); X.moveTo(...p(-.7, 1.0)); X.quadraticCurveTo(...p(-.25, 1.36), ...p(.45, 1.34)); X.quadraticCurveTo(...p(1.0, 1.32), ...p(1.3, 1.0)); X.closePath(); X.fill();
  X.fillStyle = 'rgba(255,255,255,.55)'; X.fillRect(sx(cx - 1.6), sy(.82), s * 3.4, s * .04);
  X.fillStyle = '#FFE9A0'; X.beginPath(); X.ellipse(...p(2.1, .72), s * .07, s * .05, 0, 0, 7); X.fill();
  for (const wx of [-1.3, 1.35]) { X.fillStyle = '#1B1F27'; X.beginPath(); X.arc(...p(wx, .36), s * .36, 0, 7); X.fill(); X.fillStyle = '#C9CED6'; X.beginPath(); X.arc(...p(wx, .36), s * .17, 0, 7); X.fill();
    const a = -cx / .36; X.strokeStyle = '#7C838E'; X.lineWidth = s * .03; for (let k = 0; k < 5; k++) { const b = a + k * 1.2566; X.beginPath(); X.moveTo(...p(wx, .36)); X.lineTo(sx(cx + wx + Math.cos(b) * .16), sy(.36 + Math.sin(b) * .16)); X.stroke(); } }
  // parıltı
  const sh = (t * .8) % 3; X.save(); X.beginPath(); X.moveTo(...p(-2.1, .35)); X.lineTo(...p(-2.15, .75)); X.lineTo(...p(-.3, 1.45)); X.lineTo(...p(1.55, .95)); X.lineTo(...p(2.2, .6)); X.lineTo(...p(2.15, .35)); X.clip();
  X.fillStyle = 'rgba(255,255,255,.35)'; X.beginPath(); X.moveTo(...p(-2.4 + sh * 1.6, .3)); X.lineTo(...p(-2.1 + sh * 1.6, .3)); X.lineTo(...p(-1.6 + sh * 1.6, 1.5)); X.lineTo(...p(-1.9 + sh * 1.6, 1.5)); X.fill(); X.restore();
}
function bubble(txt, x, y, t, t0, col) {
  const u = (t - t0) / .7; if (u < 0 || u > 1) return; const k = eout(clamp(u * 4)) * (1 - seg(u, .75, 1));
  X.save(); X.globalAlpha = k; X.translate(sx(x), sy(y + u * .3)); X.rotate(-.08); X.font = `bold ${Math.round(C.s * .34)}px IN`; X.textAlign = 'center'; X.textBaseline = 'middle';
  X.lineWidth = C.s * .08; X.strokeStyle = '#fff'; X.strokeText(txt, 0, 0); X.fillStyle = col; X.fillText(txt, 0, 0); X.restore();
}

// ---------- pilləkən (kərpic) ----------
function stairs(n, t, crumble) {
  const full = Math.floor(n), part = n - full;
  for (let k = 0; k < Math.min(NST, full + 1); k++) {
    const hh = (k + 1) * RISE * (k < full ? 1 : eout(part)); if (hh <= 0) continue;
    const x0 = sx(k * SW), x1 = sx((k + 1) * SW); if (x1 < -5 || x0 > W + 5) continue;
    X.fillStyle = k % 2 ? '#D9824F' : '#E08D58'; X.fillRect(x0, sy(hh), x1 - x0 + 1, sy(0) - sy(hh));
    X.fillStyle = '#F2B07C'; X.fillRect(x0, sy(hh), x1 - x0 + 1, C.s * .03);
    X.strokeStyle = 'rgba(110,50,25,.35)'; X.lineWidth = Math.max(1, C.s * .01);
    for (let r = 1; r * .09 < hh; r++) { const yy = sy(r * .09); X.beginPath(); X.moveTo(x0, yy); X.lineTo(x1, yy); X.stroke(); if (r % 2) { X.beginPath(); X.moveTo((x0 + x1) / 2, yy); X.lineTo((x0 + x1) / 2, sy((r - 1) * .09)); X.stroke(); } }
  }
  if (crumble > 0) {   // uçan kərpiclər
    for (let i = 0; i < 9; i++) { const bx = (T.crumbleStep + R(i) * 2) * SW + crumble * (R(i + 5) - .3) * 1.5, by = (T.crumbleStep + 1) * RISE + 1.2 * crumble - 6 * crumble * crumble * (1 + R(i + 9));
      if (by < 0) continue; X.save(); X.translate(sx(bx), sy(by)); X.rotate(crumble * (R(i) * 8 - 4)); X.fillStyle = '#D9824F'; X.fillRect(-C.s * .1, -C.s * .045, C.s * .2, C.s * .09); X.restore(); }
  }
}

function rainAt(t) { return clamp(seg(t, TT.rain0, TT.rain0 + .4) * (1 - seg(t, TT.rain1 - .4, TT.rain1))); }
function rain(t) {
  const a = rainAt(t); if (a <= 0) return; X.strokeStyle = `rgba(210,225,245,${.5 * a})`; X.lineWidth = 3;
  for (let i = 0; i < 140; i++) { const x0 = (R(i) * W + t * 120) % W, y0 = (R(i + 50) * H + t * 2600) % H; X.beginPath(); X.moveTo(x0, y0); X.lineTo(x0 - 14, y0 + 60); X.stroke(); }
}

// ---------- HUD ----------
const COL = { gold: '#F7C04A', green: '#26D67F', red: '#FF5A4E', white: '#FFFFFF' };
function caption(t) {
  for (const [a, b, txt, col] of T.texts) {
    if (t < a || t >= b) continue;
    const u = clamp((t - a) / .18), o = clamp((b - t) / .15), lines = txt.split('\n');
    X.globalAlpha = Math.min(u, o); X.font = 'bold 72px IN'; X.textAlign = 'center'; X.textBaseline = 'middle';
    lines.forEach((ln, i) => { const Y = 190 + i * 88 + (1 - eout(u)) * 18; X.lineWidth = 16; X.lineJoin = 'round'; X.strokeStyle = '#0b1220'; X.strokeText(ln, W / 2, Y);
      X.fillStyle = (lines.length > 1 && i === 0) ? '#FFFFFF' : COL[col]; X.fillText(ln, W / 2, Y); });
    X.globalAlpha = 1;
  }
}
function pill(txt, x, y, bg) { X.font = '46px MO'; const w = X.measureText(txt).width + 50; X.fillStyle = bg; X.beginPath(); X.roundRect(x - w / 2, y - 36, w, 72, 36); X.fill(); X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(txt, x, y + 2); }
function pop(t, t0, txt, col, x, y) { const u = (t - t0) / .6; if (u < 0 || u > 1) return; X.globalAlpha = 1 - u * u; X.font = 'bold 60px IN'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.lineWidth = 10; X.strokeStyle = '#0b1220'; X.strokeText(txt, x, y - 90 * u); X.fillStyle = col; X.fillText(txt, x, y - 90 * u); X.globalAlpha = 1; }

// ---------- personajlar ----------
function girlJ(t) {
  if (t < TT.turn) { const p = walkPose(GIRL_X, 0, false); const sh = [p.hip[0] + Math.sin(p.lean) * TOR, p.hip[1] + Math.cos(p.lean) * TOR];
    const L = (r, o) => { const q = pt(r, A0); return [q[0] - sh[0] + o, q[1] - sh[1]]; }; p.hN = L(1.35, 0); p.hF = L(1.1, .02); p.head = .05 + .04 * Math.sin(t * 1.3); return solve(p); }
  let J;
  if (t < TT.release) { const p = walkPose(GIRL_X, 0, false); p.head = .1; if (t > TT.release - .5) { const q = pt(1.3, A0); p.hN = [.3, -.4 + .2 * seg(t, TT.release - .5, TT.release)]; } J = solve(p); }
  else { const w = seg(t, TT.release + .1, TT.carGo - .2), xw = GIRL_X - w * (GIRL_X - CAR_STOP - 1.3); const v = 2 * GIRL_X - xw; const p = shiftP(walkPose(v, w > 0 && w < 1 ? 1 : 0, false), xw - v); J = solve(p); }
  J.dir = -1; J.gy = 0; return J;
}
function boyOnLadder(t) { return solve(ladderPose(T.climb(t))); }

const PERSON_O_BOY = { hair: true, pal: PAL_BOY }, PERSON_O_GIRL = { long: true, pal: PAL_GIRL };

function sceneLadder(t) {
  GY = 0; building(t);
  const carX = t < TT.carIn ? -8 : t < TT.carStop ? lerp(-8, CAR_STOP, eout(seg(t, TT.carIn, TT.carStop))) : t < TT.carGo ? CAR_STOP : CAR_STOP - 14 * Math.pow(seg(t, TT.carGo, TT.carGo + 1.6), 2);
  const girlIn = t < TT.carGo + .15;
  if (girlIn) person(X, girlJ(t), PERSON_O_GIRL);
  if (carX > -9) car(carX, t);
  bubble('BEEP!', CAR_STOP + 1.6, 2.1, t, TT.honk[0], '#E8343F'); bubble('BEEP BEEP!', CAR_STOP + 1.2, 2.5, t, TT.honk[1], '#E8343F');
  // nərdivan + oğlan (yıxılma: bucaq A0 → −1.5)
  const fu = seg(t, TT.release, TT.impact), a = t < TT.release ? A0 : lerp(A0, -1.52, fu * fu);
  const shake = t > TT.release - .4 && t < TT.release ? Math.sin(t * 90) * .02 : 0;
  const ax = sx(LB[0]), ay = sy(0);
  X.save(); X.translate(ax, ay); X.rotate(a + shake - A0); X.translate(-ax, -ay);
  ladder(A0);
  if (t < TT.impact) { const JB = boyOnLadder(Math.min(t, TT.release)); person(X, JB, PERSON_O_BOY);
    const gl = bump(t, 3.6, .35) + bump(t, 4.6, .3) * .8; if (gl > .05) sparkle(sx(JB.hip[0] + .1), sy(JB.hip[1] + .02), gl); }
  X.restore();
  if (t >= TT.impact) { // yerə düşmüş
    const lx = pt(T.climb(TT.release) + .9, -1.52)[0]; const p = { hip: [lx, .13], lean: -1.5, head: -.2, fN: [lx + .92, .09, 0], fF: [lx + .85, .1, 0], hN: [.05, -.35], hF: [-.1, -.3] }; person(X, solve(p), PERSON_O_BOY);
  }
}

function sparkle(x0, y0, a) {
  X.save(); X.globalAlpha = clamp(a); X.translate(x0, y0); X.fillStyle = '#FFE38A';
  for (let k = 0; k < 4; k++) { X.rotate(Math.PI / 4); X.beginPath(); X.ellipse(0, 0, 26 * a, 4, 0, 0, 7); X.fill(); }
  X.beginPath(); X.arc(0, 0, 7, 0, 7); X.fillStyle = '#fff'; X.fill(); X.restore();
}
function ringFlat(x, y, k) { X.save(); X.strokeStyle = '#F2C14E'; X.lineWidth = Math.max(2, C.s * .018 * k); X.beginPath(); X.ellipse(sx(x), sy(y), C.s * .06 * k, C.s * .02 * k, 0, 0, 7); X.stroke(); X.restore(); }
function sceneZero(t) {   // DAY 0: yerdə oturur, nərdivan yanında
  GY = 0; building(t);
  X.save(); const ax = sx(LB[0]), ay = sy(0); X.translate(ax, ay); X.rotate(-1.52 - A0); X.translate(-ax, -ay); ladder(A0); X.restore();
  const lx = pt(T.climb(TT.release) + .9, -1.52)[0] + .2, up = eio(seg(t, TT.zero + .6, TT.zero + 1.6));
  const reach = bump(t, TT.zero + 1.55, .35), got = t > TT.zero + 1.6, rx = lx + .95;
  const p = { hip: [lx, lerp(.14, .2, up)], lean: lerp(-1.3, .4, up) + .35 * reach, head: lerp(0, -.35, up) - .2 * reach, fN: [lx + .75, .09, 0], fF: [lx + .68, .1, 0], hN: got ? [.2, -.32] : [.35 + .3 * reach, -.25 - .35 * reach], hF: [.3, -.3] };
  const J = solve(p); person(X, J, PERSON_O_BOY);
  if (!got) { ringFlat(rx, .01, 1); sparkle(sx(rx), sy(.03), .4 + .3 * Math.sin(t * 6)); }
  else { const w = J.aN.wr; sparkle(sx(w[0] + .04), sy(w[1]), .35 + .25 * Math.sin(t * 5)); }
}

function stepsAt(t) {
  const prog = seg(t, TT.build, TT.top);
  const crumble = clamp(bump(t, TT.crumble + .35, .3) * 1.2);
  return Math.max(0, NST * Math.pow(prog, .9) - 2.2 * (1 / (1 + Math.exp(-(t - TT.crumble) * 8))) * (1 - seg(t, TT.crumble + 1.5, TT.top)) );
}
function sceneBuild(t) {
  GY = 0; const n = Math.min(NST, stepsAt(t));
  building(t); stairs(n, t, clamp(seg(t, TT.crumble, TT.crumble + 1.1)) * (t < TT.crumble + 1.1 ? 1 : 0));
  const tired = bump(t, TT.crumble + .5, .4);
  let J;
  if (t < TT.top) { const x = Math.max(-.45, (n - 1.15) * SW); const p = climbPose(x, clamp(tired * 1.2));
    const place = .5 + .5 * Math.sin(t * 9); if (tired < .3) { p.hN = [.45, -.1 - .3 * place]; } J = solve(p); }
  else { GY = ROOF; const xw = lerp((NST - 1.15) * SW, WALLX + .9, eio(seg(t, TT.top, TT.top + 1.2))); const p = walkPose(xw, seg(t, TT.top, TT.top + 1.2) < 1 ? 1 : 0, false);
    if (t > TT.top + 1.4) { const k = eio(seg(t, TT.top + 1.4, TT.top + 2.2)); p.hN = [.15 + .1 * k, -.5 + .95 * k]; p.hF = [.05, -.5 + .9 * k]; p.head = -.03 + .15 * k; } J = solve(p); }
  if (t >= TT.herUp) { const gy0 = GY; GY = 0; const pg = walkPose(-.7, 0, false); pg.head = -.5; pg.lean = -.06; pg.hN = [.05, -.55]; pg.hF = [-.02, -.55]; person(X, solve(pg), PERSON_O_GIRL); GY = gy0; }
  person(X, J, PERSON_O_BOY);
  return J;
}

const STEP_POPS = (() => { const o = []; let last = 0; for (let t = TT.build; t < TT.top; t += 1 / 60) { const n = Math.floor(stepsAt(t)); if (n > last && n % 3 === 0) o.push(t); last = Math.max(last, n); } return o; })();
window.draw = function (t) {
  X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.filter = 'none';
  camAt(t);
  const shake = Math.exp(-Math.max(0, t - TT.impact) * 9) * (t > TT.impact ? 14 : 0) + Math.exp(-Math.max(0, t - TT.crumble) * 8) * (t > TT.crumble ? 8 : 0);
  if (shake > .3) X.translate(Math.sin(t * 77) * shake, Math.cos(t * 63) * shake);
  sky(t);
  let J = null;
  if (t < TT.zero) sceneLadder(t); else if (t < TT.build) sceneZero(t); else J = sceneBuild(t);
  rain(t);
  X.setTransform(1, 0, 0, 1, 0, 0);
  const CU = closeup(t);
  if (t >= TT.zero && t < TT.build) { X.fillStyle = `rgba(10,14,22,${.35 * (1 - seg(t, TT.zero, TT.zero + 1.2))})`; X.fillRect(0, 0, W, H); }
  if (t >= TT.dark && t < TT.zero) { X.fillStyle = `rgba(0,0,0,${.9 * seg(t, TT.dark, TT.zero)})`; X.fillRect(0, 0, W, H); }
  // HUD
  if (!CU && t >= TT.zero && t < TT.build) pill('DAY 0', W / 2, 400, '#D8403A');
  if (!CU && t >= TT.build && t < TT.end) { const d = Math.round(dayAt(t)); pill('DAY ' + d, W / 2, 400, t > TT.crumble && t < TT.crumble + 1.2 ? '#D8403A' : 'rgba(11,18,32,.82)');
    pill('STEPS ' + Math.floor(Math.min(NST, stepsAt(t))) + '/' + NST, W / 2, 490, 'rgba(38,150,90,.9)'); }
  if (!CU && J && t < TT.top) { for (const s of STEP_POPS) if (t >= s && t < s + .6) pop(t, s, '+1', GREEN, sx(J.head[0]) + 120, sy(J.head[1]) - 40); }
  if (!CU && t >= TT.crumble && t < TT.crumble + .9 && J) pop(t, TT.crumble + .1, '−5', '#FF5A4E', sx(J.head[0]) + 130, sy(J.head[1]) - 40);
  if (t >= TT.cta) { X.globalAlpha = seg(t, TT.cta, TT.cta + .3); X.font = '44px MO'; X.textAlign = 'center'; X.fillStyle = '#0b1220'; X.fillText('@constara.app', W / 2, 1560); X.globalAlpha = 1; }
  caption(t);
};
Promise.all([document.fonts.load('40px MO'), document.fonts.load('40px IN')]).then(() => document.fonts.ready).then(() => { window.draw(1.0); window.READY = true; });
