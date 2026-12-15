"""M77 «Duet» — THE PRACTICER vs THE 'NO TALENT' (2026-12-16, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Qız (8) iki anadan eyni şeyi istədi: «Play with me, Mom?» — yaz konsertində duet. Biri heç not bilmir, hər gecə məşq edir; o biri «No talent».
Day 30: SÜKUT + konsert proqramı «DUET: LILY (8) & MOM ♥». Son: səhnə, projektor, ana ilə qız yan-yana çalır.
Yenilik: SOYUQ AÇILIŞ (coldopen.py: ilk 1.6 s final kadr + «◀◀ 365 DAYS EARLIER») + yan görünüşdə piano + uçan not qlifləri (səhv = ✗ + dissonans).
İşlətmə: python3 m77_duet.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
import coldopen  # noqa: E402
from m18_alqis import applause  # noqa: E402
from m37_basketbol import R, noise  # noqa: E402

FPS, DUR = 30, 26.0
SINK, REVEAL, END = 7.1, 17.4, 21.2
COLD = 1.6
TEXTS = [
    (0.05, 2.25, "TWO MOMS. ONE ASK:\n\"PLAY WITH ME, MOM?\"", "PLAY WITH ME, MOM?", "gold"),
    (2.35, 4.50, "ONE PRACTICES\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I HAVE NO TALENT.\"", "NO TALENT.", "red"),
    (7.00, 9.45, "DAY 30.\nSHE STILL CAN'T PLAY IT.", "CAN'T PLAY IT.", "red"),
    (9.55, 11.85, "DAY 30.\nTHE RECITAL IS CIRCLED.", "CIRCLED.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nSHE SITS BACK DOWN.", "BACK DOWN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"NO TALENT.\"", "NO TALENT.", "red"),
    (17.40, 21.05, "SHE DIDN'T NEED A PIANIST.\nSHE NEEDED HER MOM UP THERE.", "HER MOM UP THERE.", "gold"),
    (21.20, 25.80, "SEND THIS TO A MOM\nWHO SHOWS UP.", "SHOWS UP.", "gold"),
]
VO = [(0.2, "Two moms. One ask. Play with me, mom?"), (2.55, "One practices every night."), (4.7, "One says, I have no talent."), (7.15, "Day thirty. She still can't play it."),
      (9.7, "Day thirty. The recital is circled."), (12.1, "Next night, she sits back down."), (15.05, "The other one? No talent."),
      (17.6, "She didn't need a pianist. She needed her mom up there."), (21.35, "Send this to a mom who shows up.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (səhv dillər, dayanır)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE PRACTICER", "THE 'NO TALENT'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "GETS THIS."])
MEL = ['C5', 'E5', 'G5', 'E5', 'F5', 'A5', 'G5', 'E5', 'D5', 'F5', 'E5', 'C5']


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 1
        while t0 + k * CP < t0 + dur and t0 + k * CP < REVEAL - .3:
            tt = t0 + k * CP; wrong = (R(k * 3.1) < .7) if miss else (R(k * 3.1) > .4 + .6 * acc)
            if miss and tt > t0 + 2.0: break
            f = S.hz(MEL[(k - 1) % len(MEL)])
            if wrong: fx.add(tt, S.piano(f * 1.06, .5, .45)); fx.add(tt, S.piano(f * .94, .5, .4))
            else: fx.add(tt, S.piano(f, .7, .5))
            k += 1
        if not miss:
            fx.add(t0 + dur, S.piano(S.hz('C6'), .9, .25))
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
    fx.add(REVEAL + .3, applause(DUR - REVEAL - 1.0) * 1.4)
    for k5, nn in enumerate(MEL[:8]):
        fx.add(REVEAL + .2 + k5 * .45, S.piano(S.hz(nn), .8, .25)); fx.add(REVEAL + .2 + k5 * .45, S.piano(S.hz(nn) / 2, .8, .18))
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm77_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
