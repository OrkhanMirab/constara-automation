"""M48 «Oxatan» — THE ARCHER vs THE MONDAY GUY (2026-11-30, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format).

Yuxarı: açıq havada hər gün 10 dəq ox atır; əvvəl oxlar hədəfdən qaçıb çəmənə sancılır (THUP), getdikcə qızılı mərkəzə (THWACK, DING).
Day 30: sim qolu yandırır (−5). Aşağı: divarda plastikdə $300-lıq yay tozlanır, təqvimdə hər həftə «MONDAY», o deyir «NEXT MONDAY.»
Yenilik: «ox kamerası» — hər 3-cü atışda öndən yaxın plana kəsim, ox dərinlikdən yaxınlaşır (sürət xətləri), zərbədə kadr titrəyir; yay simi TWANG.
İşlətmə: python3 m48_oxatan.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "SAME BOW.\nTWO PLANS.", "TWO PLANS.", "gold"),
    (2.35, 4.50, "ONE SHOOTS\n10 MINUTES A DAY.", "10 MINUTES", "green"),
    (4.60, 6.85, "ONE HANGS IT\nON THE WALL.", "ON THE WALL.", "red"),
    (7.00, 9.45, "DAY 30.\nSTRING BURN.", "STRING BURN.", "red"),
    (9.55, 11.85, "DAY 30.\n\"NEXT MONDAY.\"", "\"NEXT MONDAY.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE SHOOTS AGAIN.", "SHOOTS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nNEXT MONDAY. AGAIN.", "AGAIN.", "red"),
    (17.40, 21.05, "A BOW ON THE WALL\nHITS NOTHING.", "HITS NOTHING.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO STARTS NEXT MONDAY.", "NEXT MONDAY.", "gold"),
]
VO = [(0.2, "Same bow. Two plans."), (2.45, "One shoots, ten minutes a day."), (4.65, "One hangs it on the wall."), (7.15, "Day thirty. String burn."),
      (9.6, "Day thirty. Next Monday."), (12.05, "Next day, he shoots again."), (15.0, "The other one? Next Monday. Again."),
      (17.5, "A bow on the wall hits nothing."), (21.35, "Send this to someone who starts next Monday.")]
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


FLY = .32
SEED = 78


def gen_throws():
    """[t_buraxma, dx, dy, ok] — dx/dy lövhə radiusu vahidində (mərkəz 0,0)"""
    th, t, rng = [], .85, np.random.default_rng(SEED)
    while t < REVEAL - .6:
        if 6.75 < t < 12.1:
            t = 12.1; continue
        d = day_at(t); lvl = cl(d / 180); sg = .95 * (1 - lvl) ** 1.4 + .05
        dx, dy = rng.normal(0, sg, 2); dy -= .25 * (1 - lvl)
        th.append([round(t, 3), round(float(dx), 3), round(float(dy), 3), int(math.hypot(dx, dy) <= 1)])
        t += 1.15 - .4 * lvl + float(rng.normal(0, .04))
        if len(th) % 3 == 0: t += .4 * (1 - lvl) + .3
    th[0][1:] = [.3, 1.25, 0]  # 1-ci gün: ilk ox hədəfin üstündən keçir
    return th


THROWS = gen_throws()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE ARCHER", "THE MONDAY GUY"], hits=[], throws=THROWS, fly=FLY)


def thwack(v):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    body = np.sin(2 * np.pi * (110 + 120 * np.exp(-x * 50)) * x) * np.exp(-x * 24)
    crack = S.bp(noise(n, 9), 1200, 7000) * np.exp(-x * 110)
    return ((body * .9 + crack * .8) * v * .55).astype(np.float32)


def thup(v, seed):
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 120, 900) * np.exp(-x * 40) + np.sin(2 * np.pi * 90 * x) * np.exp(-x * 35) * .4) * v * .35).astype(np.float32)


def ding(v):
    n = int(.9 * S.SR); x = np.arange(n) / S.SR; s = np.zeros(n)
    for f, a in ((1568, 1), (2349, .5), (3136, .3)): s += a * np.sin(2 * np.pi * f * x) * np.exp(-x * 5)
    return (s * v * .09).astype(np.float32)


def twang(v):
    n = int(.45 * S.SR); x = np.arange(n) / S.SR; f0 = 150 * (1 + .25 * np.exp(-x * 30))
    s = sum(a * np.sin(2 * np.pi * f0 * k * x) for k, a in ((1, 1), (2, .5), (3, .25), (5, .12)))
    return ((s * np.exp(-x * 11) * .3 + S.bp(noise(n, 3), 2000, 8000) * np.exp(-x * 120) * .4) * v * .5).astype(np.float32)


def creak(dur, v):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 31), 400, 1600) * (x / dur) ** 1.5 * (1 + .5 * np.sin(2 * np.pi * 38 * x)) * v * .05).astype(np.float32)


def zip_(v):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 77), 1500, 6000) * np.sin(np.pi * x / .3) ** 2 * v * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dx, dy, ok) in enumerate(THROWS):
        fx.add(t0 - .55, creak(.5, .8), pan=-.25); fx.add(t0, twang(.9), pan=-.25); fx.add(t0 + .03, zip_(.8), pan=0)
        tl = t0 + FLY
        if ok:
            fx.add(tl, thwack(.8 + .2 * cl(day_at(t0) / 150)), pan=.3)
            if math.hypot(dx, dy) < .2: fx.add(tl + .02, ding(1.0), pan=.3)
        else:
            fx.add(tl, thup(.9, i), pan=.4)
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
    html = open(os.path.join(HERE, 'm48_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'atış:', len(THROWS), 'boşa:', sum(1 for h in THROWS if not h[3]), 'gold:', sum(1 for h in THROWS if h[3] and math.hypot(h[1], h[2]) < .2))


if __name__ == '__main__':
    run(sys.argv[1])
