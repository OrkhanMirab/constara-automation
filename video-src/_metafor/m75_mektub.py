"""M75 «Məktublar» — THE LEARNER vs THE 'TOO OLD' (2026-12-15, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki nənə heç vaxt oxumağı öyrənməyib. Biri hər gecə lampa altında əlifba kitabı ilə hecalayır (əvvəl B/D-də ilişir), o biri «I'm too old».
Day 30: SÜKUT + lentlə bağlı köhnə məktublar «To my Rose — 1968». Aşağıda: «LETTERS UNREAD: 52».
Son: səhər o, ilk məktubu oxuyur, sözlər bir-bir yanır — «HE WROTE THEM 50 YEARS AGO. SHE READ THEM TODAY.»
Yenilik: hərf plitələri (deşifrə zolağı, hər hərf yaşıl yanır + zəng) + yuxarı paneldə yavaş push-in kamera.
İşlətmə: python3 m75_mektub.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO GRANDMAS NEVER\nLEARNED TO READ.", "READ.", "gold"),
    (2.35, 4.50, "ONE PRACTICES\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M TOO OLD.\"", "TOO OLD.", "red"),
    (7.00, 9.45, "DAY 30.\nSHE'S STILL STUCK.", "STILL STUCK.", "red"),
    (9.55, 11.85, "52 LETTERS.\nNEVER OPENED.", "NEVER OPENED.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nSHE OPENS THE BOOK AGAIN.", "AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'M TOO OLD.\"", "TOO OLD.", "red"),
    (17.40, 21.05, "HE WROTE THEM 50 YEARS AGO.\nSHE READ THEM TODAY.", "TODAY.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO SAYS \"TOO OLD.\"", "TOO OLD.", "gold"),
]
VO = [(0.2, "Two grandmas never learned to read."), (2.55, "One practices every night."), (4.7, "One says, I'm too old."), (7.15, "Day thirty. She's still stuck."),
      (9.7, "Fifty two letters. Never opened."), (12.1, "Next night, she opens the book again."), (15.05, "The other one? I'm too old."),
      (17.6, "He wrote them fifty years ago. She read them today."), (21.35, "Send this to someone who says too old.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (B/D-də ilişir)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .5
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE LEARNER", "THE 'TOO OLD'"], hits=[], sessions=SESSIONS)
WORDS = ['CAT', 'HOME', 'ROSE']


def tick(v, f):  # plitə yanır: yumşaq zəng
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * f * x) + .3 * np.sin(2 * np.pi * 2 * f * x)) * np.exp(-x * 9) * .22 * v).astype(np.float32)


def pencil(dur, v, seed):  # karandaş cızıltısı
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 2000, 7000) * (.4 + .6 * (np.sin(2 * np.pi * 3 * x) > 0)) * np.minimum(1, x / .1) * np.minimum(1, (dur - x) / .1) * .12 * v).astype(np.float32)


def page(v):  # vərəq çevrilir
    n = int(.45 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 77), 900, 6000) * np.sin(np.pi * x / .45) ** 2 * .45 * v).astype(np.float32)


def buzz(v):  # ilişmə (səhv)
    n = int(.4 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * np.exp(-x * 6) * .08 * v).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    notes = ['C6', 'E6', 'G6', 'C7']
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        word = 'BED' if miss else WORDS[min(2, round(acc * 2))]
        fx.add(t0, pencil(min(dur, REVEAL - .3 - t0), .8, 80 + i))
        if miss:
            fx.add(t0 + CP, tick(1, S.hz('C6'))); fx.add(t0 + 2 * CP, buzz(1))
        else:
            for k in range(1, len(word) + 1):
                if t0 + k * CP < t0 + dur: fx.add(t0 + k * CP, tick(1, S.hz(notes[k - 1])))
            fx.add(t0 + dur, page(1)); fx.add(t0 + dur + .1, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .22, S.piano(S.hz('A5'), .9, .18))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    for k3, ch in enumerate(['Am', 'F', 'C', 'G'] * 4):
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
    fx.add(REVEAL + .3, page(1.2))
    for k in range(10): fx.add(REVEAL + .8 + k * .3, tick(.6, S.hz(['C6', 'E6', 'G6', 'E6', 'C6'][k % 5])))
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
    html = open(os.path.join(HERE, 'm75_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
