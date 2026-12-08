"""M63 «Beşik» — THE BUILDER vs THE BUYER (2026-12-09, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki gələcək ata, körpə iyunda. Biri hər gecə qarajda bir taxta kəsir (mişar, yonqar; əvvəl CROOKED), arxada beşik yığılır; o biri «We'll buy one».
Day 30: SÜKUT + USG şəkli «BABY · DUE JUNE 3». Son: körpə onun düzəltdiyi beşikdə.
Yenilik: ilk saniyədən sürətli mişar + yonqar + fonda günlərlə yığılan beşik.
İşlətmə: python3 m63_besik.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS-TO-BE.\nBABY DUE IN JUNE.", "DUE IN JUNE.", "gold"),
    (2.35, 4.50, "ONE BUILDS A CRIB.\nONE BOARD A NIGHT.", "ONE BOARD A NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"WE'LL BUY ONE.\"", "WE'LL BUY ONE.", "red"),
    (7.00, 9.45, "DAY 30.\nCROOKED CUT. AGAIN.", "CROOKED CUT.", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL SCROLLING CRIBS.", "SCROLLING CRIBS.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE SAWS AGAIN.", "SAWS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"IKEA HAS ONE.\"", "IKEA HAS ONE.", "red"),
    (17.40, 21.05, "THE BABY CAME HOME.\nTO A CRIB HE BUILT.", "A CRIB HE BUILT.", "gold"),
    (21.20, 25.80, "SEND THIS TO\nA DAD-TO-BE.", "A DAD-TO-BE.", "gold"),
]
VO = [(0.2, "Two dads to be. Baby due in June."), (2.55, "One builds a crib. One board a night."), (4.7, "One says, we'll buy one."), (7.15, "Day thirty. Crooked cut. Again."),
      (9.7, "Day thirty. Still scrolling cribs."), (12.1, "Next night, he saws again."), (15.05, "The other one? IKEA has one."),
      (17.6, "The baby came home. To a crib he built."), (21.35, "Send this to a dad to be.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, kart sayı, period, miss]
SESSIONS = [[0.3, 7, .36, 1], [3.6, 7, .36, 0], [12.2, 6, .32, 0], [14.7, 6, .3, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE BUILDER", "THE BUYER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def saw(v, seed, d):
    n = int(d * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1200, 6000) * np.sin(np.pi * x / d) * v * .22).astype(np.float32)


def knock(v, seed):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 160 * x) * np.exp(-x * 22) + S.bp(noise(n, seed), 200, 1500) * np.exp(-x * 30)) * v * .5).astype(np.float32)


def buzz(v):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * np.exp(-x * 6) * v * .06).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, n, P, miss) in enumerate(SESSIONS):
        for k in range(n):
            for h in (0, .5):
                tf = t0 + (k + h) * P
                if tf > REVEAL - .2: break
                fx.add(tf, saw(.9, i * 50 + k * 2 + int(h * 2), P / 2), pan=.15)
        if miss:
            fx.add(t0 + n * P * .6, buzz(1))
        else:
            fx.add(t0 + n * P + .35, knock(1.0, 70 + i))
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
    html = open(os.path.join(HERE, 'm63_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
