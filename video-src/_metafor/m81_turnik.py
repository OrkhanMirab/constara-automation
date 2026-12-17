"""M81 «Turnik» — THE TRAINER vs THE 'NEXT YEAR' (2026-12-18, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki kişi yanğınsöndürmə akademiyasının testindən bir turnikə görə kəsilib (4/5). Biri hər gecə qapı turnikində məşq edir; o biri «maybe next year».
Day 30: əllər buraxır, −5 + SÜKUT: soyuducuda məktub «PULL-UPS 4/5 · FAILED».
Son: yanğın maşını, kaska, məktub «5/5 PASSED». «LAST YEAR HE FAILED BY ONE PULL-UP. THIS YEAR HE CARRIES PEOPLE OUT.»
Yenilik: turnik təkrarları (asılma IK, təkrar nömrəsi, təbaşir buludu, bar cingiltisi) — ailə seriyasından kənar mövzu (12-18 analizi).
İşlətmə: python3 m81_turnik.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO MEN.\nSAME FAILED TEST.", "FAILED TEST.", "gold"),
    (2.35, 4.50, "ONE TRAINS\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"MAYBE NEXT YEAR.\"", "NEXT YEAR.", "red"),
    (7.00, 9.45, "DAY 30.\nHIS HANDS GAVE OUT.", "GAVE OUT.", "red"),
    (9.55, 11.85, "FAILED BY\nONE PULL-UP.", "ONE PULL-UP.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE HANGS ON.", "HANGS ON.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"MAYBE NEXT YEAR.\"", "NEXT YEAR.", "red"),
    (17.40, 21.05, "LAST YEAR HE FAILED BY ONE PULL-UP.\nTHIS YEAR HE CARRIES PEOPLE OUT.", "CARRIES PEOPLE OUT.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO FAILED ONCE.", "FAILED ONCE.", "gold"),
]
VO = [(0.2, "Two men. Same failed test."), (2.55, "One trains every night."), (4.7, "One says, maybe next year."), (7.15, "Day thirty. His hands gave out."),
      (9.7, "Failed by one pull-up."), (12.1, "Next night, he hangs on."), (15.05, "The other one? Maybe next year."),
      (17.6, "Last year he failed by one pull-up. This year he carries people out."), (21.35, "Send this to someone who failed once.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss (4/5-də düşür)]
SESSIONS = [[0.15, 3.6, .1, 1], [3.9, 2.4, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE TRAINER", "THE 'NEXT YEAR'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "WEARS THE HELMET."])

def clank(v, seed):  # turnik barı cingildəyir (çənə üstdə)
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    f = 1250 + 120 * R(seed)
    return ((np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 2.76 * x)) * np.exp(-x * 26) * .09 * v + S.bp(noise(n, seed), 2000, 6000) * np.exp(-x * 90) * .2 * v).astype(np.float32)


def breath(v, seed):  # nəfəs
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 500, 2500) * np.sin(np.pi * x / .35) ** 2 * .22 * v).astype(np.float32)


def thud():
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * 70 * x) * np.exp(-x * 12) * .5 + S.bp(noise(n, 77), 100, 900) * np.exp(-x * 25) * .4).astype(np.float32)

def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 0
        while (k + 1) * CP <= dur + .01 and t0 + k * CP < REVEAL - .3:
            if miss and k >= 4:
                fx.add(t0 + k * CP + .1, breath(1.3, 300 + i)); break
            fx.add(t0 + k * CP + .5 * CP, clank(.7 + .3 * acc, 100 + i * 20 + k)); fx.add(t0 + k * CP + .1, breath(.8, 200 + i * 20 + k)); k += 1
        if miss:
            fx.add(t0 + dur, thud())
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm81_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
