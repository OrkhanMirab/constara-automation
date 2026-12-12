"""M71 «Tikiş» — THE STITCHER vs THE SCROLLER (2026-12-13, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Ana 1989-da toy paltarını öz maşınında tikdi. Qız hər axşam anasının köhnə maşınında tikir (əvvəl tikiş əyri, sap QIRILIR), o biri «I'll just buy one».
Day 30: SÜKUT + ananın toy paltarının etiketi «For my wedding day. — Mom, 1989». Aşağıda sifariş «WRONG SIZE» gəlir.
Son: bağda toy — «MOM SEWED HER WEDDING DRESS. SO DID I.»
Yenilik: lupa (şəkil-içində-şəkil, yuxarıdan baxış) — tikiş xətti əyridən düzə + iynənin ritmik tak-tak səsi.
İşlətmə: python3 m71_tikis.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "MOM SEWED HER OWN\nWEDDING DRESS.", "WEDDING DRESS.", "gold"),
    (2.35, 4.50, "ONE DAUGHTER SEWS\nON HER MACHINE. DAILY.", "DAILY.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'LL JUST BUY ONE.\"", "BUY ONE.", "red"),
    (7.00, 9.45, "DAY 30.\nTHE THREAD SNAPPED.", "SNAPPED.", "red"),
    (9.55, 11.85, "DAY 30.\nTHE ORDER CAME WRONG.", "CAME WRONG.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nSHE SEWS AGAIN.", "SEWS AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'LL ORDER ANOTHER.\"", "ORDER ANOTHER.", "red"),
    (17.40, 21.05, "MOM SEWED HER WEDDING DRESS.\nSO DID I.", "SO DID I.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO MAKES THINGS BY HAND.", "BY HAND.", "gold"),
]
VO = [(0.2, "Mom sewed her own wedding dress."), (2.55, "One daughter sews on her machine. Every day."), (4.7, "One says, I'll just buy one."), (7.15, "Day thirty. The thread snapped."),
      (9.7, "Day thirty. The order came wrong."), (12.1, "Next evening, she sews again."), (15.05, "The other one? I'll order another."),
      (17.6, "Mom sewed her wedding dress. So did I."), (21.35, "Send this to someone who makes things by hand.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, keyfiyyət q (0 əyri .. 1 düz), miss (sap qırılır)]
SESSIONS = [[0.2, 3.3, .05, 1], [3.6, 3.0, .45, 0], [12.2, 4.6, 1, 0]]
SNAP = 1.6
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE STITCHER", "THE SCROLLER"], hits=[], sessions=SESSIONS)


def tick(v, seed):  # iynə «tak»
    n = int(.05 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 1800, 6000) * np.exp(-x * 120) + np.sin(2 * np.pi * 900 * x) * np.exp(-x * 90) * .4) * v).astype(np.float32)


def hum(dur, v):  # motor uğultusu
    n = int(dur * S.SR); x = np.arange(n) / S.SR; env = np.minimum(1, np.minimum(x / .08, (dur - x) / .08))
    return ((np.sin(2 * np.pi * 95 * x) * .5 + np.sin(2 * np.pi * 190 * x) * .25 + S.bp(noise(n, 77), 200, 900) * .4) * env * v).astype(np.float32)


def snap(v):  # sap qırılır: qısa «ping» + cırıltı
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    f = 1800 * np.exp(-x * 6)
    return ((np.sin(2 * np.pi * np.cumsum(f) / S.SR) * np.exp(-x * 9) * .3 + S.bp(noise(n, 5), 3000, 9000) * np.exp(-x * 50) * .5) * v).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, q, miss) in enumerate(SESSIONS):
        end = SNAP if miss else dur
        end = min(end, REVEAL - .2 - t0)
        fx.add(t0, hum(end, .22))
        k = 0
        while k / 7.0 < end:
            fx.add(t0 + k / 7.0, tick(.75 + .15 * (k % 2), 100 + i * 50 + k)); k += 1
        if miss:
            fx.add(t0 + SNAP, snap(1))
        else:
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['F', 'C', 'Am', 'G'] * 4):
        t0 = .1 + k3 * 1.1
        if t0 > REVEAL: break
        if SINK - 1.2 < t0 < SINK + 2.2: continue  # SÜKUT
        mus.add(t0, S.pad(ch, 1.25, cut=480 + 35 * k3, v=.16 + .012 * k3, att=.4))
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['F', 'C', 'Am', 'G', 'F', 'C', 'G']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        mus.add(t0 + .62, S.piano(S.hz('C5'), 1.0, .18))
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
    html = open(os.path.join(HERE, 'm71_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
