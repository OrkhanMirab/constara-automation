"""M74 «Uçurtma» — THE MAKER vs THE PROMISER (2026-12-14, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata qızına «külək olanda uçurtma uçuracağıq» dedi. Biri hər axşam təpədə öz uçurtmasını sınayır (əvvəl yerə çırpılır), o biri «Next windy day».
Day 30: SÜKUT + uçurtmaya yapışdırılmış not «WINDY DAY = KITE DAY!! — LILY, 7». Aşağıda: «WINDY DAYS MISSED».
Son: günorta təpədə ipi qız tutur, uçurtma 120 FT-də — «THE WIND COMES BACK EVERY SPRING. SHE'S ONLY SEVEN ONCE.»
Yenilik: uçurtma fizikası (dalğalanan fiyonklu quyruq, sallanan ip, külək xətləri) + hündürlük ölçəni (FT); külək + çırpınma səsi.
İşlətmə: python3 m74_ucurtma.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS PROMISED:\n\"WE'LL FLY A KITE.\"", "FLY A KITE.", "gold"),
    (2.35, 4.50, "ONE BUILDS AND TESTS IT\nEVERY EVENING.", "EVERY EVENING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"NEXT WINDY DAY.\"", "NEXT WINDY DAY.", "red"),
    (7.00, 9.45, "DAY 30.\nIT CRASHED AGAIN.", "CRASHED AGAIN.", "red"),
    (9.55, 11.85, "DAY 30.\nSPRING IS ENDING.", "ENDING.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nHE TRIES AGAIN.", "TRIES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"NEXT WINDY DAY.\"", "NEXT WINDY DAY.", "red"),
    (17.40, 21.05, "THE WIND COMES BACK EVERY SPRING.\nSHE'S ONLY SEVEN ONCE.", "SEVEN ONCE.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO SHOWS UP.", "SHOWS UP.", "gold"),
]
VO = [(0.2, "Two dads promised: we'll fly a kite."), (2.55, "One builds and tests it every evening."), (4.7, "One says, next windy day."), (7.15, "Day thirty. It crashed again."),
      (9.7, "Day thirty. Spring is ending."), (12.1, "Next evening, he tries again."), (15.05, "The other one? Next windy day."),
      (17.6, "The wind comes back every spring. She's only seven once."), (21.35, "Send this to a dad who shows up.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (yerə çırpılır)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE MAKER", "THE PROMISER"], hits=[], sessions=SESSIONS)


def wind(dur, v, seed):  # külək (yavaş dalğalanan küy)
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    env = (.6 + .4 * np.sin(2 * np.pi * .35 * x + seed)) * np.minimum(1, x / .5) * np.minimum(1, (dur - x) / .5)
    return (S.bp(noise(n, seed), 250, 1400) * env * v).astype(np.float32)


def flutter(dur, v, seed):  # uçurtma çırpınması
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 600, 3000) * (.5 + .5 * np.sin(2 * np.pi * 14 * x)) ** 3 * np.minimum(1, x / .3) * np.minimum(1, (dur - x) / .3) * v).astype(np.float32)


def crash(v):  # yerə çırpılma
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 80 * x) * np.exp(-x * 12) * .6 + S.bp(noise(n, 51), 500, 4000) * np.exp(-x * 14) * .5) * v).astype(np.float32)


def dive(v):  # burulub düşmə (enən vıyıltı)
    n = int(.8 * S.SR); x = np.arange(n) / S.SR; f = 900 * np.exp(-x * 2.5) + 200
    return (np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.sin(np.pi * x / .8) * .18 * v + S.bp(noise(n, 52), 700, 3000) * np.sin(np.pi * x / .8) * .3 * v).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    fx.add(0, wind(SINK - .3, .35, 1)); fx.add(SINK + 2.3, wind(REVEAL - SINK - 2.4, .35, 2)); fx.add(REVEAL, wind(DUR - REVEAL, .3, 3))
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        if miss:
            fx.add(t0, flutter(1.0, .5, 60)); fx.add(t0 + 1.0, dive(1)); fx.add(t0 + 1.8, crash(1))
        else:
            fx.add(t0, flutter(min(dur, REVEAL - .3 - t0), .45 + .2 * acc, 70 + i))
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['F', 'C', 'G', 'Am'] * 4):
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
    fx.add(REVEAL + .2, flutter(DUR - REVEAL - 1.5, .5, 90))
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
    html = open(os.path.join(HERE, 'm74_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
