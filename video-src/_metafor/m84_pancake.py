"""M84 «Pancake» — THE FLIPPER vs THE 'ORDER PIZZA' (2026-12-19, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki boşanmış ata, qızları hər iki həftədən bir gəlir. Biri hər gecə tavada pancake çevirməyi öyrənir; o biri «we'll order pizza».
Day 30: pancake yerə düşür, −5 + SÜKUT: qızın çantasında qeyd «MOM, CAN I STAY AT YOUR HOUSE THIS WEEKEND? — Mia».
Son: şənbə səhəri, ayı formalı pancake. «SHE ONLY STAYS TWO DAYS A WEEK. HE MAKES THEM COUNT.»
Yenilik: tava fizikası (qövs, fırlanma, tavaya düşmə / yerə SPLAT, boşqabda qalaq, ayı pancake).
İşlətmə: python3 m84_pancake.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
import coldopen  # noqa: E402
from m37_basketbol import R, noise  # noqa: E402

FPS, DUR = 30, 26.0
SINK, REVEAL, END = 7.1, 17.4, 21.2
COLD = 1.6
TEXTS = [
    (0.05, 2.25, "TWO DADS.\nEVERY OTHER WEEKEND.", "EVERY OTHER WEEKEND.", "gold"),
    (2.35, 4.50, "ONE PRACTICES PANCAKES\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"WE'LL ORDER PIZZA.\"", "ORDER PIZZA.", "red"),
    (7.00, 9.45, "DAY 30.\nON THE FLOOR AGAIN.", "THE FLOOR AGAIN.", "red"),
    (9.55, 11.85, "HE FOUND THIS\nIN HER BACKPACK.", "HER BACKPACK.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE FLIPS AGAIN.", "FLIPS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"WE'LL ORDER PIZZA.\"", "ORDER PIZZA.", "red"),
    (17.40, 21.05, "SHE ONLY STAYS TWO DAYS A WEEK.\nHE MAKES THEM COUNT.", "MAKES THEM COUNT.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO MAKES IT COUNT.", "MAKES IT COUNT.", "gold"),
]
VO = [(0.2, "Two dads. Every other weekend."), (2.55, "One practices pancakes every night."), (4.7, "One says, we'll order pizza."), (7.15, "Day thirty. On the floor again."),
      (9.7, "He found this in her backpack."), (12.1, "Next night, he flips again."), (15.05, "The other one? We'll order pizza."),
      (17.6, "She only stays two days a week. He makes them count."), (21.35, "Send this to a dad who makes it count.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss (pancake yerə)]; çevirmələr t0+.6+k*FP (FP .95, havada .72 s)
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
FP, FD = .95, .72
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE FLIPPER", "THE 'ORDER PIZZA'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "MAKES SATURDAYS COUNT."])


def sizzle(dur, v):  # tavada cızıltı
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    env = np.minimum(1, x / .2) * np.minimum(1, (dur - x) / .3)
    crack = (noise(n, 5) > 2.6).astype(np.float32) * .5
    return ((S.bp(noise(n, 9), 3000, 10000) * .05 + S.bp(crack, 2000, 8000) * .15) * env * v).astype(np.float32)


def fwap(v, seed):  # çevirmə — hava zərbəsi
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 300, 2000) * np.exp(-x * 14) * .3 * v).astype(np.float32)


def pat(v):  # tavaya düşmə
    n = int(.2 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30) * .25 * v + S.bp(noise(n, 3), 500, 3000) * np.exp(-x * 40) * .2 * v).astype(np.float32)


def splat():
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 44), 150, 1500) * np.exp(-x * 9) * .45 + np.sin(2 * np.pi * 90 * x) * np.exp(-x * 14) * .3).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        fx.add(t0, sizzle(dur, .8))
        nf = 1 if miss else 4 if acc > .9 else 2
        for k in range(nf):
            tf = t0 + .6 + k * FP
            fx.add(tf, fwap(1, 50 + i * 10 + k))
            if miss:
                fx.add(tf + FD * .9, splat())
            else:
                fx.add(tf + FD, pat(1)); fx.add(tf + FD + .05, S.piano(S.hz(['C5', 'E5', 'G5', 'C6'][k]), .5, .08 + .04 * acc))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['C', 'G', 'Am', 'F'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
        mus.add(t0 + .55, S.piano(S.hz(['A4', 'G4', 'B4', 'C5'][k3 % 4]), .6, .1))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['F', 'C', 'G', 'Am', 'F', 'G', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        mus.add(t0 + .62, S.piano(S.hz('E5'), 1.0, .16))
    fx.add(REVEAL + .4, S.piano(S.hz('E5'), 1.2, .35)); fx.add(REVEAL + .9, S.piano(S.hz('C5'), 1.6, .35))
    m = S.apply_reverb(mus.x, S.reverb_ir(2.0), .2)[:N]; f = S.apply_reverb(fx.x, S.reverb_ir(.8, 6000, 5), .1)[:N]
    vo = M33.voice_track(N)
    out = S.mix(vo, m, f, duck_db=8.0)[:N] if vo is not None else (m * .6 + f * .9)[:N]
    if vo is None:
        out = np.tanh(out * 1.1) / np.tanh(1.1); out = out / (np.max(np.abs(out)) + 1e-9) * .9
    fade = int(1.4 * S.SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    out = coldopen.audio(out, COLD)
    import soundfile as sf
    sf.write(path, out, S.SR)


def run(scr):
    os.makedirs(scr, exist_ok=True)
    html = coldopen.wrap(open(os.path.join(HERE, 'm84_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
