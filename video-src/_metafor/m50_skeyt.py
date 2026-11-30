"""M50 «Skeyt» — THE DAD vs THE "TOO OLD" GUY (2026-12-01, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format + EMOSİYA hekayəsi).

Yuxarı: 41 yaşlı ata qarajdan 1999-cu ilin skeytini çıxarır, hər gün 10 dəq ollie öyrənir; əvvəl lövhə konusa dəyir (BAIL), getdikcə POP → CLACK.
Day 30: ağır yıxılma → SÜKUT + boş skeytin yaxın planı (SINCE 1999 stikeri, təkər yavaşlayır). Pilləkəndə oğlu baxır, Day 250+ öz skeyti əlində.
Aşağı: eyni yaş, divanda «I'm too old», divanın arxasında öz köhnə skeyti tozlanır. Son: «HIS SON WAS WATCHING.»
Yenilik: sükut kadrı (musiqi və SFX kəsilir, yalnız təkər), hekayə sonluğu (istifadəçi 11-30 EMOSİYA qaydası).
İşlətmə: python3 m50_skeyt.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "SAME AGE. 41.\nTWO PLANS.", "TWO PLANS.", "gold"),
    (2.35, 4.50, "ONE DUSTS OFF\nHIS OLD BOARD.", "HIS OLD BOARD.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M TOO OLD.\"", "\"I'M TOO OLD.\"", "red"),
    (7.00, 9.45, "DAY 30.\nHE FALLS. HARD.", "HARD.", "red"),
    (9.55, 11.85, "DAY 30.\n\"TOLD YOU.\"", "\"TOLD YOU.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE GETS BACK ON.", "GETS BACK ON.", "green"),
    (14.95, 17.25, "THE OTHER?\nSTILL \"TOO OLD.\"", "\"TOO OLD.\"", "red"),
    (17.40, 21.05, "HIS SON\nWAS WATCHING.", "WAS WATCHING.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO SAYS HE'S TOO OLD.", "TOO OLD.", "gold"),
]
VO = [(0.2, "Same age. Forty one. Two plans."), (2.5, "One dusts off his old board."), (4.7, "One says, I'm too old."), (7.15, "Day thirty. He falls. Hard."),
      (9.7, "Day thirty. Told you."), (12.1, "Next day, he gets back on."), (15.05, "The other one? Still too old."),
      (17.7, "His son was watching."), (21.35, "Send this to someone who says he's too old.")]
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


def gen_attempts():
    """[t_pop, ok]"""
    at, t = [], 1.3
    early = [0, 0, 1]
    while t < REVEAL - 1.15:
        if 6.3 < t < 12.9:
            t = 12.9; continue
        d = day_at(t)
        ok = early[len(at) % 3] if d < 35 else (0 if len(at) == 5 else 1)
        at.append([round(t, 3), ok])
        t += 2.3 if d < 35 else 1.6
    return at


ATT = gen_attempts()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE DAD", "THE \"TOO OLD\" GUY"], hits=[], attempts=ATT)


def roll(dur, v, seed):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    rum = S.bp(noise(n, seed), 60, 700) * (1 + .3 * np.sin(2 * np.pi * 11 * x))
    clk = np.zeros(n); per = int(S.SR * .09)
    for k in range(0, n, per): clk[k:k + 60] += np.exp(-np.arange(min(60, n - k)) / 12) * .5
    return ((rum * .12 + S.bp(clk, 800, 4000) * .3) * np.minimum(1, x / .1) * np.minimum(1, (dur - x) / .1) * v).astype(np.float32)


def pop_(v):
    n = int(.2 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, 4), 1500, 9000) * np.exp(-x * 120) + np.sin(2 * np.pi * 420 * x) * np.exp(-x * 60) * .5) * v * .6).astype(np.float32)


def clack(v, seed):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 400, 6000) * np.exp(-x * 45) + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30) * .6) * v * .55).astype(np.float32)


def thock(v):
    n = int(.2 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 300 * x) * np.exp(-x * 40) + S.bp(noise(n, 13), 500, 3000) * np.exp(-x * 60) * .4) * v * .35).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (tp, ok) in enumerate(ATT):
        if ok:
            fx.add(tp - 1.15, roll(.85, .9, i), pan=-.3); fx.add(tp, pop_(1.0), pan=0); fx.add(tp + .5, clack(1.0, i), pan=.2); fx.add(tp + .5, roll(.55, .9, i + 40), pan=.3)
        else:
            fx.add(tp - 1.15, roll(.85, .9, i), pan=-.3); fx.add(tp, pop_(.8), pan=0); fx.add(tp + .17, thock(1.0), pan=.2)
            fx.add(tp + .3, clack(.8, i + 7), pan=.1); fx.add(tp + .45, clack(.45, i + 9), pan=0)
    fx.add(SINK + .25, roll(2.0, .35, 99), pan=0)  # sükut: yalnız təkər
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
    html = open(os.path.join(HERE, 'm50_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'cəhd:', ATT)


if __name__ == '__main__':
    run(sys.argv[1])
