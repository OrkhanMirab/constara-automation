"""M68 «Şahmat» — THE PLAYER vs THE QUITTER (2026-12-11, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

Baba heç vaxt uduzmağa imkan vermir. Bir oğlan hər gün onunla oynayır (əvvəl CHECKMATE), o biri «He always wins. I quit.»
Day 30: SÜKUT + oyun dəftəri — 30 «L» və babanın qeydi «Closer every day. — G.» Son: illər sonra mat; baba şahını verir — «HE NEVER LET ME WIN. SO I KNEW IT WAS REAL.»
Yenilik: ilk saniyədən fiqur hoppanma qövsləri + şahmat saatı (tık-tık səsi gedişlərə düşür).
İşlətmə: python3 m68_sahmat.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "GRANDPA NEVER\nLET HIM WIN.", "LET HIM WIN.", "gold"),
    (2.35, 4.50, "ONE BOY PLAYS HIM\nEVERY DAY.", "EVERY DAY.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"HE ALWAYS WINS. I QUIT.\"", "I QUIT.", "red"),
    (7.00, 9.45, "DAY 30.\nCHECKMATE. LOST AGAIN.", "LOST AGAIN.", "red"),
    (9.55, 11.85, "DAY 30.\nNOT ONE GAME.", "NOT ONE GAME.", "red"),
    (12.00, 14.85, "NEXT DAY.\nHE SETS UP THE BOARD.", "SETS UP THE BOARD.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"CHESS IS BORING.\"", "BORING.", "red"),
    (17.40, 21.05, "GRANDPA NEVER LET ME WIN.\nSO I KNEW IT WAS REAL.", "IT WAS REAL.", "gold"),
    (21.20, 25.80, "SEND THIS TO SOMEONE\nWHO NEVER LET YOU WIN.", "NEVER LET YOU WIN.", "gold"),
]
VO = [(0.2, "Grandpa never let him win."), (2.55, "One boy plays him every day."), (4.7, "One says, he always wins. I quit."), (7.15, "Day thirty. Checkmate. Lost again."),
      (9.7, "Day thirty. Not one game."), (12.1, "Next day, he sets up the board."), (15.05, "The other one? Chess is boring."),
      (17.6, "Grandpa never let me win. So I knew it was real."), (21.35, "Send this to someone who never let you win.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, sürət (vahid/s), miss]
SESSIONS = [[0.2, 3.3, 1, 1], [3.6, 3.0, 1, 0], [12.2, 4.6, 1, 0]]
TL = dict(fps=FPS, dur=DUR, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE PLAYER", "THE QUITTER"], hits=[], sessions=SESSIONS)


def flick(v, seed):
    n = int(.18 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, seed), 1500, 7000) * np.sin(np.pi * x / .18) ** 2 * v * .35).astype(np.float32)


def whirr(d, v, seed):  # oyun: hər 0.5 s fiqur «tak» + saat düyməsi «klik»
    n = int(d * S.SR); out = np.zeros(n, np.float32)
    for k in range(int(d / .5)):
        i = int((k * .5 + .4) * S.SR); m = int(.06 * S.SR)
        if i + m >= n: break
        x = np.arange(m) / S.SR
        out[i:i + m] += (S.bp(noise(m, seed + k), 900, 4000) * np.exp(-x * 90) * v * .5).astype(np.float32)
        j = i + int(.12 * S.SR)
        if j + m < n: out[j:j + m] += (S.bp(noise(m, seed + 50 + k), 2500, 9000) * np.exp(-x * 160) * v * .3).astype(np.float32)
    return out


def buzz(v):  # mat: şah yıxılır — taxta «tak» + aşağı zərbə
    n = int(.9 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 9), 300, 2500) * np.exp(-x * 40) * v * .4 + np.sin(2 * np.pi * 70 * x) * np.exp(-x * 6) * v * .2).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, sp, miss) in enumerate(SESSIONS):
        run = dur
        fx.add(t0, whirr(min(run, REVEAL - t0 - .2), .9, 60 + i))
        if miss:
            fx.add(t0 + run, buzz(1))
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
    html = open(os.path.join(HERE, 'm68_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
