"""M78 «Bilet» — THE SAVER vs THE 'NEXT MONTH' (2026-12-16, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki oğul 10 ildir anasını görməyib. Biri hər gecə «MAMA ✈» bankasına $5 atır (əvvəl götürüb yemək sifariş edir); o biri «Next month».
Day 30: kirayə bankanı boşaldır + SÜKUT: soyuducudakı polaroid «MAMA — 2015» və sarı not «Don't worry about me ♥ Mama».
Son: ARRIVALS — ana ilə qucaqlaşma. «TICKETS GET CHEAPER. MOMS DON'T GET YOUNGER.»
Yenilik: SOYUQ AÇILIŞ (coldopen.py) + qövslə düşən sikkə + dolan şüşə banka + hava limanı finalı.
İşlətmə: python3 m78_bilet.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
import coldopen  # noqa: E402
from m18_alqis import murmur  # noqa: E402
from m37_basketbol import R, noise  # noqa: E402

FPS, DUR = 30, 26.0
SINK, REVEAL, END = 7.1, 17.4, 21.2
COLD = 1.6
TEXTS = [
    (0.05, 2.25, "TWO SONS.\nTEN YEARS FROM HOME.", "TEN YEARS", "gold"),
    (2.35, 4.50, "ONE SAVES $5\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"NEXT MONTH.\"", "NEXT MONTH.", "red"),
    (7.00, 9.45, "DAY 30.\nRENT TOOK IT ALL.", "TOOK IT ALL.", "red"),
    (9.55, 11.85, "DAY 30.\nSHE'S STILL WAITING.", "STILL WAITING.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE STARTS OVER.", "STARTS OVER.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"NEXT MONTH.\"", "NEXT MONTH.", "red"),
    (17.40, 21.05, "TICKETS GET CHEAPER.\nMOMS DON'T GET YOUNGER.", "DON'T GET YOUNGER.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nFAR FROM HOME.", "FAR FROM HOME.", "gold"),
]
VO = [(0.2, "Two sons. Ten years from home."), (2.55, "One saves five dollars every night."), (4.7, "One says, next month."), (7.15, "Day thirty. Rent took it all."),
      (9.7, "Day thirty. She's still waiting."), (12.1, "Next night, he starts over."), (15.05, "The other one? Next month."),
      (17.6, "Tickets get cheaper. Moms don't get younger."), (21.35, "Send this to someone far from home.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (pulu götürüb yemək sifariş edir)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE SAVER", "THE 'NEXT MONTH'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "MAKES IT HOME."])


def clink(v, seed):  # sikkə şüşəyə düşür
    n = int(.3 * S.SR); x = np.arange(n) / S.SR; f = 3100 + 600 * R(seed)
    return ((np.sin(2 * np.pi * f * x) * .6 + np.sin(2 * np.pi * f * 1.48 * x) * .4) * np.exp(-x * 28) * .35 * v + S.bp(noise(n, seed), 3000, 8000) * np.exp(-x * 90) * .3 * v).astype(np.float32)


def rustle(v):  # əskinas çıxır
    n = int(.6 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 77), 2000, 7000) * np.sin(np.pi * x / .6) * .25 * v).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 1
        while t0 + k * CP < t0 + dur and t0 + k * CP < REVEAL - .3:
            tt = t0 + k * CP + .35 * CP
            if miss and tt > t0 + 1.3: break
            fx.add(tt, clink(.8 + .3 * acc, 100 + i * 20 + k)); k += 1
        if miss:
            fx.add(t0 + 1.35, rustle(1))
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
    fx.add(REVEAL + .2, murmur(DUR - REVEAL - 1.0) * 1.6)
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm78_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
