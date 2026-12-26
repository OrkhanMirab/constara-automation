"""M100 «Mayallaq» — THE TUMBLER vs THE 'I'LL FILM IT' (2026-12-27, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata. Biri hər axşam həyətdə yan mayallaq (cartwheel) öyrənir, yüz dəfə yıxılır; o biri «I'll film it».
Day 30: çəmənlikdə uzanıb qalır, −5 + SÜKUT: qeyd «Dad, will you do a cartwheel with me at my show? — Zoe, 7» + qızılı ulduz.
Son: məktəb səhnəsində ata və Zoe yan-yana mayallaq aşır, baş əyirlər, konfeti. «SHE DID ONE CARTWHEEL. HE FELL 300 TIMES FOR IT.»
İşlətmə: python3 m100_mayallaq.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
COLD = 1.6  # 12-22: soyuq açılış (uşağın sitatı) — M87-də avg izləməni qaldırdı
TEXTS = [(0.05, 2.25, 'TWO DADS.\nSAME STIFF BACKS.', 'SAME STIFF BACKS.', 'gold'),
    (2.35, 4.5, 'ONE PRACTICES CARTWHEELS\nEVERY EVENING.', 'EVERY EVENING.', 'green'),
    (4.6, 6.85, 'ONE SAYS\n"I\'LL FILM IT."', "I'LL FILM IT.", 'red'),
    (7.0, 9.45, 'DAY 30.\nFLAT ON THE GRASS.', 'FLAT ON THE GRASS.', 'red'),
    (9.55, 11.85, "THEN HE SAW\nZOE'S NOTE.", "ZOE'S NOTE.", 'red'),
    (12.0, 14.85, 'NEXT EVENING.\nHE TRIED AGAIN.', 'TRIED AGAIN.', 'green'),
    (14.95, 17.25, 'THE OTHER?\n"I\'LL FILM IT."', "I'LL FILM IT.", 'red'),
    (17.4, 21.05, 'SHE DID ONE CARTWHEEL.\nHE FELL 300 TIMES FOR IT.', '300 TIMES FOR IT.', 'gold'),
    (21.2, 25.8, 'SEND THIS\nTO YOUR DAD.', 'YOUR DAD.', 'gold')]
VO = [(0.2, 'Two dads. Same stiff backs.'), (2.55, 'One practices cartwheels, every evening.'), (4.7, "One says, I'll film it."), (7.15, 'Day thirty. Flat on the grass.'), (9.7, "Then he saw Zoe's note."), (12.1, 'Next evening, he tried again.'), (15.05, "The other one? I'll film it."), (17.6, 'She did one cartwheel. He fell three hundred times for it.'), (21.35, 'Send this to your dad.')]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss]; keçid 2.0 s (X0→X1), miss = 42%-də yıxılır
SESSIONS = [[0.15, 2.2, .1, 1], [2.5, 4.0, .55, 0], [12.2, 4.0, 1, 0]]
PASS = 1.3
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=['THE TUMBLER', "THE 'I'LL FILM IT'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=['"DAD, WILL YOU DO', 'A CARTWHEEL WITH ME?"'])


def thump(v):  # topa zərbə: qısa, kəskin
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    body = np.sin(2 * np.pi * (140 - 260 * x) * x) * np.exp(-x * 30)
    click = S.bp(noise(n, 3), 1500, 6000) * np.exp(-x * 120)
    return ((body * .55 + click * .25) * v).astype(np.float32)
def swish():  # tor
    n = int(.45 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 7), 2000, 8000) * .06 * np.sin(np.pi * x / .45)).astype(np.float32)
def bellring(v=1.0):
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    return (sum(np.sin(2 * np.pi * f * x) * a for f, a in [(2100, .5), (2650, .35), (4200, .15)]) * np.exp(-x * 5) * .14 * v).astype(np.float32)
def clang():  # dirək
    n = int(.8 * S.SR); x = np.arange(n) / S.SR
    return (sum(np.sin(2 * np.pi * f * x) * a for f, a in [(920, .5), (1480, .3), (2330, .2)]) * np.exp(-x * 7) * .12).astype(np.float32)
def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        if miss:
            fx.add(t0 + .1, S.whoosh(.2, .22))
            fx.add(t0 + .75, thump(.9)); fx.add(t0 + .8, S.boom(.3))
        else:
            np_ = max(1, int(dur // PASS))
            for k in range(np_):
                made = R(k * 7.7 + t0 * 3) < acc or k == np_ - 1
                fx.add(t0 + k * PASS + .25, S.whoosh(.5, .3))
                fx.add(t0 + k * PASS + PASS * (.7 if made else .5), thump(.6 if made else 1.0))
    fx.add(SINK - .2, S.boom(.3)); fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['C', 'G', 'Am', 'F'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
        mus.add(t0 + .55, S.piano(S.hz(['E4', 'G4', 'A4', 'C5'][k3 % 4]), .6, .1))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['F', 'C', 'G', 'Am', 'F', 'G', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
    fx.add(REVEAL + .5, S.whoosh(1.2, .5)); fx.add(REVEAL + 1.5, S.whoosh(1.0, .4))
    fx.add(REVEAL + 2.0, bellring(.5)); fx.add(REVEAL + 2.4, S.shimmer('C', 2.0, .6))
    m = S.apply_reverb(mus.x, S.reverb_ir(2.0), .2)[:N]; f = S.apply_reverb(fx.x, S.reverb_ir(.8, 6000, 5), .1)[:N]
    vo = M33.voice_track(N)
    out = S.mix(vo, m, f, duck_db=8.0)[:N] if vo is not None else (m * .6 + f * .9)[:N]
    if vo is None:
        out = np.tanh(out * 1.1) / np.tanh(1.1); out = out / (np.max(np.abs(out)) + 1e-9) * .9
    fade = int(1.4 * S.SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    if COLD:
        out = coldopen.audio(out, COLD)
    import soundfile as sf
    sf.write(path, out, S.SR)


def run(scr):
    os.makedirs(scr, exist_ok=True)
    html = coldopen.wrap(open(os.path.join(HERE, 'm100_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
