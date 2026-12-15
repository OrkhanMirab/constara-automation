"""Soyuq açılış (12-16): videonun ilk COLD saniyəsində final kadrı + «◀◀ 365 DAYS EARLIER», sonra əsas xətt.
html = wrap(html) ; out = audio(out, cold) — əsas audionu COLD saniyə sağa sürüşdürür, əvvələ shimmer + geri sarma səsi qoyur."""
import numpy as np
import sound as S

JS = r"""
if (T.cold) { const _D = window.draw; window.draw = function (t) { const c = T.cold;
  if (t >= c) { _D(t - c); const f = 1 - seg(t, c, c + .22); if (f > 0) { X.save(); X.globalAlpha = f; X.fillStyle = '#FFFFFF'; X.fillRect(0, 0, W, H); X.restore(); } return; }
  _D(T.reveal + 2.0 + t * .5);
  X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; let bg = X.createLinearGradient(0, 0, 0, P1); bg.addColorStop(0, '#34405A'); bg.addColorStop(1, '#303B54'); X.fillStyle = bg; X.fillRect(0, 0, W, P1 - 4);
  X.save(); X.font = '46px MO'; X.letterSpacing = '3px'; X.textAlign = 'center'; X.textBaseline = 'middle'; const ap = seg(t, 0, .2);
  X.globalAlpha = ap; X.fillStyle = '#FFFFFF'; X.shadowBlur = 8; X.shadowColor = 'rgba(0,0,0,.6)'; X.fillText(T.coldText[0], W / 2, 185); X.fillStyle = GOLD; X.shadowColor = GOLD; X.shadowBlur = 18; X.fillText(T.coldText[1], W / 2, 249); X.restore();
  if (t > c - .6) { const a = seg(t, c - .6, c - .45); X.save(); X.globalAlpha = a * .6; X.fillStyle = '#0A0C14'; X.fillRect(0, 0, W, H); X.restore();
    X.save(); X.globalAlpha = a; X.font = 'bold 54px MO'; X.letterSpacing = '6px'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#FFFFFF'; X.shadowColor = 'rgba(0,0,0,.7)'; X.shadowBlur = 14; X.fillText('◀◀ 365 DAYS EARLIER', W / 2, H / 2); X.restore(); }
}; }
"""


def wrap(html):
    key = "document.fonts.load('40px MO')"
    assert key in html
    return html.replace(key, JS + key, 1)


def audio(out, cold, chord='C'):
    n = int(cold * S.SR); b = S.Bus(cold + .5)
    b.add(0, S.shimmer(chord, cold, .7)); b.add(cold - .65, S.rev_swell(.6, .8)); b.add(cold - .1, S.whoosh(.4, .6))
    head = b.x[:n]
    if out.ndim == 1: head = head.mean(1)
    head = head / (np.max(np.abs(head)) + 1e-9) * .35
    return np.concatenate([head.astype(np.float32), out.astype(np.float32)])
