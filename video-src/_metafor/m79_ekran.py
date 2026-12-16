"""M79 «Ekran» — THE LEARNER vs THE 'TOO OLD' (2026-12-17, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki baba, eyni planşet hədiyyəsi. Biri hər gecə video zəngi öyrənir (PIN, düymələr); o biri «I'm too old», planşet qutuda.
Day 30: «LOCKED» + SÜKUT: nəvənin rəsmi «GRANDPA, CAN YOU SEE ME? — Mia, 6».
Son: ilk video zəng, Mia əl yelləyir, baba da. «SHE WAVES EVERY SUNDAY. NOW SOMEONE WAVES BACK.»
Yenilik: planşet UI (toxunma dalğası, PIN nöqtələri, ☎ düyməsi) + ekran-içində-ekran video zəng finalı; soyuq açılış.
İşlətmə: python3 m79_ekran.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO GRANDPAS.\nONE NEW TABLET.", "ONE NEW TABLET.", "gold"),
    (2.35, 4.50, "ONE PRACTICES\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M TOO OLD.\"", "TOO OLD.", "red"),
    (7.00, 9.45, "DAY 30.\nLOCKED OUT. AGAIN.", "LOCKED OUT.", "red"),
    (9.55, 11.85, "DAY 30.\nSHE'S STILL WAITING.", "STILL WAITING.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nHE TRIES AGAIN.", "TRIES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'M TOO OLD.\"", "TOO OLD.", "red"),
    (17.40, 21.05, "SHE WAVES EVERY SUNDAY.\nNOW SOMEONE WAVES BACK.", "WAVES BACK.", "gold"),
    (21.20, 25.80, "SEND THIS TO A\nGRANDPARENT YOU LOVE.", "YOU LOVE.", "gold"),
]
VO = [(0.2, "Two grandpas. One new tablet."), (2.55, "One practices every night."), (4.7, "One says, I'm too old."), (7.15, "Day thirty. Locked out. Again."),
      (9.7, "Day thirty. She's still waiting."), (12.1, "Next night, he tries again."), (15.05, "The other one? I'm too old."),
      (17.6, "She waves every Sunday. Now someone waves back."), (21.35, "Send this to a grandparent you love.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (səhv PIN)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE LEARNER", "THE 'TOO OLD'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "GETS TO SEE HER."])


def tap(v, seed):  # barmaq şüşəyə toxunur
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 5000) * np.exp(-x * 120) * .5 * v + np.sin(2 * np.pi * (1800 + 200 * R(seed)) * x) * np.exp(-x * 60) * .12 * v).astype(np.float32)


def buzz(v):  # səhv PIN
    n = int(.4 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 140 * x)) * .12 * v * np.exp(-x * 4) * (np.sin(2 * np.pi * 12 * x) > 0)).astype(np.float32)


def ring():  # video zəng siqnalı
    n = int(1.0 * S.SR); x = np.arange(n) / S.SR
    return ((np.sin(2 * np.pi * 660 * x) + np.sin(2 * np.pi * 880 * x)) * .12 * (x < .4) + (np.sin(2 * np.pi * 660 * x) + np.sin(2 * np.pi * 880 * x)) * .12 * ((x > .55) & (x < .95))).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 1
        while t0 + k * CP < t0 + dur and t0 + k * CP < REVEAL - .3:
            tt = t0 + k * CP + .35 * CP
            if miss and tt > t0 + 1.2: break
            fx.add(tt, tap(.8 + .3 * acc, 100 + i * 20 + k)); k += 1
        if miss:
            fx.add(t0 + 1.25, buzz(1))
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
    fx.add(REVEAL - 1.15, ring())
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm79_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
