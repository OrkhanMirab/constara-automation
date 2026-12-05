"""M57 «Park» — THE DRIVER vs THE PASSENGER (2026-12-06, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki bacı, ikisi də 17. Biri hər axşam atanın köhnə maşını ilə konuslar arasında park məşqi edir (əvvəl CONE DOWN), o biri «Dad will drive me».
Day 30: SÜKUT + açarlar («DRIVE SAFE, KIDDO. — DAD»). Son: 3 AM, gecə yolu, ata arxa oturacaqda → EMERGENCY. «SHE DROVE. HE MADE IT.»
Yenilik: böyük hərəkətli obyekt (maşın: irəli/geri, təkərlər, geri işığı), finalda fənər parallaksı + fara şüası.
İşlətmə: python3 m57_park.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO SISTERS.\nBOTH JUST TURNED 17.", "17.", "gold"),
    (2.35, 4.50, "ONE PRACTICES PARKING\nEVERY EVENING.", "EVERY EVENING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"DAD WILL DRIVE ME.\"", "DAD WILL DRIVE ME.", "red"),
    (7.00, 9.45, "DAY 30.\nCONE DOWN. AGAIN.", "CONE DOWN.", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL GETTING RIDES.", "GETTING RIDES.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nSHE PARKS AGAIN.", "PARKS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"DAD'S ALWAYS AROUND.\"", "ALWAYS AROUND.", "red"),
    (17.40, 21.05, "3 AM. DAD'S CHEST PAIN.\nSHE DROVE. HE MADE IT.", "HE MADE IT.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO STILL NEEDS A RIDE.", "NEEDS A RIDE.", "gold"),
]
VO = [(0.2, "Two sisters. Both just turned seventeen."), (2.55, "One practices parking every evening."), (4.7, "One says, Dad will drive me."), (7.15, "Day thirty. Cone down. Again."),
      (9.7, "Day thirty. Still getting rides."), (12.1, "Next evening, she parks again."), (15.05, "The other one? Dad's always around."),
      (17.6, "Three A M. Dad's chest pain. She drove. He made it."), (21.35, "Send this to someone who still needs a ride.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# manevr: [t0, müddət, miss]
SESSIONS = [[0.5, 3.0, 1], [3.6, 3.2, 0], [12.15, 2.5, 0], [14.7, 2.45, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE DRIVER", "THE PASSENGER"], hits=[], sessions=SESSIONS)


def engine(t0, dur, v, seed, f0=55):
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    env = np.minimum(1, x / .15) * np.minimum(1, (dur - x) / .2)
    return ((np.sin(2 * np.pi * f0 * x + 2 * np.sin(2 * np.pi * 7 * x)) * .6 + S.bp(noise(n, seed), 60, 400) * .8) * env * v * .25).astype(np.float32)


def beep(v):
    n = int(.14 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * 1250 * x) * np.minimum(1, x / .005) * np.exp(-x * 8) * v * .12).astype(np.float32)


def knock(v, seed):
    n = int(.4 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 300, 2500) * np.exp(-x * 18) + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 25)) * v * .5).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, D, miss) in enumerate(SESSIONS):
        fx.add(t0, engine(t0, D * .92, .9, 70 + i))
        tr = t0 + D * .45
        k = 0
        while tr + k * .42 < t0 + D * .8:
            fx.add(tr + k * .42, beep(1)); k += 1
        if miss:
            fx.add(t0 + D * (.45 + .35 * .78), knock(1.3, 90 + i), pan=-.3)
        else:
            fx.add(t0 + D * .8, S.piano(S.hz('E5'), .8, .22)); fx.add(t0 + D * .8 + .1, S.piano(S.hz('A5'), .9, .2))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    fx.add(REVEAL, engine(REVEAL, 2.8, 1.1, 77, 62))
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
    html = open(os.path.join(HERE, 'm57_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
