"""M54 «İp atlama» — THE SKIPPER vs THE SAVER (2026-12-04, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Ana 100 dəfə atlaya bilirdi. Bir qız hər səhər ip atlayır (əvvəl TRIP, getdikcə sürətli ritm), bacısı məşq videolarını «saxlayır».
Day 30: SÜKUT + ananın köhnə ipi (MOM · RECORD: 100). Son: «100», ana qapıda əl çalır → «MOM COUNTED EVERY ONE.»
Yenilik: yan görünüşdə tam dairəvi ip fırlanması (motion blur xəyalları), atlayış ipin altdan keçməsinə sinxron, «tsk» foley.
İşlətmə: python3 m54_ipatlama.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "MOM COULD SKIP 100.\nTWO DAUGHTERS.", "100.", "gold"),
    (2.35, 4.50, "ONE SKIPS\nEVERY MORNING.", "EVERY MORNING.", "green"),
    (4.60, 6.85, "ONE SAVES\nWORKOUT VIDEOS.", "SAVES", "red"),
    (7.00, 9.45, "DAY 30.\nTRIPPED. AGAIN.", "TRIPPED.", "red"),
    (9.55, 11.85, "DAY 30.\nVIDEO SAVED.", "SAVED.", "red"),
    (12.00, 14.85, "NEXT MORNING.\nSHE SKIPS AGAIN.", "SKIPS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n200 SAVED. 0 DONE.", "0 DONE.", "red"),
    (17.40, 21.05, "100.\nMOM COUNTED EVERY ONE.", "COUNTED EVERY ONE.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO SAVES WORKOUTS.", "SAVES WORKOUTS.", "gold"),
]
VO = [(0.2, "Mom could skip a hundred. Two daughters."), (2.55, "One skips every morning."), (4.7, "One saves workout videos."), (7.15, "Day thirty. Tripped. Again."),
      (9.7, "Day thirty. Video saved."), (12.1, "Next morning, she skips again."), (15.05, "The other one? Two hundred saved. Zero done."),
      (17.6, "A hundred. Mom counted every one."), (21.35, "Send this to someone who saves workouts.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, atlayış sayı, period, trip]
SESSIONS = [[0.8, 3, 0.62, 1], [3.3, 4, 0.58, 1], [12.25, 11, 0.44, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE SKIPPER", "THE SAVER"], hits=[], sessions=SESSIONS)


def tsk(v, seed):
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 2000, 9000) * np.exp(-x * 90) + np.sin(2 * np.pi * 420 * x) * np.exp(-x * 60) * .4) * v * .55).astype(np.float32)


def land(v, seed):
    n = int(.15 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 95 * x) * np.exp(-x * 40) + S.bp(noise(n, seed), 100, 800) * np.exp(-x * 50) * .5) * v * .5).astype(np.float32)


def swish(P, v, seed):
    n = int(P * .6 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 600, 3000) * np.sin(np.pi * x / (P * .6)) ** 2 * v * .07).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, n, P, trip) in enumerate(SESSIONS):
        for k in range(n):
            tb = t0 + (k + .5) * P  # ip aşağıda
            if tb > REVEAL - .15: break
            if trip and k == n - 1:
                fx.add(tb, tsk(1.0, 900 + i), pan=0); fx.add(tb + .3, land(1.2, 800 + i), pan=0); break
            fx.add(tb - .3 * P, swish(P, 1.0, i * 40 + k), pan=.2); fx.add(tb, tsk(.8, i * 40 + k), pan=.1); fx.add(tb + .24 * P, land(.6, i * 40 + k), pan=-.1)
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
    html = open(os.path.join(HERE, 'm54_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
