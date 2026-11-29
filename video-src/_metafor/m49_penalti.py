"""M49 «Penalti» — THE KICKER vs THE COUCH COACH (2026-11-30, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format).

Yuxarı: stadionda hər gün 10 dəq penalti/künc vuruşu; əvvəl top dirəyə dəyir (PING) və ya üstündən uçur, getdikcə künc halqalarına (tor SWOOSH).
Day 30: topuq ağrıyır (−5). Aşağı: divanda TV-yə qışqırır («JUST SHOOT!»), küncdə butsalar tozlanır.
Yenilik: tor fizikası (şəbəkə radial əyilir, titrəyib qayıdır) + yaxın planda slow-motion rampa; stadion uğultusu (crowd) qolda yüksəlir.
İşlətmə: python3 m49_penalti.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "SAME GOAL.\nTWO PLANS.", "TWO PLANS.", "gold"),
    (2.35, 4.50, "ONE KICKS\n10 MINUTES A DAY.", "10 MINUTES", "green"),
    (4.60, 6.85, "ONE COACHES\nFROM THE COUCH.", "FROM THE COUCH.", "red"),
    (7.00, 9.45, "DAY 30.\nSORE ANKLE.", "SORE ANKLE.", "red"),
    (9.55, 11.85, "DAY 30.\n\"JUST SHOOT!!\"", "\"JUST SHOOT!!\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE KICKS AGAIN.", "KICKS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nSTILL YELLING.", "STILL YELLING.", "red"),
    (17.40, 21.05, "YOU CAN'T SCORE\nFROM THE COUCH.", "FROM THE COUCH.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO COACHES FROM THE COUCH.", "FROM THE COUCH.", "gold"),
]
VO = [(0.2, "Same goal. Two plans."), (2.45, "One kicks, ten minutes a day."), (4.65, "One coaches from the couch."), (7.15, "Day thirty. Sore ankle."),
      (9.6, "Day thirty. Just shoot!"), (12.05, "Next day, he kicks again."), (15.0, "The other one? Still yelling."),
      (17.5, "You can't score from the couch."), (21.35, "Send this to someone who coaches from the couch.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]


def day_at(t):
    d = DAYS[0][1]
    for i in range(len(DAYS) - 1):
        (a, d0), (b, d1) = DAYS[i], DAYS[i + 1]
        if t >= a:
            u = min(1, max(0, (t - a) / (b - a))); u = u * u * (3 - 2 * u); d = d0 + (d1 - d0) * u
    return d


def pause(t):
    return min(1, max(0, math.exp(-((t - (SINK + 1.1)) / .95) ** 2) * 1.6))


def cl(v):
    return min(1, max(0, v))


FLY = .42
SEED = 49


def gen_kicks():
    """[t_vuruş, dx (−1..1 qapı eni), dy (0..1 hündürlük), növ in/post/over]"""
    kk, t, rng = [], 1.0, np.random.default_rng(SEED)
    early = ['post', 'over', 'in', 'post', 'in']
    while t < REVEAL - .7:
        if 6.6 < t < 12.1:
            t = 12.1; continue
        d = day_at(t); lvl = cl(d / 180)
        if d < 35: kind = early[len(kk) % len(early)]
        else: kind = 'in' if rng.random() < .6 + .4 * lvl else 'post'
        sgn = 1 if rng.random() < .5 else -1
        if kind == 'post': dx, dy = sgn * 1.0, float(rng.uniform(.5, .85))
        elif kind == 'over': dx, dy = sgn * float(rng.uniform(.2, .6)), 1.22
        else:
            sg = .35 * (1 - lvl) + .05
            dx = sgn * .72 + float(rng.normal(0, sg)); dy = .78 + float(rng.normal(0, sg * .6))
            dx = max(-.9, min(.9, dx)); dy = max(.15, min(.9, dy))
        kk.append([round(t, 3), round(dx, 3), round(dy, 3), kind])
        t += (1.75 if d < 35 else 1.25)
    return kk


KICKS = gen_kicks()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE KICKER", "THE COUCH COACH"], hits=[], kicks=KICKS, fly=FLY)


def thump(v):
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * (90 + 80 * np.exp(-x * 60)) * x) * np.exp(-x * 28) + S.bp(noise(n, 5), 300, 3000) * np.exp(-x * 90) * .6) * v * .6).astype(np.float32)


def ping(v):
    n = int(1.0 * S.SR); x = np.arange(n) / S.SR; s = np.zeros(n)
    for f, a in ((1180, 1), (2950, .5), (4420, .3)): s += a * np.sin(2 * np.pi * f * x) * np.exp(-x * 6)
    return ((s * .12 + S.bp(noise(n, 8), 2000, 8000) * np.exp(-x * 150) * .4) * v * .5).astype(np.float32)


def swoosh(v):
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 12), 400, 3500) * np.exp(-x * 9) * np.minimum(1, x / .02) * v * .25).astype(np.float32)


def crowd(dur, v, seed):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    env = np.sin(np.pi * np.minimum(1, x / dur)) ** .6
    return (S.bp(noise(n, seed), 300, 2500) * env * v * .12).astype(np.float32)


def groan(v):
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 61), 150, 900) * np.exp(-x * 3) * np.minimum(1, x / .1) * v * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    fx.add(0, crowd(DUR, .35, 70))  # stadion fonu
    for i, (t0, dx, dy, kind) in enumerate(KICKS):
        fx.add(t0, thump(.9), pan=-.2)
        tl = t0 + FLY
        if kind == 'in':
            fx.add(tl, swoosh(.9), pan=.3); fx.add(tl, crowd(1.4, 1.0 + (.6 if abs(abs(dx) - .72) < .2 else 0), 80 + i), pan=0)
        elif kind == 'post':
            fx.add(tl, ping(1.0), pan=.35); fx.add(tl + .1, groan(.8), pan=0)
        else:
            fx.add(tl + .1, groan(.8), pan=0)
    fx.add(SINK + .15, S.boom(.25))
    n = int(1.2 * S.SR); x = np.arange(n) / S.SR  # ağır nəfəs
    for j in range(3): fx.add(SINK + .4 + j * .6, (S.bp(noise(n, 50 + j), 300, 1800) * np.sin(np.pi * np.minimum(1, x / .45)) * np.exp(-x * 4) * .05).astype(np.float32), pan=0)
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['C', 'G', 'Am', 'F', 'C', 'G', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        if k4 >= 1: mus.add(t0, S.kick(.3)); mus.add(t0 + .62, S.kick(.22))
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
    html = open(os.path.join(HERE, 'm49_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'vuruş:', [(round(k[0] + FLY, 2), k[3]) for k in KICKS])


if __name__ == '__main__':
    run(sys.argv[1])
