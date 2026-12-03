"""M53 «Stolüstü tennis» — THE PLAYER vs THE COLLECTOR (2026-12-04, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Baba 1971-dən bəri heç vaxt uduzmayıb. Bir nəvə hər gün masanın qaldırılmış yarısına qarşı oynayır (əvvəl MISS, getdikcə uzun ralli), o biri hər ay yeni raketka alır.
Day 30: SÜKUT + babanın köhnə raketkası (GRANDPA · CLUB CHAMPION 1971). Son: 11–9, baba ayağa qalxıb əl çalır → «HE'D WAITED YEARS FOR THAT.»
Yenilik: top izi + ritmik pok-tik foley (raketka/masa/lövhə ayrı tembrlər), ralli sayğacı zərbədə pop.
İşlətmə: python3 m53_tennis.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "GRANDPA NEVER LOST.\nNOT ONCE.", "NEVER LOST.", "gold"),
    (2.35, 4.50, "ONE GRANDSON\nPRACTICES EVERY DAY.", "PRACTICES", "green"),
    (4.60, 6.85, "ONE BUYS\nANOTHER PADDLE.", "ANOTHER PADDLE.", "red"),
    (7.00, 9.45, "DAY 30.\nMISSED. AGAIN.", "MISSED.", "red"),
    (9.55, 11.85, "DAY 30.\nPADDLE NUMBER TWO.", "NUMBER TWO.", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE PRACTICES AGAIN.", "PRACTICES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nSTILL SHOPPING.", "SHOPPING.", "red"),
    (17.40, 21.05, "11-9. GRANDPA LOST.\nHE'D WAITED YEARS FOR THAT.", "WAITED YEARS", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO BUYS GEAR FIRST.", "BUYS GEAR FIRST.", "gold"),
]
VO = [(0.2, "Grandpa never lost. Not once."), (2.55, "One grandson practices every day."), (4.7, "One buys another paddle."), (7.15, "Day thirty. Missed. Again."),
      (9.7, "Day thirty. Paddle number two."), (12.1, "Next day, he practices again."), (15.05, "The other one? Still shopping."),
      (17.6, "Eleven, nine. Grandpa lost. He'd waited years for that."), (21.35, "Send this to someone who buys gear first.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]


def day_at(t):
    d = DAYS[0][1]
    for i in range(len(DAYS) - 1):
        (a, d0), (b, d1) = DAYS[i], DAYS[i + 1]
        if t >= a:
            u = min(1, max(0, (t - a) / (b - a))); u = u * u * (3 - 2 * u); d = d0 + (d1 - d0) * u
    return d


# ralli: [t0, zərbə sayı, period, miss]
RALLIES = [[0.9, 2, 0.95, 1], [3.45, 3, 0.85, 1], [12.25, 8, 0.62, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE PLAYER", "THE COLLECTOR"], hits=[], rallies=RALLIES)
SEGF = [0, .28, .5, .72]


def pok(f, dec, v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * f * x) * np.exp(-x * dec) + S.bp(noise(n, seed), 1500, 6000) * np.exp(-x * dec * 1.8) * .5) * v * .5).astype(np.float32)


def whiff(v):
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 77), 800, 4000) * np.sin(np.pi * x / .25) * v * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, n, P, miss) in enumerate(RALLIES):
        for k in range(n):
            c = t0 + k * P
            if c > REVEAL - .15: break
            fx.add(c, pok(1250, 70, 1.0, i * 50 + k), pan=-.35)
            for j, (f, dec, v, pan) in enumerate([(2300, 110, .7, .05), (900, 60, .8, .4), (2300, 110, .7, .1)]):
                if k == n - 1 and miss and j == 2:
                    fx.add(c + SEGF[3] * P, pok(2300, 110, .7, 9), pan=.1); fx.add(c + P, whiff(1.0), pan=-.5); break
                tt = c + SEGF[j + 1] * P
                if tt < REVEAL - .1: fx.add(tt, pok(f, dec, v, i * 50 + k * 3 + j), pan=pan)
        if miss:
            fx.add(t0 + n * P + .45, pok(2600, 140, .35, 31), pan=-.6); fx.add(t0 + n * P + .7, pok(2600, 160, .22, 32), pan=-.6)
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
    html = open(os.path.join(HERE, 'm53_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'ralli:', RALLIES)


if __name__ == '__main__':
    run(sys.argv[1])
