"""M85 «Nağıl» — THE CALLER vs THE 'TOO OLD FOR THIS' (2026-12-20, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki nənə-baba, nəvələri 3000 km uzaqda. Biri hər gecə planşetdə video zəngi öyrənir (öz əli ilə yazdığı addımlar); o biri «I'm too old for this».
Day 30: zəng alınmır, −5 + SÜKUT: poçtla açıqca «GRANDMA, I FORGOT YOUR VOICE. — Sam, 6».
Son: gecə, lampa, nənə ekrandakı Sam-a nağıl oxuyur, Sam yuxuya gedir. «HE'S 3,000 KM AWAY. SHE STILL TUCKS HIM IN.»
Yenilik: planşet ekranı vəziyyət maşını (düymələr → CALLING dalğaları → CALL FAILED / uşağın üzü → yuxu); soyuq açılış uşağın sitatı ilə.
İşlətmə: python3 m85_nagil.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO GRANDPARENTS.\nTHE KIDS MOVED ABROAD.", "MOVED ABROAD.", "gold"),
    (2.35, 4.50, "ONE LEARNS VIDEO CALLS\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M TOO OLD FOR THIS.\"", "TOO OLD FOR THIS.", "red"),
    (7.00, 9.45, "DAY 30.\nCALL FAILED. AGAIN.", "CALL FAILED.", "red"),
    (9.55, 11.85, "THEN THIS CAME\nIN THE MAIL.", "IN THE MAIL.", "red"),
    (12.00, 14.85, "NEXT NIGHT.\nSHE TAPS GREEN AGAIN.", "TAPS GREEN AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"I'M TOO OLD FOR THIS.\"", "TOO OLD FOR THIS.", "red"),
    (17.40, 21.05, "HE'S 3,000 KM AWAY.\nSHE STILL TUCKS HIM IN.", "STILL TUCKS HIM IN.", "gold"),
    (21.20, 25.80, "SEND THIS TO A GRANDMA\nWHO NEVER GAVE UP.", "NEVER GAVE UP.", "gold"),
]
VO = [(0.2, "Two grandparents. The kids moved abroad."), (2.55, "One learns video calls every night."), (4.7, "One says, I'm too old for this."), (7.15, "Day thirty. Call failed. Again."),
      (9.7, "Then this came in the mail."), (12.1, "Next night, she taps green again."), (15.05, "The other one? I'm too old for this."),
      (17.6, "He's three thousand kilometers away. She still tucks him in."), (21.35, "Send this to a grandma who never gave up.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss]; toxunuşlar dt .3/.75/1.2, zəng 1.6, nəticə 2.5
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 2.6, .5, 0], [12.2, 3.8, 1, 0]]
TAPS, CALL0, RES = [.3, .75, 1.2], 1.6, 2.5
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE CALLER", "THE 'TOO OLD FOR THIS'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=['"GRANDMA, I FORGOT', 'YOUR VOICE."'])


def tap(seed):
    n = int(.08 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 6000) * np.exp(-x * 80) * .25 + np.sin(2 * np.pi * 1200 * x) * np.exp(-x * 90) * .08).astype(np.float32)


def ring(dur):  # iki tonlu zəng siqnalı
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    gate = ((x % .9) < .45).astype(np.float32)
    return ((np.sin(2 * np.pi * 440 * x) + np.sin(2 * np.pi * 480 * x)) * .05 * gate).astype(np.float32)


def fail():
    n = int(.7 * S.SR); x = np.arange(n) / S.SR
    return (np.sign(np.sin(2 * np.pi * 150 * x)) * .06 * np.exp(-x * 3) * ((x % .23) < .17)).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        for k, tp in enumerate(TAPS): fx.add(t0 + tp, tap(60 + i * 5 + k))
        fx.add(t0 + CALL0, ring(RES - CALL0))
        if miss: fx.add(t0 + RES, fail())
        else:
            for k, nt in enumerate(['C5', 'E5', 'G5'] + (['C6'] if acc > .9 else [])): fx.add(t0 + RES + k * .09, S.piano(S.hz(nt), .6, .12))
    fx.add(SINK - .5, ring(.5)); fx.add(SINK, fail())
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
    for k5, nt in enumerate(['G5', 'E5', 'C5', 'E5', 'D5', 'C5']): fx.add(REVEAL + .4 + k5 * .55, S.piano(S.hz(nt), 1.0, .22))  # laylay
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm85_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
