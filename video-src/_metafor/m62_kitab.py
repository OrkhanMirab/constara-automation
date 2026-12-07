"""M62 «Kitab» — THE READER vs THE FAKER (2026-12-08, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata oxumağı heç öyrənməyib. Biri hər gecə uşaq kitabından 1 səhifə oxuyur (söz-söz marker; əvvəl STUCK on THROUGH), o biri «I'll make up stories».
Day 30: SÜKUT + kitabxana kitabı + qızın qeydi «READ ME THIS ONE, DADDY ♥». Son: yataq vaxtı — «EVERY. SINGLE. WORD.»
Yenilik: böyük açıq kitab, söz-söz sarı marker, səhifə çevrilməsi.
İşlətmə: python3 m62_kitab.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS.\nNEITHER LEARNED TO READ.", "NEITHER LEARNED TO READ.", "gold"),
    (2.35, 4.50, "ONE PRACTICES\nONE PAGE A NIGHT.", "ONE PAGE A NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'LL MAKE UP STORIES.\"", "MAKE UP STORIES.", "red"),
    (7.00, 9.45, "DAY 30.\nSTUCK ON ONE WORD. AGAIN.", "STUCK", "red"),
    (9.55, 11.85, "DAY 30.\nSTILL FAKING IT.", "FAKING IT.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nONE MORE PAGE.", "ONE MORE PAGE.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"SHE WON'T NOTICE.\"", "WON'T NOTICE.", "red"),
    (17.40, 21.05, "BEDTIME. HE READ IT TO HER.\nEVERY. SINGLE. WORD.", "EVERY. SINGLE. WORD.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO'S \"TOO OLD TO LEARN.\"", "TOO OLD TO LEARN.", "gold"),
]
VO = [(0.2, "Two dads. Neither learned to read."), (2.55, "One practices one page a night."), (4.7, "One says, I'll make up stories."), (7.15, "Day thirty. Stuck on one word. Again."),
      (9.7, "Day thirty. Still faking it."), (12.1, "Next night. One more page."), (15.05, "The other one? She won't notice."),
      (17.6, "Bedtime. He read it to her. Every. Single. Word."), (21.35, "Send this to someone who's too old to learn.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, kart sayı, period, miss]
SESSIONS = [[0.6, 6, .36, 1], [3.6, 8, .34, 0], [12.2, 8, .3, 0], [15.0, 8, .26, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE READER", "THE FAKER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def buzz(v):
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * np.exp(-x * 6) * v * .06).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, n, P, miss) in enumerate(SESSIONS):
        for k in range(n):
            tf = t0 + k * P + .3 * P
            if tf > REVEAL - .2: break
            fx.add(tf, flick(1, i * 30 + k), pan=.2)
            if miss and k == n - 1:
                fx.add(t0 + k * P + .55 * P, buzz(1))
            else:
                fx.add(t0 + k * P + .55 * P, S.piano(S.hz(['C5', 'E5', 'G5', 'A5', 'D5'][k % 5]), .7, .2))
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
    html = open(os.path.join(HERE, 'm62_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
