"""M55 «Badminton» — THE PLAYER vs THE WAITER (2026-12-05, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Ata 26 yay heç uduzmayıb. Bir qız hər gün qarajın divarına qarşı oynayır, o biri «yay gəlsin» deyə gözləyir (pəncərədə yağış/qar).
Day 30: SÜKUT + atanın lentli raketkası (DAD · SUMMER CHAMP · 1998). Son: 21–19, ata shuttle-ı yuxarı qaldırır → «HE KEPT THE SHUTTLE.»
Yenilik: həlledici SMASH slow-motion (1.2 s, uzun qızılı iz, vinyet, ürək döyüntüsü, musiqi susur) → hədəfin ortası.
İşlətmə: python3 m55_badminton.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "DAD WON EVERY SUMMER.\nEVERY SINGLE ONE.", "EVERY SUMMER.", "gold"),
    (2.35, 4.50, "ONE DAUGHTER\nPRACTICES EVERY DAY.", "PRACTICES", "green"),
    (4.60, 6.85, "ONE WAITS\nFOR SUMMER.", "WAITS", "red"),
    (7.00, 9.45, "DAY 30.\nMISSED. AGAIN.", "MISSED.", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL RAINING.", "STILL RAINING.", "red"),
    (12.00, 14.85, "NEXT DAY.\nSHE PRACTICES AGAIN.", "PRACTICES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\nSTILL WAITING.", "STILL WAITING.", "red"),
    (17.40, 21.05, "21-19. DAD LOST.\nHE KEPT THE SHUTTLE.", "KEPT THE SHUTTLE.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWAITING FOR SUMMER.", "WAITING FOR SUMMER.", "gold"),
]
VO = [(0.2, "Dad won every summer. Every single one."), (2.55, "One daughter practices every day."), (4.7, "One waits for summer."), (7.15, "Day thirty. Missed. Again."),
      (9.7, "Day thirty. Still raining."), (12.1, "Next day, she practices again."), (15.05, "The other one? Still waiting."),
      (17.6, "Twenty one, nineteen. Dad lost. He kept the shuttle."), (21.35, "Send this to someone waiting for summer.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]


def day_at(t):
    d = DAYS[0][1]
    for i in range(len(DAYS) - 1):
        (a, d0), (b, d1) = DAYS[i], DAYS[i + 1]
        if t >= a:
            u = min(1, max(0, (t - a) / (b - a))); u = u * u * (3 - 2 * u); d = d0 + (d1 - d0) * u
    return d


# ralli: [t0, zərbə sayı, period, miss]
RALLIES = [[0.9, 2, 0.9, 1], [3.45, 3, 0.8, 1], [12.25, 6, 0.58, 0]]
SMASH = [15.93, 17.13]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE PLAYER", "THE WAITER"], hits=[], rallies=RALLIES, smash=SMASH)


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
            fx.add(c, pok(1700, 90, 1.0, i * 50 + k), pan=-.35)  # raketka «thwack»
            if k == n - 1 and miss:
                fx.add(c + .45 * P, pok(600, 45, .8, 9), pan=.4); fx.add(c + .62 * P + .1, whiff(1.0), pan=-.5); break
            fx.add(c + .45 * P, pok(600, 45, .8, i * 50 + k * 3), pan=.4)  # divar «tok»
        if miss:
            fx.add(t0 + n * P + .3, pok(2600, 140, .3, 31), pan=-.6)
    # SLOW-MO smash: zərbə → nəfəs/ürək → hədəf
    fx.add(SMASH[0], pok(1500, 40, 1.1, 88), pan=-.3); fx.add(SMASH[0], S.whoosh(1.2, .5))
    for hb in (SMASH[0] + .25, SMASH[0] + .75):
        fx.add(hb, S.kick(.5)); fx.add(hb + .2, S.kick(.32))
    fx.add(SMASH[1], pok(420, 30, 1.3, 89), pan=.4); fx.add(SMASH[1], S.boom(.35))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2 or SMASH[0] - .2 < t0 < SMASH[1]: continue  # SÜKUT + slow-mo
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
    html = open(os.path.join(HERE, 'm55_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'ralli:', RALLIES, 'smash:', SMASH)


if __name__ == '__main__':
    run(sys.argv[1])
