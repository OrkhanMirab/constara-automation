"""M86 «Sehr» — THE MAGICIAN vs THE 'NOT FUNNY' (2026-12-20, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata, oğulları xəstəxanadadır. Biri hər gecə mətbəx masasında sikkə fokusunu öyrənir; o biri «I'm not a funny guy».
Day 30: sikkə yerə yuvarlanır, −5 + SÜKUT: oğlunun rəsmi «MY DAD DOESN'T SMILE ANYMORE. — Max, 7» + xəstəxana qolbağı.
Son: palata, ata sikkəni oğlunun qulağından çıxarır, oğul gülür. «HE COULDN'T MAKE HIM BETTER. HE COULD MAKE HIM LAUGH.»
Yenilik: sikkə fokusu fizikası (əldən ələ qövs, parıltı ilə yox olma / masaya düşüb yerə yuvarlanma); gecə mətbəxi + gündüz palata kontrastı.
İşlətmə: python3 m86_sehr.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS.\nTHEIR SONS ARE IN THE HOSPITAL.", "IN THE HOSPITAL.", "gold"),
    (2.35, 4.50, "ONE PRACTICES A MAGIC TRICK\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M NOT A FUNNY GUY.\"", "NOT A FUNNY GUY.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE COIN FELL AGAIN.", "FELL AGAIN.", "red"),
    (9.55, 11.85, "THEN HE SAW\nHIS SON'S DRAWING.", "HIS SON'S DRAWING.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE PICKS UP THE COIN.", "PICKS UP THE COIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'M NOT A FUNNY GUY.\"", "NOT A FUNNY GUY.", "red"),
    (17.40, 21.05, "HE COULDN'T MAKE HIM BETTER.\nHE COULD MAKE HIM LAUGH.", "MAKE HIM LAUGH.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO KEEPS HIM SMILING.", "KEEPS HIM SMILING.", "gold"),
]
VO = [(0.2, "Two dads. Their sons are in the hospital."), (2.55, "One practices a magic trick every night."), (4.7, "One says, I'm not a funny guy."), (7.15, "Day thirty. The coin fell again."),
      (9.7, "Then he saw his son's drawing."), (12.1, "Next night, he picks up the coin."), (15.05, "The other one? I'm not a funny guy."),
      (17.6, "He couldn't make him better. He could make him laugh."), (21.35, "Send this to a dad who keeps him smiling.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss]; keçidlər dt .4 + k*1.0 (miss 1, orta 2, tam 3)
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 2.6, .5, 0], [12.2, 3.8, 1, 0]]
PASS = 1.0
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE MAGICIAN", "THE 'NOT FUNNY'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=['"MY DAD DOESN\'T', 'SMILE ANYMORE."'])


def chime(v):
    out = np.zeros(int(.9 * S.SR), np.float32)
    for k, f in enumerate([1568, 2093, 2637]):
        n = int(.9 * S.SR); x = np.arange(n) / S.SR; d = int(k * .05 * S.SR)
        out[d:] += (np.sin(2 * np.pi * f * x) * np.exp(-x * 6) * .05 * v)[:n - d].astype(np.float32)
    return out


def clink(seed):
    n = int(.3 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 3100 * x) + .6 * np.sin(2 * np.pi * 4700 * x)) * np.exp(-x * 25) * .08).astype(np.float32)


def roll(dur):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 77), 2000, 7000) * .04 * (1 + np.sin(2 * np.pi * 14 * x)) * np.linspace(1, 0, n)).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        npass = 1 if miss else 3 if acc > .9 else 2
        for k in range(npass):
            tp = t0 + .4 + k * PASS
            if miss:
                fx.add(tp + .35 + .65 * .35, clink(1)); fx.add(tp + .35 + .65 * .6, roll(.6))
            else:
                fx.add(tp + .6, chime(.9 + .3 * (k == npass - 1)))
    fx.add(SINK - .3, clink(2)); fx.add(SINK - .1, roll(.8))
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
    for k5, nt in enumerate(['G5', 'E5', 'C5', 'E5', 'D5', 'C5']): fx.add(REVEAL + .4 + k5 * .55, S.piano(S.hz(nt), 1.0, .22))  # laylay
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm86_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
