"""M52 «Boulinq» — THE BOWLER vs THE BROTHER (2026-12-03, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Atanın rekordu 279 (1996). İki qardaş: biri hər gün 10 frame atır (əvvəl GUTTER, getdikcə STRIKE — kegl səpələnməsi), o biri «next season».
Day 30: SÜKUT + atanın kubokunun yaxın planı (R. MILLER · 279 · 1996). Son: LED tabloda «280», ata ayağa qalxıb əl çalır → «280. DAD CLAPPED FIRST.»
Yenilik: LED tablo (son 6 frame: X / – rəqəm, STRIKE-da yanıb-sönən böyük X), kegl fizikası.
İşlətmə: python3 m52_boulinq.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "DAD BOWLED A 279.\nTWO SONS.", "279.", "gold"),
    (2.35, 4.50, "ONE BOWLS\n10 FRAMES A DAY.", "10 FRAMES", "green"),
    (4.60, 6.85, "ONE SAYS\n\"NEXT SEASON.\"", "\"NEXT SEASON.\"", "red"),
    (7.00, 9.45, "DAY 30.\nGUTTER. AGAIN.", "GUTTER.", "red"),
    (9.55, 11.85, "DAY 30.\n\"NEXT SEASON.\"", "\"NEXT SEASON.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE BOWLS AGAIN.", "BOWLS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nNEXT SEASON. AGAIN.", "AGAIN.", "red"),
    (17.40, 21.05, "280.\nDAD CLAPPED FIRST.", "DAD CLAPPED FIRST.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO SAYS \"NEXT SEASON.\"", "\"NEXT SEASON.\"", "gold"),
]
VO = [(0.2, "Dad bowled a two seventy nine. Two sons."), (2.55, "One bowls ten frames a day."), (4.7, "One says, next season."), (7.15, "Day thirty. Gutter. Again."),
      (9.7, "Day thirty. Next season."), (12.1, "Next day, he bowls again."), (15.05, "The other one? Next season. Again."),
      (17.6, "Two eighty. Dad clapped first."), (21.35, "Send this to someone who says next season.")]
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


ROLL = 1.2


def gen_throws():
    """[t_buraxma, növ]"""
    th, t = [], 1.15
    early = ['gutter', 'part', 'gutter', 'spare']
    late = ['strike', 'spare', 'strike', 'strike']
    while t < REVEAL - ROLL - .6:
        if 5.2 < t < 12.3:
            t = 12.3; continue
        d = day_at(t)
        th.append([round(t, 3), early[len(th) % 4] if d < 35 else late[len([x for x in th if x[0] > 12]) % 4]])
        t += 2.0 if d < 35 else 1.55
    return th


THROWS = gen_throws()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE BOWLER", "THE BROTHER"], hits=[], throws=THROWS)


def thok(v):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 85 * x) * np.exp(-x * 25) + S.bp(noise(n, 3), 200, 1500) * np.exp(-x * 50) * .4) * v * .5).astype(np.float32)


def rumble(dur, v, seed):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 50, 500) * np.minimum(1, x / .2) * (.6 + .4 * x / dur) * v * .16).astype(np.float32)


def crash(npins, v, seed):
    n = int(1.0 * S.SR); x = np.arange(n) / S.SR; s = np.zeros(n); rng = np.random.default_rng(seed)
    for k in range(npins * 3):
        j = int(rng.uniform(0, .45) * S.SR); f = rng.uniform(900, 2600); m = n - j; xx = np.arange(m) / S.SR
        s[j:] += (np.sin(2 * np.pi * f * xx) * .5 + S.bp(noise(m, seed + k), 1500, 7000) * .6) * np.exp(-xx * rng.uniform(25, 45)) * rng.uniform(.4, 1)
    body = S.bp(noise(n, seed + 99), 150, 2000) * np.exp(-x * 9) * min(1, npins / 6)
    return ((s * .25 + body * .5) * v * .6).astype(np.float32)


def womp(v):
    n = int(.6 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * (180 - 70 * x / .6) * x) * np.exp(-x * 4) * v * .08).astype(np.float32)


def roll(dur, v, seed):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 60, 400) * v * .03).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    NF = {'strike': 10, 'spare': 7, 'part': 4, 'gutter': 0}
    for i, (tr, kind) in enumerate(THROWS):
        fx.add(tr + .05, thok(.9), pan=-.3); fx.add(tr + .05, rumble(ROLL, .9, i), pan=0)
        if NF[kind]: fx.add(tr + ROLL, crash(NF[kind], 1.0 if kind == 'strike' else .7, 10 + i), pan=.3)
        else: fx.add(tr + ROLL * .4, thok(.4), pan=.1); fx.add(tr + ROLL + .1, womp(1.0), pan=0)
    fx.add(SINK + .25, roll(2.0, .2, 99), pan=0)  # sükut
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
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
    html = open(os.path.join(HERE, 'm52_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'atış:', THROWS)


if __name__ == '__main__':
    run(sys.argv[1])
