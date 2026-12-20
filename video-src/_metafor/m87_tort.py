"""M87 «Tort» — THE DECORATOR vs THE 'STORE-BOUGHT' (2026-12-21, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata, qızlarını tək böyüdürlər. Biri hər axşam qızının adını kremlə yazmağı öyrənir; o biri «The store can do it».
Day 30: hərflər axır, −5 + SÜKUT: ananın resept kartı + qızın qeydi «MOM ALWAYS WROTE MY NAME. — Lily, 6».
Son: ad günü, 7 şam, tortda «LILY». «SAME CAKE. SAME NAME. NEW HANDS.»
Yenilik: yaxın plan lupa (şəkil-içində-şəkil), kremlə yazı soldan sağa canlı çəkilir; səhvdə titrəyir və axır.
İşlətmə: python3 m87_tort.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS.\nRAISING DAUGHTERS ALONE.", "ALONE.", "gold"),
    (2.35, 4.50, "ONE LEARNS TO WRITE\nHER NAME IN ICING.", "IN ICING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"THE STORE CAN DO IT.\"", "THE STORE CAN DO IT.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE LETTERS MELTED AGAIN.", "MELTED AGAIN.", "red"),
    (9.55, 11.85, "THEN HE FOUND\nHER MOM'S RECIPE CARD.", "RECIPE CARD.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE TRIES AGAIN.", "TRIES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"THE STORE CAN DO IT.\"", "THE STORE CAN DO IT.", "red"),
    (17.40, 21.05, "SAME CAKE. SAME NAME.\nNEW HANDS.", "NEW HANDS.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO DOES IT ALL.", "DOES IT ALL.", "gold"),
]
VO = [(0.2, "Two dads. Raising daughters alone."), (2.55, "One learns to write her name in icing."), (4.7, "One says, the store can do it."), (7.15, "Day thirty. The letters melted again."),
      (9.7, "Then he found her mom's recipe card."), (12.1, "Next night, he tries again."), (15.05, "The other one? The store can do it."),
      (17.6, "Same cake. Same name. New hands."), (21.35, "Send this to a dad who does it all.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss]; yazı müddətin 72%-i, sonra nəticə
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 2.9, .55, 0], [12.2, 4.0, 1, 0]]
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE DECORATOR", "THE 'STORE-BOUGHT'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=['"MOM ALWAYS WROTE', 'MY NAME."'])


def chime(v):
    out = np.zeros(int(.9 * S.SR), np.float32)
    for k, f in enumerate([1568, 2093, 2637]):
        n = int(.9 * S.SR); x = np.arange(n) / S.SR; d = int(k * .05 * S.SR)
        out[d:] += (np.sin(2 * np.pi * f * x) * np.exp(-x * 6) * .05 * v)[:n - d].astype(np.float32)
    return out


def squeeze(dur, seed):  # krem sıxılma səsi
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 300, 1600) * .05 * (.6 + .4 * np.sin(2 * np.pi * 5 * x)) * np.minimum(1, x * 20) * np.minimum(1, (dur - x) * 20)).astype(np.float32)


def plop():
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * (180 - 120 * x) * x) * np.exp(-x * 14) * .2).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        fx.add(t0, squeeze(dur * .72, 11 + i))
        if miss:
            fx.add(t0 + dur * .72, plop()); fx.add(t0 + dur * .72 + .25, plop())
        else:
            fx.add(t0 + dur * .72, chime(.9 + .4 * (acc > .9)))
    fx.add(SINK - .2, plop()); fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['C', 'G', 'Am', 'F'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
        mus.add(t0 + .55, S.piano(S.hz(['E4', 'G4', 'A4', 'C5'][k3 % 4]), .6, .1))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['F', 'C', 'G', 'Am', 'F', 'G', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
    for k5, nt in enumerate(['G4', 'G4', 'A4', 'G4', 'C5', 'B4']): fx.add(REVEAL + .3 + k5 * .45, S.piano(S.hz(nt), .9, .22))  # ad günü melodiyası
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm87_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
