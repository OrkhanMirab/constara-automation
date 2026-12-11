"""M69 «Qaçış» — THE RUNNER vs THE SITTER (2026-12-12, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Ata marafonu heç vaxt bitirmədi. Bir oğul onun köhnə krossovkaları ilə hər səhər qaçır (əvvəl KM 3-də dayanır), o biri «I'm not a runner».
Day 30: SÜKUT + krossovkanın dilindəki yazı «Finish it for me. — Dad '94». Son: finiş lenti — «DAD NEVER FINISHED. HIS SHOES DID.»
Yenilik: qaçış dövrü (uçuş fazası) + parallaks park, axan km lövhələri + ritmik addım/nəfəs səsi; finişdə lent qırılır, konfetti.
İşlətmə: python3 m69_qacis.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "DAD NEVER FINISHED\nHIS MARATHON.", "NEVER FINISHED", "gold"),
    (2.35, 4.50, "ONE SON RUNS IN HIS SHOES\nEVERY MORNING.", "EVERY MORNING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"I'M NOT A RUNNER.\"", "NOT A RUNNER.", "red"),
    (7.00, 9.45, "DAY 30.\nHE STOPPED AT KM 3.", "STOPPED AT KM 3.", "red"),
    (9.55, 11.85, "DAY 30.\nTHE SHOES GATHER DUST.", "GATHER DUST.", "red"),
    (12.00, 14.85, "NEXT MORNING.\nHE LACES UP AGAIN.", "LACES UP AGAIN.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"MAYBE NEXT YEAR.\"", "MAYBE NEXT YEAR.", "red"),
    (17.40, 21.05, "DAD NEVER FINISHED.\nHIS SHOES DID.", "HIS SHOES DID.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO'S STILL RUNNING.", "STILL RUNNING.", "gold"),
]
VO = [(0.2, "Dad never finished his marathon."), (2.55, "One son runs in his shoes every morning."), (4.7, "One says, I'm not a runner."), (7.15, "Day thirty. He stopped at kilometer three."),
      (9.7, "Day thirty. The shoes gather dust."), (12.1, "Next morning, he laces up again."), (15.05, "The other one? Maybe next year."),
      (17.6, "Dad never finished. His shoes did."), (21.35, "Send this to someone who's still running.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, sürət (vahid/s), miss]
SESSIONS = [[0.2, 3.3, 1, 1], [3.6, 3.0, 1, 0], [12.2, 4.6, 1, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE RUNNER", "THE SITTER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def whirr(d, v, seed):  # qaçış: ritmik addım zərbələri (5.2 Hz) + nəfəs (2.6 Hz)
    n = int(d * S.SR); x = np.arange(n) / S.SR
    env = np.minimum(1, x / .15) * np.minimum(1, (d - x) / .2)
    ph = (x * 5.2) % 1; step = S.bp(noise(n, seed), 120, 2200) * np.exp(-ph * 30)
    br = S.bp(noise(n, seed + 3), 600, 3000) * (np.sin(np.pi * ((x * 1.3) % 1)) ** 4)
    return (step * env * v * .55 + br * env * v * .06).astype(np.float32)


def buzz(v):  # dayanma: ağır nəfəs + enən ton
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    return (np.sin(2 * np.pi * (220 - 120 * x) * x) * np.exp(-x * 4) * v * .12 + S.bp(noise(n, 9), 500, 2500) * np.sin(np.pi * x / .9) * v * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, sp, miss) in enumerate(SESSIONS):
        run = dur - (.5 if miss else 0)
        fx.add(t0, whirr(min(run, REVEAL - t0 - .2), .9, 60 + i))
        if miss:
            fx.add(t0 + run - .3, buzz(1))
        else:
            fx.add(t0 + run, S.piano(S.hz('E5'), .8, .2)); fx.add(t0 + run + .12, S.piano(S.hz('A5'), .9, .18))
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
    html = open(os.path.join(HERE, 'm69_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
