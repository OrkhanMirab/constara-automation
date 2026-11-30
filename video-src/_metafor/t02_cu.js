// ---------- YAXIN PLAN REAKSİYA KADRLARI (emosiya) ----------
const EXPR = {
  love:   { smile: .75, eye: .85, up: .25, inn: 0, dn: 0, blush: .55, lx: -.3, ly: .55 },
  tempt:  { smile: .35, eye: .8, up: .15, inn: 0, dn: 0, blush: .2, lx: -1, ly: 0, smirk: 1 },
  shock:  { smile: 0, eye: 1.35, up: 1, inn: .3, dn: 0, blush: 0, lx: 0, ly: .2, O: 1 },
  sad:    { smile: -.55, eye: .55, up: 0, inn: 1, dn: 0, blush: 0, lx: 0, ly: .7, tear: 1 },
  grit:   { smile: -.1, eye: .7, up: 0, inn: 0, dn: 1, blush: .15, lx: .2, ly: 0, sweat: 1 },
  proud:  { smile: .85, eye: .7, up: .2, inn: 0, dn: 0, blush: .35, lx: .3, ly: -.4 }
};
function face(cx, cy, s, P, E, t, t0) {
  const x = X; x.save(); x.translate(cx, cy); x.scale(s, s);
  const skin = P.skin, skinD = mixC(P.skin, '#8a5a40', .25);
  if (P.long) { x.fillStyle = P.hair; x.beginPath(); x.roundRect(-190, -150, 380, 520, 160); x.fill(); }
  x.fillStyle = P.shirt; x.beginPath(); x.moveTo(-330, 1000); x.lineTo(-330, 560); x.bezierCurveTo(-330, 330, -170, 255, 0, 250); x.bezierCurveTo(170, 255, 330, 330, 330, 560); x.lineTo(330, 1000); x.fill();
  x.fillStyle = skinD; x.beginPath(); x.roundRect(-52, 140, 104, 150, 30); x.fill();
  for (const sg of [-1, 1]) { x.beginPath(); x.ellipse(sg * 150, 10, 28, 46, 0, 0, 7); x.fill(); }
  x.fillStyle = skin; x.beginPath(); x.moveTo(-150, -20); x.bezierCurveTo(-150, -230, 150, -230, 150, -20);
  x.bezierCurveTo(150, 110, 90, 190, 0, 196); x.bezierCurveTo(-90, 190, -150, 110, -150, -20); x.fill();
  x.fillStyle = '#ff7a6a'; x.globalAlpha = E.blush * .3; for (const sg of [-1, 1]) { x.beginPath(); x.ellipse(sg * 88, 62, 36, 20, 0, 0, 7); x.fill(); } x.globalAlpha = 1;
  const bl = Math.exp(-(((t - t0 - .95) / .06) ** 2)) * (E.O ? 0 : 1);
  for (const sg of [-1, 1]) {
    const ex = sg * 66, ey = -18, ry = 26 * E.eye;
    x.save(); x.beginPath(); x.ellipse(ex, ey, 40, ry, 0, 0, 7); x.clip();
    x.fillStyle = '#fff'; x.fillRect(ex - 45, ey - 40, 90, 80);
    const ix = ex + E.lx * 14, iy = ey + E.ly * 10, ir = E.O ? 13 : 17;
    x.fillStyle = P.iris || '#5a3d2b'; x.beginPath(); x.arc(ix, iy, ir, 0, 7); x.fill();
    x.fillStyle = '#1b1210'; x.beginPath(); x.arc(ix, iy, ir * .48, 0, 7); x.fill();
    x.fillStyle = '#fff'; x.beginPath(); x.arc(ix + 6, iy - 6, 5, 0, 7); x.fill();
    if (E.tear || E.sad) { x.fillStyle = 'rgba(200,230,255,.5)'; x.fillRect(ex - 45, ey + ry * .45, 90, 20); }
    x.fillStyle = skinD; x.fillRect(ex - 45, ey - 40, 90, 14 + (1 - Math.min(1, E.eye)) * 30 + bl * 60);
    x.restore();
    x.strokeStyle = '#2a1d17'; x.lineWidth = P.long ? 7 : 5; x.beginPath(); x.ellipse(ex, ey, 40, ry, 0, Math.PI * 1.05, Math.PI * 1.95); x.stroke();
    if (P.long) { x.lineWidth = 4; for (let k = 0; k < 3; k++) { const a = Math.PI * (1.15 + k * .12) + (sg < 0 ? 0 : .5); const qx = ex + Math.cos(Math.PI * (sg < 0 ? 1.15 + k * .1 : 1.65 + k * .1)) * 40, qy = ey + Math.sin(Math.PI * (sg < 0 ? 1.15 + k * .1 : 1.65 + k * .1)) * ry; x.beginPath(); x.moveTo(qx, qy); x.lineTo(qx + sg * 10, qy - 12); x.stroke(); } }
    // qaş: up = hamısı yuxarı, inn = daxili uc yuxarı (kədər), dn = daxili uc aşağı (qəzəb/qərar)
    const by = -78 - 22 * E.up, inner = -18 * E.inn + 22 * E.dn;
    x.strokeStyle = P.brow || '#33241c'; x.lineWidth = P.long ? 11 : 15; x.lineCap = 'round';
    x.beginPath(); x.moveTo(sg * 108, by + 8); x.quadraticCurveTo(sg * 72, by - 10, sg * 30, by + inner + 2); x.stroke();
  }
  x.strokeStyle = skinD; x.lineWidth = 8; x.lineCap = 'round'; x.beginPath(); x.moveTo(-6, 0); x.quadraticCurveTo(-26, 58, 4, 64); x.stroke();
  const lip = P.lip || '#7a3b34';
  if (E.O) { x.fillStyle = '#5a1f1f'; x.beginPath(); x.ellipse(0, 122, 30, 42, 0, 0, 7); x.fill(); x.strokeStyle = lip; x.lineWidth = 6; x.stroke(); }
  else {
    const cv = E.smile * 44, mw = 60 + 14 * Math.max(0, E.smile), sk = E.smirk ? 14 : 0;
    if (E.smile > .6) { x.fillStyle = '#7a2a2a'; x.beginPath(); x.moveTo(-mw, 112); x.quadraticCurveTo(0, 112 + cv * 1.2, mw, 112); x.quadraticCurveTo(0, 118, -mw, 112); x.fill();
      x.fillStyle = '#fff'; x.beginPath(); x.moveTo(-mw * .8, 114); x.quadraticCurveTo(0, 132, mw * .8, 114); x.quadraticCurveTo(0, 118, -mw * .8, 114); x.fill(); }
    x.strokeStyle = lip; x.lineWidth = P.long ? 10 : 9; x.beginPath(); x.moveTo(-mw, 112 - cv * .15 + sk); x.quadraticCurveTo(0, 112 + cv, mw, 112 - cv * .15 - sk); x.stroke();
  }
  if (E.tear) { const u = clamp((t - t0 - .15) / 1.0); x.fillStyle = 'rgba(170,215,255,.95)'; const ty = -5 + u * 150, tx = -78 - u * 6;
    x.beginPath(); x.moveTo(tx, ty - 22); x.quadraticCurveTo(tx + 13, ty, tx, ty + 9); x.quadraticCurveTo(tx - 13, ty, tx, ty - 22); x.fill();
    x.strokeStyle = 'rgba(170,215,255,.45)'; x.lineWidth = 6; x.beginPath(); x.moveTo(-78, 0); x.lineTo(tx, ty - 20); x.stroke(); }
  if (E.sweat) { x.fillStyle = 'rgba(190,225,255,.95)'; const u = ((t - t0) * .8) % 1, sy0 = -120 + u * 70; x.beginPath(); x.moveTo(138, sy0 - 22); x.quadraticCurveTo(152, sy0, 138, sy0 + 10); x.quadraticCurveTo(124, sy0, 138, sy0 - 22); x.fill(); }
  // saç
  x.fillStyle = P.hair;
  if (P.long) { x.beginPath(); x.ellipse(0, -60, 165, 165, 0, Math.PI * 1.0, Math.PI * 2.0); x.quadraticCurveTo(90, -110, 20, -150); x.quadraticCurveTo(-60, -100, -165, -40); x.fill();
    for (const sg of [-1, 1]) { x.beginPath(); x.roundRect(sg * 150 - 32, -80, 64, 330, 30); x.fill(); } }
  else { x.beginPath(); x.ellipse(0, -60, 160, 160, 0, Math.PI * 1.03, Math.PI * 1.97); x.quadraticCurveTo(80, -150, -10, -132); x.quadraticCurveTo(-100, -120, -158, -70); x.fill(); }
  x.restore();
}
function cuBg(kind, t, t0) {
  const B = { love: ['#FFD9C2', '#FFB8B0'], tempt: ['#F7C4D4', '#E79AB8'], shock: ['#9CC9F0', '#5E7FB0'], sad: ['#3E4A63', '#1F2638'], grit: ['#8E9AAB', '#5C6678'], proud: ['#FFD48A', '#F59A5B'] }[kind];
  const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, B[0]); g.addColorStop(1, B[1]); X.fillStyle = g; X.fillRect(0, 0, W, H);
  for (let i = 0; i < 14; i++) { X.globalAlpha = .12 + .1 * R(i); X.fillStyle = '#fff'; X.beginPath(); X.arc((R(i) * W + (t - t0) * 30 * (R(i + 3) - .5)) % W, R(i + 7) * H, 30 + R(i + 1) * 90, 0, 7); X.fill(); }
  X.globalAlpha = 1;
  if (kind === 'sad' || kind === 'grit') { X.strokeStyle = 'rgba(200,220,245,.35)'; X.lineWidth = 3; for (let i = 0; i < 90; i++) { const x0 = (R(i) * W + t * 100) % W, y0 = (R(i + 50) * H + t * 2400) % H; X.beginPath(); X.moveTo(x0, y0); X.lineTo(x0 - 12, y0 + 55); X.stroke(); } }
  if (kind === 'proud') { const g2 = X.createRadialGradient(W * .85, 380, 0, W * .85, 380, 900); g2.addColorStop(0, 'rgba(255,245,200,.9)'); g2.addColorStop(1, 'rgba(255,220,150,0)'); X.fillStyle = g2; X.fillRect(0, 0, W, H); }
}
function ringCU(t, a, b) {
  X.setTransform(1, 0, 0, 1, 0, 0);
  const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#6B6F76'); g.addColorStop(1, '#3E4148'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  for (let i = 0; i < 900; i++) { X.fillStyle = `rgba(${R(i) > .5 ? '255,255,255' : '0,0,0'},${.05 + .08 * R(i + 1)})`; X.fillRect(R(i + 2) * W, R(i + 3) * H, 3 + 4 * R(i + 4), 3 + 4 * R(i + 5)); }
  const u = clamp((t - a) / (b - a - .25)), roll = eout(clamp(u / .55)), wob = clamp((u - .55) / .45);
  const cx = lerp(-120, W * .52, roll), cy = 1180, ang = roll * 9;
  const aspect = wob <= 0 ? 1 : lerp(1, .3, eout(wob)) + .12 * Math.sin(wob * 40) * (1 - wob) * (wob > 0 ? 1 : 0), tilt = Math.sin(wob * 36) * .5 * (1 - wob);
  X.save(); X.translate(cx, cy + (1 - aspect) * 60); X.rotate(wob > 0 ? tilt : 0);
  X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(10, 170 * aspect + 20, 170, 26, 0, 0, 7); X.fill();
  X.rotate(wob > 0 ? 0 : ang * 0); X.lineWidth = 42; X.strokeStyle = '#D9A93A'; X.beginPath(); X.ellipse(0, 0, 170, 170 * aspect, 0, 0, 7); X.stroke();
  X.lineWidth = 14; X.strokeStyle = '#FFE7A1'; X.beginPath(); X.ellipse(0, 0, 170, 170 * aspect, 0, Math.PI * 1.1 + ang, Math.PI * 1.55 + ang); X.stroke();
  X.translate(0, -170 * aspect - 20); X.fillStyle = '#EAF6FF'; X.beginPath(); X.moveTo(0, -40); X.lineTo(34, 0); X.lineTo(0, 22); X.lineTo(-34, 0); X.closePath(); X.fill();
  X.fillStyle = '#ffffff'; X.globalAlpha = .7; X.beginPath(); X.moveTo(0, -40); X.lineTo(14, -2); X.lineTo(-10, -4); X.fill(); X.globalAlpha = 1; X.restore();
  const vg = X.createRadialGradient(W / 2, 1180, 300, W / 2, 1180, 1200); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.7)'); X.fillStyle = vg; X.fillRect(0, 0, W, H);
  return true;
}
function closeup(t) {
  for (const [a, b, kind, who] of T.cus) {
    if (t < a || t >= b) continue;
    if (kind === 'ring') return ringCU(t, a, b);
    const P = who === 'girl' ? { ...PAL_GIRL, long: true, lip: '#C2445E', brow: '#4a2a1a', iris: '#3d6b4a' } : PAL_BOY;
    let E = EXPR[kind];
    if (kind === 'tempt') { const u = eio(seg(t, a, a + .4)); E = { ...EXPR.love, lx: lerp(.3, -1.1, u), ly: lerp(.5, 0, u), smile: lerp(.75, .35, u), smirk: u }; }
    if (kind === 'grit') { const u = eio(seg(t, a, a + .5)); E = { ...EXPR.sad, ...Object.fromEntries(Object.entries(EXPR.grit).map(([k, v]) => [k, lerp(EXPR.sad[k] ?? 0, v, u)])), tear: 0, sweat: u > .5 ? 1 : 0 }; }
    X.setTransform(1, 0, 0, 1, 0, 0); cuBg(kind, t, a);
    const push = 1 + .06 * seg(t, a, b), sh = kind === 'shock' ? Math.exp(-(t - a) * 4) * 18 : 0;
    const tilt = kind === 'shock' ? -.12 * eio(seg(t, a + .15, b)) : 0;
    X.save(); X.translate(W / 2 + Math.sin(t * 70) * sh, 1010); X.rotate(tilt); X.translate(-W / 2, -1010);
    face(W / 2, 1010, 1.55 * push, P, E, t, a); X.restore();
    if (kind === 'love') { for (let i = 0; i < 3; i++) { const u = clamp((t - a - .15 - i * .18) / .8); if (u <= 0) continue; X.globalAlpha = 1 - u; X.font = `${90 + i * 10}px "Noto Color Emoji"`; X.textAlign = 'center'; X.fillText('❤️', 820 - i * 70, 760 - u * 220); } X.globalAlpha = 1; }
    if (kind === 'shock') { X.fillStyle = `rgba(255,255,255,${.7 * Math.exp(-(t - a) * 9)})`; X.fillRect(0, 0, W, H); }
    const vg = X.createRadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.45)'); X.fillStyle = vg; X.fillRect(0, 0, W, H);
    return true;
  }
  return false;
}
