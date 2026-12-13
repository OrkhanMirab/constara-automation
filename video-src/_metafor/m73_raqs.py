"""M73 «Rəqs» — THE DANCER vs THE SITTER (2026-12-14, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ana oğluna «toyunda rəqs edəcəm» dedi. Biri hər axşam mətbəxdə süpürgə ilə rəqs məşq edir (əvvəl büdrəyir), o biri «I can't dance».
Day 30: SÜKUT + soyuducuda dəvətnamə «8:00 PM — MOTHER & SON DANCE» + not «Mom, save me this one». Aşağıda: «WEDDING: TOMORROW».
Son: işıq girlyandı altında ana–oğul rəqsi — «HE LEARNED TO WALK HOLDING HER HANDS. SHE LEARNED TO DANCE HOLDING HIS.»
Yenilik: döşəmədə rəqs sxemi (2 ayaq izi, ritmə düşəndə yaşıl yanır) + «1·2·3» ritm sayğacı; vals musiqisi 3/4.
İşlətmə: python3 m73_raqs.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO MOMS PROMISED:\n\"I'LL DANCE AT YOUR WEDDING.\"", "WEDDING.", "gold"),
    (2.35, 4.50, "ONE PRACTICES EVERY EVENING.\n(WITH A BROOM.)", "WITH A BROOM.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I CAN'T DANCE.\"", "I CAN'T DANCE.", "red"),
    (7.00, 9.45, "DAY 30.\nSHE TRIPPED AGAIN.", "TRIPPED AGAIN.", "red"),
    (9.55, 11.85, "DAY 30.\nTHE INVITATION CAME.", "INVITATION CAME.", "red"),
    (12.00, 14.85, "NEXT EVENING.\nSHE DANCES AGAIN.", "DANCES AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'LL JUST WATCH.\"", "JUST WATCH.", "red"),
    (17.40, 21.05, "HE LEARNED TO WALK HOLDING HER HANDS.\nSHE LEARNED TO DANCE HOLDING HIS.", "HOLDING HIS.", "gold"),
    (21.20, 25.80, "SEND THIS\nTO YOUR MOM.", "YOUR MOM.", "gold"),
]
VO = [(0.2, "Two moms promised: I'll dance at your wedding."), (2.6, "One practices every evening. With a broom."), (4.7, "One says, I can't dance."), (7.15, "Day thirty. She tripped again."),
      (9.7, "Day thirty. The invitation came."), (12.1, "Next evening, she dances again."), (15.05, "The other one? I'll just watch."),
      (17.6, "He learned to walk holding her hands. She learned to dance holding his."), (21.4, "Send this to your mom.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (büdrəyir)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = 1.2
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE DANCER", "THE SITTER"], hits=[], sessions=SESSIONS)


def step(v, seed):  # ayaqqabı addımı (taxta döşəmə)
    n = int(.12 * S.SR); x = np.arange(n) / S.SR
    return ((S.bp(noise(n, seed), 200, 2500) * np.exp(-x * 60) * .6 + np.sin(2 * np.pi * 110 * x) * np.exp(-x * 40) * .4) * v).astype(np.float32)


def thud(v):  # büdrəmə + süpürgə düşür
    n = int(.6 * S.SR); x = np.arange(n) / S.SR
    clack = np.zeros(n, np.float32); i = int(.18 * S.SR); m = n - i
    clack[i:] = (S.bp(noise(m, 41), 800, 5000) * np.exp(-np.arange(m) / S.SR * 30))[:m]
    return ((np.sin(2 * np.pi * 70 * x) * np.exp(-x * 9) * .7 + S.bp(noise(n, 40), 150, 1500) * np.exp(-x * 20) * .4 + clack * .6) * v).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        k = 0
        while k * CP / 2 < dur:
            tc = t0 + k * CP / 2 + .25 * CP
            if tc > REVEAL - .2: break
            if miss and k >= 2:
                fx.add(t0 + CP + .1, thud(1)); break
            fx.add(tc, step(.8, 300 + i * 40 + k))
            k += 1
        if not miss:
            fx.add(t0 + dur, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + dur + .12, S.piano(S.hz('A5'), .9, .18))
    fx.add(SINK + .15, S.boom(.25))
    mus.add(SINK + 1.4, S.piano(S.hz('A2'), 2.4, .5))
    # vals 3/4: bas + iki akkord vuruşu (radio)
    bar = CP; chords = ['C', 'Am', 'F', 'G']; notes = {'C': ('C3', 'E4', 'G4'), 'Am': ('A2', 'C4', 'E4'), 'F': ('F2', 'A3', 'C4'), 'G': ('G2', 'B3', 'D4')}
    k3 = 0
    while k3 * bar < REVEAL - .3:
        t0 = .1 + k3 * bar; ch = chords[k3 % 4]
        if not (SINK - 1.0 < t0 < SINK + 2.2):
            b, n1, n2 = notes[ch]
            mus.add(t0, S.piano(S.hz(b), .5, .22)); mus.add(t0 + bar / 3, S.piano(S.hz(n1), .3, .1)); mus.add(t0 + bar / 3, S.piano(S.hz(n2), .3, .09))
            mus.add(t0 + 2 * bar / 3, S.piano(S.hz(n1), .3, .1)); mus.add(t0 + 2 * bar / 3, S.piano(S.hz(n2), .3, .09))
            mus.add(t0, S.pad(ch, bar * 1.05, cut=500, v=.1, att=.3))
        k3 += 1
    mus.add(REVEAL - 1.2, S.riser(1.2, .45)); mus.add(REVEAL, S.shimmer('C', 3.0, .9)); fx.add(REVEAL, S.whoosh(.8, .7))
    for k4, ch in enumerate(['C', 'Am', 'F', 'G', 'C', 'F', 'C']):
        t0 = REVEAL + k4 * 1.24
        mus.add(t0, S.strings(ch, 1.4, v=.4 + .05 * k4, att=.3)); mus.add(t0, S.sub(ch, 1.3, v=.3))
        b, n1, n2 = notes.get(ch, notes['C'])
        mus.add(t0 + 1.24 / 3, S.piano(S.hz(n2), .5, .12)); mus.add(t0 + 2.48 / 3, S.piano(S.hz(n2), .5, .12))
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
    html = open(os.path.join(HERE, 'm73_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
