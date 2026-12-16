"""M80 «Qeyd» — THE NOTE DAD vs THE 'NO TIME' (2026-12-17, gecə planı; işıqlı bölünmüş ekran + EMOSİYA hekayəsi).

İki ata, eyni tələsik səhərlər. Biri hər səhər qızının yemək qutusuna əl ilə çəkilmiş qeyd qoyur; o biri «No time today», masada $5.
Day 30: yatıb qalır + SÜKUT: boş qutuda qızın qeydi «DAD, WHERE WAS MY NOTE? :( — Ella, 7». Ertəsi səhər İKİ qeyd çəkir.
Son: 20 il sonra Ella ayaqqabı qutusunda bütün qeydləri saxlayıb. «HE THOUGHT IT WAS JUST LUNCH. SHE KEPT EVERY NOTE.»
Yenilik: qələm izi ilə addım-addım çəkilən doodle (günəş/ürək/gülüş) + qatlanıb qutuya uçan qeyd; soyuq açılış.
İşlətmə: python3 m80_qeyd.py <scratch> [--no-audio] [--tts <kokoro qovluğu>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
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
    (0.05, 2.25, "TWO DADS.\nSAME RUSHED MORNINGS.", "RUSHED MORNINGS.", "gold"),
    (2.35, 4.50, "ONE DRAWS A NOTE\nEVERY MORNING.", "EVERY MORNING.", "green"),
    (4.60, 6.85, "ONE SAYS\n\"NO TIME TODAY.\"", "NO TIME TODAY.", "red"),
    (7.00, 9.45, "DAY 30.\nHE OVERSLEPT.", "OVERSLEPT.", "red"),
    (9.55, 11.85, "DAY 30.\nSHE NOTICED.", "SHE NOTICED.", "red"),
    (12.00, 14.85, "NEXT MORNING.\nHE DRAWS TWO.", "DRAWS TWO.", "green"),
    (14.95, 17.25, "THE OTHER?\n\"NO TIME TODAY.\"", "NO TIME TODAY.", "red"),
    (17.40, 21.05, "HE THOUGHT IT WAS JUST LUNCH.\nSHE KEPT EVERY NOTE.", "KEPT EVERY NOTE.", "gold"),
    (21.20, 25.80, "SEND THIS TO A DAD\nWHO DOES THE LITTLE THINGS.", "LITTLE THINGS.", "gold"),
]
VO = [(0.2, "Two dads. Same rushed mornings."), (2.55, "One draws a note every morning."), (4.7, "One says, no time today."), (7.15, "Day thirty. He overslept."),
      (9.7, "Day thirty. She noticed."), (12.1, "Next morning, he draws two."), (15.05, "The other one? No time today."),
      (17.6, "He thought it was just lunch. She kept every note."), (21.35, "Send this to a dad who does the little things.")]
DAYS = [[0, 1], [2.2, 1], [7.0, 30], [11.8, 31], [13.6, 100], [16.0, 180], [18.6, 365]]

# sessiya: [t0, müddət, dəqiqlik (0..1), miss (səhv PIN)]
SESSIONS = [[0.15, 3.3, .1, 1], [3.6, 3.0, .5, 0], [12.2, 4.6, 1, 0]]
CP = .55
TL = dict(fps=FPS, dur=DUR + COLD, days=DAYS, sink=SINK, reveal=REVEAL, end=END, texts=TEXTS, stride=1.4, labels=["THE NOTE DAD", "THE 'NO TIME'"], hits=[], sessions=SESSIONS,
          cold=COLD, coldText=["ONE OF THEM", "GETS REMEMBERED."])


def scratch(dur, seed):  # qələm cızıltısı
    n = int(dur * S.SR); x = np.arange(n) / S.SR
    env = (.55 + .45 * np.sin(2 * np.pi * 7 * x + seed)) * np.minimum(1, x * 20) * np.minimum(1, (dur - x) * 20)
    return (S.bp(noise(n, seed), 2500, 7500) * env * .16).astype(np.float32)


def fold(v):  # kağız qatlanır + qutu bağlanır
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 31), 1200, 6000) * np.exp(-x * 9) * .3 * v + S.bp(noise(n, 32), 300, 2500) * np.exp(-(x - .38) ** 2 * 4000) * .6 * v).astype(np.float32)


def crumple():
    n = int(.6 * S.SR); x = np.arange(n) / S.SR
    return (S.bp(noise(n, 55), 800, 6000) * (np.abs(np.sin(2 * np.pi * 23 * x)) ** 3) * np.exp(-x * 3) * .5).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, dur, acc, miss) in enumerate(SESSIONS):
        parts = [(t0, dur / 2), (t0 + dur / 2, dur / 2)] if acc > .9 else [(t0, dur)]
        for a0, ln in parts:
            if miss:
                fx.add(a0, scratch(1.2, 7 + i)); fx.add(a0 + 1.2, crumple()); continue
            fx.add(a0, scratch(ln * .55, 7 + i)); fx.add(a0 + ln * .55, scratch(ln * .25, 9 + i) * .6); fx.add(a0 + ln * .82, fold(1))
        if not miss:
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
    html = coldopen.wrap(open(os.path.join(HERE, 'm80_scene.html')).read()).replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'sessiya:', SESSIONS)


if __name__ == '__main__':
    run(sys.argv[1])
