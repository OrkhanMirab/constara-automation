"""M65 «Velosiped» — THE FIXER vs THE BUYER (2026-12-10, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Babanın köhnə velosipedi qarajda paslanıb. Bir ata hər gecə təmir edir (pedal, sürətlə dönən təkər; əvvəl CHAIN SNAPPED), o biri «We'll buy a new one».
Day 30: SÜKUT + çərçivədəki köhnə foto «Me & Dad · 1989». Son: oğlu sürür, ata yəhəri tutub qaçır və buraxır — «HE LET GO. LIKE GRANDPA DID.»
Yenilik: ilk saniyədən sürətli fırlanan spisalı təkər + çərçivənin pasdan qırmızıya irəliləyişi.
İşlətmə: python3 m65_velosiped.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "GRANDPA'S OLD BIKE.\nRUSTING IN THE GARAGE.", "RUSTING IN THE GARAGE.", "gold"),
    (2.35, 4.50, "ONE DAD FIXES IT\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"WE'LL BUY A NEW ONE.\"", "BUY A NEW ONE.", "red"),
    (7.00, 9.45, "DAY 30.\nCHAIN SNAPPED. AGAIN.", "CHAIN SNAPPED.", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL NOT RIDEABLE.", "NOT RIDEABLE.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE FIXES AGAIN.", "FIXES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"IT'S JUST AN OLD BIKE.\"", "JUST AN OLD BIKE.", "red"),
    (17.40, 21.05, "SAME BIKE. SAME HAND ON THE SEAT.\nTHEN HE LET GO.", "THEN HE LET GO.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO STILL HOLDS THE SEAT.", "HOLDS THE SEAT.", "gold"),
]
VO = [(0.2, "Grandpa's old bike. Rusting in the garage."), (2.55, "One dad fixes it every night."), (4.7, "One says, we'll buy a new one."), (7.15, "Day thirty. Chain snapped. Again."),
      (9.7, "Day thirty. Still not rideable."), (12.1, "Next night, he fixes it again."), (15.05, "The other one? It's just an old bike."),
      (17.6, "Same bike. Same hand on the seat. Then he let go."), (21.35, "Send this to a dad who still holds the seat.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, sürət (vahid/s), miss]
SESSIONS = [[0.2, 3.3, 1.6, 1], [3.6, 3.0, 1.7, 0], [12.2, 4.6, 2.0, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE FIXER", "THE BUYER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def whirr(d, v, seed):  # freewheel tıqqıltısı + təkər vıyıltısı
    n = int(d * S.SR); x = np.arange(n) / S.SR
    env = np.minimum(1, x / .1) * np.minimum(1, (d - x) / .1)
    tick = (np.sin(2 * np.pi * 26 * x) > .92).astype(np.float32)
    return (tick * S.bp(noise(n, seed), 2500, 8000) * env * v * .5 + S.bp(noise(n, seed + 9), 300, 1200) * env * v * .06).astype(np.float32)


def buzz(v):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * np.exp(-x * 6) * v * .06).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, sp, miss) in enumerate(SESSIONS):
        run = dur * .7 if miss else dur
        fx.add(t0, whirr(min(run, REVEAL - t0 - .2), .9, 60 + i))
        if miss:
            fx.add(t0 + run, buzz(1))
        else:
            fx.add(t0 + run, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + run + .12, S.piano(S.hz('A5'), .9, .18))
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
    html = open(os.path.join(HERE, 'm65_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
