"""M76 «Ağac evi» — THE BUILDER vs THE 'THIS WEEKEND' (2026-12-15, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata qızına ağac evi söz verdi. Biri hər axşam mismar vurur (əvvəl barmağına vurur, taxta düşür), ev ağacda taxta-taxta böyüyür; o biri «This weekend».
Day 30: SÜKUT + gövdəyə mismarlanmış qızın rəsmi «OUR TREEHOUSE ♥ — MIA, 6». Aşağıda: «PLANKS IN GARAGE: 120».
Son: qız pəncərədən əl edir — «SHE WON'T REMEMBER THE HOUSE. SHE'LL REMEMBER WHO BUILT IT.»
Yenilik: çəkic zərbəsi (qövs, qığılcım, kəskin BANG ritmi) + mərhələ-mərhələ böyüyən tikili + push-in kamera.
İşlətmə: python3 m76_agacevi.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS PROMISED\nA TREEHOUSE.", "TREEHOUSE.", "gold"),
    (2.35, 4.50, "ONE BUILDS A LITTLE\nEVERY EVENING.", "EVERY EVENING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"THIS WEEKEND.\"", "THIS WEEKEND.", "red"),
    (7.00, 9.45, "DAY 30.\nIT FELL APART.", "FELL APART.", "red"),
    (9.55, 11.85, "DAY 30.\nSUMMER IS HALF GONE.", "HALF GONE.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nHE PICKS UP THE HAMMER.", "THE HAMMER.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"THIS WEEKEND.\"", "THIS WEEKEND.", "red"),
    (17.40, 21.05, "SHE WON'T REMEMBER THE HOUSE.\nSHE'LL REMEMBER WHO BUILT IT.", "WHO BUILT IT.", "gold"),
    (21.20, 25.80, "TAG THE DAD WHO\nBUILT YOUR CHILDHOOD.", "YOUR CHILDHOOD.", "gold"),
]
VO = [(0.2, "Two dads promised a treehouse."), (2.55, "One builds a little every evening."), (4.7, "One says, this weekend."), (7.15, "Day thirty. It fell apart."),
      (9.7, "Day thirty. Summer is half gone."), (12.1, "Next evening, he picks up the hammer."), (15.05, "The other one? This weekend."),
      (17.6, "She won't remember the house. She'll remember who built it."), (21.35, "Tag the dad who built your childhood.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (barmağa vurur, taxta düşür)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE BUILDER", "THE 'THIS WEEKEND'"], hits=[], sessions=SESSIONS)


def bang(v, seed):  # çəkic zərbəsi: kəskin metal + taxta
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 1500, 7000) * np.exp(-x * 60) * .9 + np.sin(2 * np.pi * 1900 * x) * np.exp(-x * 25) * .25 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30) * .5) * v).astype(np.float32)


def thud(v):  # taxta yerə düşür
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 95 * x) * np.exp(-x * 14) * .7 + S.bp(noise(n, 61), 300, 2500) * np.exp(-x * 18) * .5) * v).astype(np.float32)


def birds(dur, v):  # quşlar (final)
    n = int(dur * S.SR); out = np.zeros(n, np.float32)
    for k in range(int(dur * 1.5)):
        t0 = int((k / 1.5 + .3 * R(k)) * S.SR); m = int(.12 * S.SR)
        if t0 + m >= n: break
        x = np.arange(m) / S.SR; f = 3200 + 900 * np.sin(2 * np.pi * 18 * x)
        out[t0:t0 + m] += (np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.sin(np.pi * x / .12) * .07 * v).astype(np.float32)
    return out


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 1
        while t0 + k * CP < t0 + dur and t0 + k * CP < REVEAL - .3:
            tt = t0 + k * CP
            if miss and tt > t0 + 1.2: break
            fx.add(tt, bang(.9 + .2 * acc, 100 + i * 20 + k)); k += 1
        if miss:
            fx.add(t0 + 1.15, thud(.7)); fx.add(t0 + 1.8, thud(1))
        else:
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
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
    fx.add(REVEAL + .2, birds(DUR - REVEAL - 1.5, 1))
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
    html = open(os.path.join(HERE, 'm76_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
