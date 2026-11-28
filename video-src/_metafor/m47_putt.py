"""M47 «Putt» — THE PUTTER vs THE GEAR GUY (2026-11-29, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format).

Yuxarı: hər gün 10 dəq evdə putt xalçasında top vurur; əvvəl top qısa qalır / keçir / stəkanın kənarından qaçır, getdikcə PLINK — stəkanda.
Day 30: on dəfə ardıcıl qaçırır (−5). Aşağı: künçdə $900-lıq golf çantası tozlanır, o divanda golf videolarına baxır («I'D MAKE THAT»).
Yenilik: kamera topu izləyir (pan) və geri qayıdır; top yavaşlama fizikası + lip-out sıçrayışı.
İşlətmə: python3 m47_putt.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (2.35, 4.50, "ONE PUTTS\n10 MINUTES A DAY.", "10 MINUTES", "green"),
    (4.60, 6.85, "ONE BUYS THE GEAR\nAND WATCHES GOLF.", "BUYS THE GEAR", "red"),
    (7.00, 9.45, "DAY 30.\nTEN MISSES IN A ROW.", "TEN MISSES", "red"),
    (9.55, 11.85, "DAY 30.\n\"I'D MAKE THAT.\"", "\"I'D MAKE THAT.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE PUTTS AGAIN.", "PUTTS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nONE MORE VIDEO.", "ONE MORE VIDEO.", "red"),
    (17.40, 21.05, "THE BAG DOESN'T\nSINK THE PUTT.", "SINK THE PUTT.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWITH A $900 GOLF BAG.", "$900 GOLF BAG.", "gold"),
]
VO = [(0.2, "Same goal. Two plans."), (2.45, "One putts, ten minutes a day."), (4.65, "One buys the gear, and watches golf."), (7.15, "Day thirty. Ten misses in a row."),
      (9.6, "Day thirty. I'd make that."), (12.05, "Next day, he putts again."), (15.0, "The other one? One more video."),
      (17.5, "The bag doesn't sink the putt."), (21.35, "Send this to someone with a nine hundred dollar golf bag.")]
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


D_CUP = 3.2 - .32


def gen_putts():
    """[t vuruş, L (yuvarlanma məsafəsi), ok, Tr (yuvarlanma vaxtı), növ]"""
    pu, t, rng = [], 1.0, np.random.default_rng(47)
    early = ['short', 'long', 'lip', 'in', 'short']
    while t < REVEAL - 1.0:
        if 6.0 < t < 12.5:
            t = 12.5; continue
        d = day_at(t); lvl = cl(d / 180)
        if d < 35: kind = early[len(pu) % len(early)]
        else: kind = 'in' if rng.random() < .55 + .45 * lvl else 'lip'
        L = {'short': D_CUP * float(rng.uniform(.6, .8)), 'long': D_CUP + float(rng.uniform(.5, .8)), 'lip': D_CUP + float(rng.uniform(.25, .45)), 'in': D_CUP}[kind]
        Tr = (1.15 if kind != 'short' else .95) if d < 35 else .8
        pu.append([round(t, 3), round(L, 3), int(kind == 'in'), Tr, kind])
        t += Tr + (1.15 if d < 35 else .42)
    return pu


PUTTS = gen_putts()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE PUTTER", "THE GEAR GUY"], hits=[], putts=PUTTS)


def tick(v):
    n = int(.15 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, 5), 2500, 9000) * np.exp(-x * 150) + np.sin(2 * np.pi * 1300 * x) * np.exp(-x * 60) * .3) * v * .5).astype(np.float32)


def roll(dur, v):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 8), 100, 900) * (1 - x / dur) * v * .1).astype(np.float32)


def plink(v):
    n = int(.6 * S.SR); x = np.arange(n) / S.SR; s = np.zeros(n)
    for dt, a in ((0, 1), (.07, .6), (.12, .4), (.16, .25)):
        k = int(dt * S.SR); xx = x[:n - k]
        s[k:] += a * (np.sin(2 * np.pi * 2400 * xx) * np.exp(-xx * 35) * .4 + np.sin(2 * np.pi * 380 * xx) * np.exp(-xx * 25))
    return (s * v * .3).astype(np.float32)


def bonk(v):
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * 900 * x) * np.exp(-x * 70) * v * .2).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for t0, L, ok, Tr, kind in PUTTS:
        fx.add(t0, tick(.9), pan=-.2); fx.add(t0 + .02, roll(Tr, .9), pan=.1)
        if ok: fx.add(t0 + Tr, plink(1.0), pan=.3)
        elif kind == 'lip': fx.add(t0 + Tr * .75, bonk(1.0), pan=.3)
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
    html = open(os.path.join(HERE, 'm47_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'putt:', [(p[0], p[4]) for p in PUTTS])


if __name__ == '__main__':
    run(sys.argv[1])
