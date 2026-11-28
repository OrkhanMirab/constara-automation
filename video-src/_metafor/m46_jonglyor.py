"""M46 «Jonglyor» — THE JUGGLER vs THE SCROLLER (2026-11-29, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format).

Yuxarı: hər gün 10 dəq 3 topla jonglyor; əvvəl 2–3 tutmadan sonra top düşür (THUD), getdikcə uzun, sürətli kaskad (pat-pat-pat).
Day 30: hər üç top düşür (−5). Aşağı: divanda jonglyor kliplərinə baxır («THAT LOOKS EASY»), rəfdə açılmamış JUGGLING SET.
Yenilik: kaskad fizikası (top 2 beat uçur, 1 beat əldə), düşən top sıçrayıb yuvarlanır, tutma sayğacı ritmlə yanır.
İşlətmə: python3 m46_jonglyor.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "SAME 3 BALLS.\nTWO PLANS.", "TWO PLANS.", "gold"),
    (2.35, 4.50, "ONE PRACTICES\n10 MINUTES A DAY.", "10 MINUTES", "green"),
    (4.60, 6.85, "ONE WATCHES\nJUGGLING CLIPS.", "JUGGLING CLIPS.", "red"),
    (7.00, 9.45, "DAY 30.\nDROPS THEM ALL.", "DROPS THEM ALL.", "red"),
    (9.55, 11.85, "DAY 30.\n\"THAT LOOKS EASY.\"", "\"THAT LOOKS EASY.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE PICKS THEM UP.", "PICKS THEM UP.", "green"),
    (14.95, 17.25, "THE OTHER?\nONE MORE CLIP.", "ONE MORE CLIP.", "red"),
    (17.40, 21.05, "EASY IS JUST PRACTICE\nYOU DIDN'T SEE.", "YOU DIDN'T SEE.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO SAYS \"THAT LOOKS EASY.\"", "\"THAT LOOKS EASY.\"", "gold"),
]
VO = [(0.2, "Same three balls. Two plans."), (2.45, "One practices, ten minutes a day."), (4.65, "One watches juggling clips."), (7.15, "Day thirty. Drops them all."),
      (9.6, "Day thirty. That looks easy."), (12.05, "Next day, he picks them up."), (15.0, "The other one? One more clip."),
      (17.5, "Easy is just practice you didn't see."), (21.35, "Send this to someone who says, that looks easy.")]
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


def gen_runs():
    """seriyalar: {t0, b (beat), n (atış), drop (son atış düşür), h (hündürlük), end}"""
    runs, rng = [], np.random.default_rng(46)

    def add(t, n, drop, b=None):
        d = day_at(t); lvl = cl(d / 200); b = b or .36 - .1 * lvl
        runs.append(dict(t0=round(t, 3), b=round(b, 3), n=n, drop=drop, h=round(.75 - .15 * lvl, 3), end=round(t + n * b + 2 * b, 3)))
        return t + n * b + 2 * b
    t = .5
    while t < 5.6:  # 1-ci həftələr: 2–4 atış, sonra düşür
        t = add(t, int(rng.integers(2, 5)), True) + .55
    t = add(12.1, 3, True) + .15  # fasilədən sonra: yenə düşür
    b = .26
    add(t, int((REVEAL - .25 - t) / b) - 2, False, b)  # uzun kaskad
    return runs


RUNS = gen_runs()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE JUGGLER", "THE SCROLLER"], hits=[], runs=RUNS)


def swish(v):
    n = int(.22 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 21), 900, 4500) * np.sin(np.pi * x / .22) ** 2 * v * .1).astype(np.float32)


def pat(v, seed):
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    s = S.bp(noise(n, seed), 300, 2500) * np.exp(-x * 70) + np.sin(2 * np.pi * 220 * x) * np.exp(-x * 60) * .4
    return (s * v * .55).astype(np.float32)


def thud(v, seed):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    s = np.sin(2 * np.pi * (90 + 60 * np.exp(-x * 40)) * x) * np.exp(-x * 20) + S.bp(noise(n, seed), 200, 1500) * np.exp(-x * 50) * .5
    return (s * v * .6).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    k = 0
    for r in RUNS:
        last = r['n'] - (1 if r['drop'] else 0)
        for j in range(r['n']):
            tj = r['t0'] + j * r['b']
            fx.add(tj - .03, swish(.35), pan=-.1)
            if j < last: fx.add(tj + 2 * r['b'], pat(.8 + .2 * cl(day_at(tj) / 150), k), pan=.1 if j % 2 else -.1); k += 1
        if r['drop']:
            td = r['t0'] + (r['n'] - 1) * r['b'] + 2 * r['b'] * .7
            fx.add(td, thud(.9, k), pan=.3); fx.add(td + .28, thud(.45, k + 1), pan=.35); fx.add(td + .5, thud(.2, k + 2), pan=.4)
    for q in range(3):
        fx.add(SINK + .15 + q * .1, thud(.8, 70 + q), pan=-.2 + q * .2)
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
    html = open(os.path.join(HERE, 'm46_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'seriya:', [(r['t0'], r['n'], r['drop']) for r in RUNS])


if __name__ == '__main__':
    run(sys.argv[1])
