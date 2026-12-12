"""M72 «Balıq» — THE FISHER vs THE PROMISER (2026-12-13, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata oğluna «balığa gedəcəyik» dedi. Biri hər axşam göl kənarında atış məşq edir (əvvəl hədəfdən uzaq, ip DOLAŞIR), o biri «Next weekend».
Day 30: SÜKUT + tilov qutusunda uşaq rəsmi «ME + DAD — this summer!!». Aşağıda təqvim: «SUMMER ENDS».
Son: şəfəqdə körpü, oğul ilk balığını çəkir — «HE WON'T REMEMBER THE FISH. HE'LL REMEMBER DAD CAME.»
Yenilik: tilov qövsü + ipin parabola uçuşu + hədəf halqası (dəqiqlik görünür) + suda dalğalar; çarx «zzzz» + «plop».
İşlətmə: python3 m72_baliq.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS PROMISED:\n\"WE'LL GO FISHING.\"", "FISHING.", "gold"),
    (2.35, 4.50, "ONE PRACTICES CASTING\nEVERY EVENING.", "EVERY EVENING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"NEXT WEEKEND.\"", "NEXT WEEKEND.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE LINE TANGLED.", "TANGLED.", "red"),
    (9.55, 11.85, "DAY 30.\nSUMMER'S ALMOST GONE.", "ALMOST GONE.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nHE CASTS AGAIN.", "CASTS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"NEXT WEEKEND.\"", "NEXT WEEKEND.", "red"),
    (17.40, 21.05, "HE WON'T REMEMBER THE FISH.\nHE'LL REMEMBER DAD CAME.", "DAD CAME.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO SHOWS UP.", "SHOWS UP.", "gold"),
]
VO = [(0.2, "Two dads promised: we'll go fishing."), (2.55, "One practices casting every evening."), (4.7, "One says, next weekend."), (7.15, "Day thirty. The line tangled."),
      (9.7, "Day thirty. Summer's almost gone."), (12.1, "Next evening, he casts again."), (15.05, "The other one? Next weekend."),
      (17.6, "He won't remember the fish. He'll remember dad came."), (21.35, "Send this to a dad who shows up.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (ip dolaşır)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .55, 0], [12.2, 4.6, 1, 0]]
CP = 1.4
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE FISHER", "THE PROMISER"], hits=[], sessions=SESSIONS)


def whip(v, seed):  # tilov vıyıltısı
    n = int(.16 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 900, 5000) * np.sin(np.pi * x / .16) ** 2 * v * .35).astype(np.float32)


def reel(dur, v, seed):  # çarx «zzzz» (sürətli klik qatarı)
    n = int(dur * S.SR); x = np.arange(n) / S.SR; out = np.zeros(n, np.float32)
    rate = 38; k = 0
    while k / rate < dur:
        i = int(k / rate * S.SR); m = min(n - i, int(.01 * S.SR))
        out[i:i + m] += (S.bp(noise(m, seed + k), 2500, 8000) * np.exp(-np.arange(m) / S.SR * 400))[:m] * (1 - .5 * k / (rate * dur)); k += 1
    return (out * v).astype(np.float32)


def plop(v, seed):  # suya düşmə
    n = int(.4 * S.SR); x = np.arange(n) / S.SR
    f = 500 * np.exp(-x * 10) + 180
    return ((np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.exp(-x * 14) * .5 + S.bp(noise(n, seed), 400, 3000) * np.exp(-x * 18) * .45) * v).astype(np.float32)


def tangle(v):  # dolaşıq: xışıltı + kəsik
    n = int(.7 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, 31), 1500, 6000) * (np.sin(2 * np.pi * 11 * x) > 0) * np.exp(-x * 4) * .35 + np.sin(2 * np.pi * 150 * x) * np.exp(-x * 6) * .2) * v).astype(np.float32)


R_ = R
def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 0
        while k * CP < dur:
            tc = t0 + k * CP
            if tc + .22 * CP > REVEAL - .2: break
            fx.add(tc + .22 * CP, whip(.9, 200 + i * 30 + k))
            if miss and k >= 1:
                fx.add(tc + .3 * CP, tangle(1)); break
            fx.add(tc + .34 * CP, reel(.28 * CP, .5, 500 + i * 30 + k))
            fx.add(tc + .62 * CP, plop(.9, 700 + i * 30 + k))
            k += 1
        if not miss:
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['C', 'G', 'Am', 'F'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['C', 'G', 'Am', 'F', 'C', 'G', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        mus.add(t0 + .62, S.piano(S.hz('G4'), 1.0, .18))
    for k5 in range(3):
        fx.add(REVEAL + .5 + k5 * 1.8 + .55, plop(.6, 900 + k5))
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
    html = open(os.path.join(HERE, 'm72_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
