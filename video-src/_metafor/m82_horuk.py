"""M82 «Hörük» — THE BRAIDER vs THE 'WEAR A HAT' (2026-12-18, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata, iki dolaşıq at quyruğu. Biri hər gecə qızına hörük hörməyi öyrənir; o biri «just wear a hat».
Day 30: hörük dağılır, −5 + SÜKUT: güzgüdə qızın qeydi «DADDY, CAN YOU DO IT LIKE MOMMY DID? — Lily, 6».
Son: məktəb şəkli, səliqəli hörük + qırmızı lent. «HIS HANDS WERE TOO BIG FOR BRAIDS. HE LEARNED ANYWAY.»
Yenilik: hörük mexanikası (3 tel çarpazlaşır, barmaqlar, lent; səhv gecə loblar açılıb dağılır).
İşlətmə: python3 m82_horuk.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS.\nTWO TANGLED PONYTAILS.", "TANGLED PONYTAILS.", "gold"),
    (2.35, 4.50, "ONE PRACTICES\nBRAIDS EVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"JUST WEAR A HAT.\"", "WEAR A HAT.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE BRAID FELL APART.", "FELL APART.", "red"),
    (9.55, 11.85, "DAY 30.\nSHE LEFT HIM A NOTE.", "A NOTE.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE TRIES AGAIN.", "TRIES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"JUST WEAR A HAT.\"", "WEAR A HAT.", "red"),
    (17.40, 21.05, "HIS HANDS WERE TOO BIG FOR BRAIDS.\nHE LEARNED ANYWAY.", "LEARNED ANYWAY.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO LEARNED ANYWAY.", "LEARNED ANYWAY.", "gold"),
]
VO = [(0.2, "Two dads. Two tangled ponytails."), (2.55, "One practices braids every night."), (4.7, "One says, just wear a hat."), (7.15, "Day thirty. The braid fell apart."),
      (9.7, "Day thirty. She left him a note."), (12.1, "Next night, he tries again."), (15.05, "The other one? Just wear a hat."),
      (17.6, "His hands were too big for braids. He learned anyway."), (21.35, "Send this to a dad who learned anyway.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss (hörük dağılır)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE BRAIDER", "THE 'WEAR A HAT'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "DOES HER HAIR NOW."])


def swish(v, seed):  # saç telləri sürtünür
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 3000, 9000) * np.sin(np.pi * x / .3) ** 2 * .14 * v).astype(np.float32)


def unravel():  # hörük dağılır — enən glissando
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    f = 900 * np.exp(-x * 1.6)
    return (np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.exp(-x * 2.5) * .12 + S.bp(noise(n, 88), 2000, 8000) * np.exp(-x * 4) * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        n = 8
        for k in range(n):
            tt = t0 + k * dur * .8 / n
            if miss and tt > t0 + 1.4: break
            fx.add(tt, swish(.8 + .3 * acc, 100 + i * 20 + k))
        if miss:
            fx.add(t0 + 1.45, unravel())
        else:
            fx.add(t0 + dur * .86, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur * .86 + .12, S.piano(S.hz('A5'), .9, .18))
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm82_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
