"""M59 «Şam yeməyi» — THE COOK vs THE SNACKER (2026-12-07, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Ana gecə növbəsində işləyir. Bir oğul hər gecə 1 yemək öyrənir (blin tavada çevrilir; əvvəl BURNT), o biri «Cereal is fine».
Day 30: SÜKUT + ananın iş ayaqqabıları + badge «NIGHT SHIFT». Son: gecə yarısı ana gəlir, yemək hələ istidir.
Yenilik: buxar/tüstü hissəcikləri + böyük çevrilən blin.
İşlətmə: python3 m59_yemek.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
from m37_basketbol import R, noise  # noqa: E402

FPS, DUR = 30, 26.0
SINK, REVEAL, END = 7.1, 17.4, 21.2
TEXTS = [
    (0.05, 2.25, "MOM WORKS\nNIGHT SHIFTS.", "NIGHT SHIFTS.", "gold"),
    (2.35, 4.50, "ONE KID LEARNS\nONE MEAL A NIGHT.", "ONE MEAL A NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"CEREAL IS FINE.\"", "CEREAL IS FINE.", "red"),
    (7.00, 9.45, "DAY 30.\nBURNT. AGAIN.", "BURNT.", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL ON CEREAL.", "ON CEREAL.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE COOKS AGAIN.", "COOKS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"MOM WILL COOK.\"", "MOM WILL COOK.", "red"),
    (17.40, 21.05, "MIDNIGHT. MOM CAME HOME.\nDINNER WAS STILL WARM.", "STILL WARM.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHOSE MOM WORKS NIGHTS.", "WORKS NIGHTS.", "gold"),
]
VO = [(0.2, "Mom works night shifts."), (2.55, "One kid learns one meal a night."), (4.7, "One says, cereal is fine."), (7.15, "Day thirty. Burnt. Again."),
      (9.7, "Day thirty. Still on cereal."), (12.1, "Next night, he cooks again."), (15.05, "The other one? Mom will cook."),
      (17.6, "Midnight. Mom came home. Dinner was still warm."), (21.35, "Send this to someone whose mom works nights.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, kart sayı, period, miss]
SESSIONS = [[0.7, 3, 1.1, 1], [3.6, 3, 1.05, 0], [12.2, 5, .95, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE COOK", "THE SNACKER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def sizzle(v, seed):
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 3000, 9000) * np.exp(-x * 5) * v * .12).astype(np.float32)


def buzz(v):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * np.exp(-x * 6) * v * .06).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, n, P, miss) in enumerate(SESSIONS):
        for k in range(n):
            tf = t0 + k * P + .3 * P
            if tf > REVEAL - .2: break
            fx.add(tf, flick(1.2, i * 30 + k), pan=.2); fx.add(t0 + k * P + .7 * P, sizzle(.8, i * 30 + k))
            if miss and k == n - 1:
                fx.add(t0 + k * P + .55 * P, buzz(1))
            else:
                fx.add(t0 + k * P + .55 * P, S.piano(S.hz(['C5', 'E5', 'G5', 'A5', 'D5'][k % 5]), .7, .2))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['Am', 'F', 'C', 'G', 'Am', 'F', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        mus.add(t0 + .62, S.piano(S.hz('E4'), 1.0, .18))
    m = S.apply_reverb(mus.x, S.reverb_ir(2.0), .2)[:N]; f = S.apply_reverb(fx.x, S.reverb_ir(.8, 6000, 5), .1)[:N]
    vo = M33.voice_track(N)
    out = S.mix(vo, m, f, duck_db=8.0)[:N] if vo is not None else (m * .6 + f * .9)[:N]
    if vo is None:
        out = np.tanh(out * 1.1) / np.tanh(1.1); out = out / (np.max(np.abs(out)) + 1e-9) * .9
    fade = int(1.4 * S.SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    import soundfile as sf
    sf.write(path, out, S.SR)


def run(scr):
    os.makedirs(scr, exist_ok=True)
    html = open(os.path.join(HERE, 'm59_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
