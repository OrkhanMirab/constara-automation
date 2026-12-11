"""M70 «Balta» — THE CHOPPER vs THE SHIVERER (2026-12-12, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Baba 50 qış ailəni isti saxladı. Bir nəvə onun baltası ilə hər gün odun yarır (əvvəl balta İLİŞİR), o biri «I'll buy a heater».
Day 30: SÜKUT + baltanın sapına oyulmuş yazı «Every log is a warm night for them. — Pa». Aşağıda işıq kəsilir, qızdırıcı sönür.
Son: qarlı axşam, isti pəncərə — «50 WINTERS HE KEPT US WARM. NOW IT'S HIS TURN.»
Yenilik: balta qövsü (qaldır → kəskin endir) + kəskin CHOP səsi + odun iki yarıya ayrılıb uçur, yonqar, böyüyən yığın, qar.
İşlətmə: python3 m70_balta.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "GRANDPA LEFT HIS AXE.\nAND A COLD CABIN.", "HIS AXE.", "gold"),
    (2.35, 4.50, "ONE GRANDSON SPLITS WOOD\nEVERY DAY.", "EVERY DAY.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'LL BUY A HEATER.\"", "BUY A HEATER.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE AXE GOT STUCK.", "GOT STUCK.", "red"),
    (9.55, 11.85, "DAY 30.\nTHE POWER WENT OUT.", "POWER WENT OUT.", "red"),
    (12.00, 14.85, "NEXT MORNING.\nHE SWINGS AGAIN.", "SWINGS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"IT'S TOO COLD OUT.\"", "TOO COLD OUT.", "red"),
    (17.40, 21.05, "50 WINTERS HE KEPT US WARM.\nNOW IT'S HIS TURN.", "HIS TURN.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO KEEPS THE FIRE GOING.", "THE FIRE GOING.", "gold"),
]
VO = [(0.2, "Grandpa left his axe. And a cold cabin."), (2.55, "One grandson splits wood every day."), (4.7, "One says, I'll buy a heater."), (7.15, "Day thirty. The axe got stuck."),
      (9.7, "Day thirty. The power went out."), (12.1, "Next morning, he swings again."), (15.05, "The other one? It's too cold out."),
      (17.6, "Fifty winters, Grandpa kept us warm. Now it's his turn."), (21.35, "Send this to someone who keeps the fire going.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, sürət (vahid/s), miss]
SESSIONS = [[0.2, 3.3, 1, 1], [3.6, 3.0, 1, 0], [12.2, 4.6, 1, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE CHOPPER", "THE SHIVERER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def chop(v, seed):  # kəskin CHOP: taxta zərbəsi + çatlama
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    hit = S.bp(noise(n, seed), 150, 1800) * np.exp(-x * 40) + np.sin(2 * np.pi * 110 * x) * np.exp(-x * 30) * .6
    crack = S.bp(noise(n, seed + 5), 2500, 9000) * np.exp(-np.maximum(0, x - .02) * 60) * (x > .02)
    return ((hit * .7 + crack * .35) * v).astype(np.float32)


def whoosh_s(v, seed):  # endirmə vıyıltısı
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 800, 4000) * np.sin(np.pi * x / .12) ** 2 * v * .25).astype(np.float32)


def buzz(v):  # ilişmə: metal «tunk» + titrəyiş
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * 180 * x) * np.exp(-x * 5) * (1 + .5 * np.sin(2 * np.pi * 14 * x)) * v * .16 + S.bp(noise(n, 9), 100, 900) * np.exp(-x * 12) * v * .3).astype(np.float32)


SW = .62
def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, sp, miss) in enumerate(SESSIONS):
        nsw = int(dur / SW + .999)
        for k in range(nsw):
            th = t0 + k * SW + .55 * SW + .14 * SW * .5
            if th > t0 + dur or th > REVEAL - .2: break
            if miss and k >= 3: break
            fx.add(th - .07, whoosh_s(.8, 300 + i * 40 + k))
            fx.add(th, chop(.9 if not miss else .6, 100 + i * 40 + k))
        if miss:
            fx.add(t0 + 2 * SW + .62 * SW, buzz(1))
        else:
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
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
    html = open(os.path.join(HERE, 'm70_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
