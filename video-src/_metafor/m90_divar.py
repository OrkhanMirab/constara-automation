"""M90 «Divar» — THE CLIMBER vs THE 'MAYBE NEXT YEAR' (2026-12-22, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata, qızlarının ad günü dırmaşma zalında. Biri hər gecə dırmaşma divarında məşq edir; o biri «Maybe next year».
Day 30: yenə yıxılır, −5 + SÜKUT: dəvətnamə «CLIMBING PARTY · ZOE TURNS 8 · Daddy, race me to the top?».
Son: ata və qız zirvədə zəngi çalır. «SHE ONLY EVER LOOKED UP. SO HE CLIMBED.»
Yenilik: şaquli izləyən kamera, avto-belay ipi, döşəkdə sıçrayan yıxılma, zirvə zəngi.
İşlətmə: python3 m90_divar.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
TEXTS = [
    (0.05, 2.25, "TWO DADS.\nONE CLIMBING PARTY.", "CLIMBING PARTY.", "gold"),
    (2.35, 4.5, "ONE CLIMBS THE WALL\nEVERY NIGHT.", "EVERY NIGHT.", "green"),
    (4.6, 6.85, "ONE SAYS\n\"MAYBE NEXT YEAR.\"", "MAYBE NEXT YEAR.", "red"),
    (7.0, 9.45, "DAY 30.\nHE FELL AGAIN.", "FELL AGAIN.", "red"),
    (9.55, 11.85, "THEN HE READ\nHER INVITATION.", "HER INVITATION.", "red"),
    (12.0, 14.85, "NEXT NIGHT.\nHE CHALKS UP AGAIN.", "CHALKS UP AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"MAYBE NEXT YEAR.\"", "MAYBE NEXT YEAR.", "red"),
    (17.4, 21.05, "SHE ONLY EVER LOOKED UP.\nSO HE CLIMBED.", "SO HE CLIMBED.", "gold"),
    (21.2, 25.8, "SEND THIS TO A DAD\nWHO CLIMBED FOR SOMEONE.", "CLIMBED FOR SOMEONE.", "gold"),
]
VO = [(0.2, "Two dads. One climbing party."), (2.55, "One climbs the wall every night."), (4.7, "One says, maybe next year."), (7.15, "Day thirty. He fell again."),
      (9.7, "Then he read her invitation."), (12.1, "Next night, he chalks up again."), (15.05, "The other one? Maybe next year."),
      (17.6, "She only ever looked up. So he climbed."), (21.35, "Send this to a dad who climbed for someone.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik, miss]; keçid 2.0 s (X0→X1), miss = 42%-də yıxılır
SESSIONS = [[0.15, 2.2, .1, 1], [2.5, 4.0, .55, 0], [12.2, 4.0, 1, 0]]
PASS = 2.0
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE CLIMBER", "THE 'NEXT YEAR'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=['"DADDY, RACE ME', 'TO THE TOP?"'])


def chime(v):
    out = np.zeros(int(.9 * S.SR), np.float32)
    for k, f in enumerate([1568, 2093, 2637]):
        n = int(.9 * S.SR); x = np.arange(n) / S.SR; d = int(k * .05 * S.SR)
        out[d:] += (np.sin(2 * np.pi * f * x) * np.exp(-x * 6) * .05 * v)[:n - d].astype(np.float32)
    return out


def scrape(dur, seed):  # əl sürtünməsi
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 400, 3000) * .035 * (.5 + .5 * np.abs(np.sin(2 * np.pi * 1.1 * x))) * np.minimum(1, x * 20) * np.minimum(1, (dur - x) * 20)).astype(np.float32)


def plop():
    n = int(.35 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * (180 - 120 * x) * x) * np.exp(-x * 14) * .2).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        if miss:
            fx.add(t0, scrape(PASS * .42, 11)); fx.add(t0 + PASS * .42 + .1, S.boom(.35)); fx.add(t0 + PASS * .42 + .15, scrape(.8, 5))
        else:
            np_ = int(dur // PASS)
            for k in range(np_):
                fx.add(t0 + k * PASS, scrape(PASS * .95, 20 + k)); fx.add(t0 + k * PASS + PASS * .55, chime(.8 + .4 * (acc > .9)))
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
    for k5, nt in enumerate(['E5', 'G5', 'C6', 'G5', 'E5', 'D5']): fx.add(REVEAL + .3 + k5 * .5, S.piano(S.hz(nt), 1.0, .2))  # zəng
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm90_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
