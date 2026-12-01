"""M51 «Beysbol» — THE HITTER vs THE BLAMER (2026-12-02, gecə planı; işıqlı bölünmüş ekran, təsdiqlənmiş format + EMOSİYA hekayəsi).

Hər ikisi komandadan çıxarılıb. Yuxarı: batting cage-də hər gün 100 top; əvvəl qaçırır (top arxa tora — WHUMP), getdikcə CRACK.
Day 30: qolu ağrıyır (−5) → SÜKUT + köhnə siyahının yaxın planı («D. COLE — NOT SELECTED»). Aşağı: «It's rigged», «Coach hates me».
Son: yeni mövsümün siyahısı — «1. D. COLE» qızılı, «MADE THE TEAM» möhürü. «NEXT TRYOUTS. FIRST NAME ON THE LIST.»
Yenilik: hit-stop (zərbə anında 0.1 s donma + ulduz flaşı), siyahı kartı qrafik kartının yerinə.
İşlətmə: python3 m51_beysbol.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "BOTH GOT CUT\nFROM THE TEAM.", "CUT", "red"),
    (2.35, 4.50, "ONE HITS\n100 BALLS A DAY.", "100 BALLS", "green"),
    (4.60, 6.85, "ONE SAYS\n\"IT'S RIGGED.\"", "\"IT'S RIGGED.\"", "red"),
    (7.00, 9.45, "DAY 30.\nSTILL NOT GOOD ENOUGH.", "NOT GOOD ENOUGH.", "red"),
    (9.55, 11.85, "DAY 30.\n\"TOLD YOU. RIGGED.\"", "\"TOLD YOU. RIGGED.\"", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE SWINGS AGAIN.", "SWINGS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nSTILL BLAMING.", "STILL BLAMING.", "red"),
    (17.40, 21.05, "NEXT TRYOUTS.\nFIRST NAME ON THE LIST.", "FIRST NAME", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO GOT CUT.", "WHO GOT CUT.", "gold"),
]
VO = [(0.2, "Both got cut from the team."), (2.5, "One hits a hundred balls a day."), (4.7, "One says, it's rigged."), (7.15, "Day thirty. Still not good enough."),
      (9.7, "Day thirty. Told you. Rigged."), (12.1, "Next day, he swings again."), (15.05, "The other one? Still blaming."),
      (17.6, "Next tryouts. First name on the list."), (21.35, "Send this to someone who got cut.")]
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


def gen_swings():
    """[t_kontakt, ok]"""
    sw, t = [], 1.35
    early = [0, 0, 1, 0]
    while t < REVEAL - .9:
        if 6.4 < t < 12.7:
            t = 12.7; continue
        d = day_at(t)
        ok = early[len(sw) % 4] if d < 35 else (0 if len(sw) % 5 == 4 else 1)
        sw.append([round(t, 3), ok])
        t += 1.55 if d < 35 else 1.15
    return sw


SWINGS = gen_swings()
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE HITTER", "THE BLAMER"], hits=[], swings=SWINGS)


def crack(v):
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    snap = S.bp(noise(n, 4), 1800, 11000) * np.exp(-x * 90)
    wood = sum(a * np.sin(2 * np.pi * f * x) for f, a in ((1350, 1), (2240, .6), (3100, .3))) * np.exp(-x * 28)
    return ((snap * 1.0 + wood * .35 + np.sin(2 * np.pi * 120 * x) * np.exp(-x * 40) * .5) * v * .6).astype(np.float32)


def whump(v, seed):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 80, 700) * np.exp(-x * 25) + np.sin(2 * np.pi * 70 * x) * np.exp(-x * 30) * .5) * v * .45).astype(np.float32)


def launch(v):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 95 * x) * np.exp(-x * 30) + S.bp(noise(n, 21), 400, 2500) * np.exp(-x * 20) * .4) * v * .35).astype(np.float32)


def swish(v):
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 31), 700, 4000) * np.sin(np.pi * x / .25) ** 2 * v * .18).astype(np.float32)


def roll(dur, v, seed):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 60, 400) * v * .03).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (tp, ok) in enumerate(SWINGS):
        fx.add(tp - .6, launch(.9), pan=.4); fx.add(tp - .1, swish(.9), pan=-.2)
        if ok: fx.add(tp, crack(1.0), pan=0)
        else: fx.add(tp + .25, whump(.9, i), pan=-.4)
    fx.add(SINK + .25, roll(2.0, .2, 99), pan=0)  # sükut: yalnız uzaq uğultu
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
    html = open(os.path.join(HERE, 'm51_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'zərbə:', SWINGS)


if __name__ == '__main__':
    run(sys.argv[1])
