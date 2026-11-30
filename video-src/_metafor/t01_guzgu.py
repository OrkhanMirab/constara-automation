"""T01 «Güzgü» — TEST XƏTTİ (Trial Reels, 2026-11-30). Araşdırma agentinin ilk testi.

Hipotez: bizim videolarda fiqurlar kiçikdir, üz görünmür (bölünmüş ekran, ~1100 reach tavanı, avg ~12 s / 26 s, follow yox).
Nişdə milyonluq animasiyalar (Doomer→Bloomer, «how to be disciplined») = BİR personaj, YAXIN PLAN, ÜZDƏ EMOSİYA, transformasiya.
Dəyişən: yaxın plan tək personaj + üz transformasiyası, 17 s (bölünmüş ekran 26 s əvəzinə).
Səhnə: hamam güzgüsü, hər səhər bir kəsim (işıq açarı «klik»), gün sayğacı, +1 vərdiş ikonu; üz yorğun → canlı, pəncərə gecə → günəş;
Day 41 büdrəmə (−5, üz geri yorğun), Day 42 yenə; sonda Day 1 | Day 365 bölünmüş güzgü.
İşlətmə: python3 t01_guzgu.py <scratch> [--no-audio] [--tts <kokoro>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
from m37_basketbol import noise  # noqa: E402

FPS, DUR = 30, 17.0
SPLIT, CTA = 11.9, 14.3


def build_cuts():
    """[(t, day)] — hər səhər bir kəsim; əvvəl yavaş, sonra sürətlənir."""
    cuts = [(0.0, 1), (1.0, 2), (1.8, 3), (2.45, 5), (3.0, 8), (3.5, 12), (3.95, 17), (4.35, 23), (4.7, 30), (5.05, 41)]
    # Day 41: büdrəmə, uzun saxla
    cuts += [(6.55, 42), (7.15, 50)]
    t, d = 7.15, 50
    while t < SPLIT - .45:
        gap = max(.17, .5 - (t - 7.15) * .085)
        t += gap; d = min(365, int(d * 1.21) + 3)
        cuts.append((round(t, 3), d))
    cuts[-1] = (cuts[-1][0], 365)
    return cuts


CUTS = build_cuts()
TEXTS = [
    (0.05, 1.95, "WATCH HIS FACE.", "gold"),
    (2.0, 4.95, "ONE SMALL THING.\nEVERY MORNING.", "white"),
    (5.05, 6.5, "DAY 41. HE QUIT.", "red"),
    (6.55, 8.2, "DAY 42. HE CAME BACK.", "green"),
    (SPLIT, CTA - .05, "SAME MIRROR.\nDIFFERENT MAN.", "gold"),
    (CTA, DUR, "SEND THIS TO\nSOMEONE ON DAY 1.", "gold"),
]
VO = [(0.15, "Watch his face."), (2.1, "One small thing, every morning."), (5.15, "Day forty one. He quit."),
      (6.65, "Day forty two. He came back."), (SPLIT + .1, "Same mirror. Different man."), (CTA + .1, "Send this to someone on day one.")]
ICONS = ["💧", "📖", "🏃", "🥗", "💪", "🛏️", "🧘", "📵"]
TL = dict(fps=FPS, dur=DUR, cuts=CUTS, split=SPLIT, cta=CTA, texts=TEXTS, icons=ICONS, setback=[5.05, 6.55])


def click(v=1.0):
    n = int(.06 * S.SR); x = np.arange(n) / S.SR
    s = S.bp(noise(n, 5), 1500, 7000) * np.exp(-x * 160) + np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 120) * .4
    return (s * v * .35).astype(np.float32)


def ding(v=1.0, f=1320):
    n = int(.5 * S.SR); x = np.arange(n) / S.SR
    s = (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.01 * x)) * np.exp(-x * 9)
    return (s * v * .06).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    for i, (t0, d) in enumerate(CUTS):
        fx.add(t0, click(.9), pan=-.1)
        if d != 41 and t0 > .5:
            fx.add(t0 + .08, ding(.6 + .4 * min(1, d / 365), 990 * 2 ** ((i % 5) / 12)), pan=.2)
    fx.add(5.05, S.boom(.3)); fx.add(6.55, S.whoosh(.5, .5))
    # musiqi: tək pad → sürətlənən kick → riser → açılış
    for k, ch in enumerate(['Am', 'F', 'Am', 'F']):
        mus.add(.1 + k * 1.25, S.pad(ch, 1.35, cut=420 + 40 * k, v=.15, att=.3))
    for k, ch in enumerate(['C', 'G', 'Am', 'F']):
        mus.add(6.55 + k * 1.3, S.pad(ch, 1.4, cut=700 + 80 * k, v=.18, att=.2))
    t = 7.2
    while t < SPLIT - .2:
        mus.add(t, S.kick(.22 + .1 * (t - 7.2) / 4.5)); t += max(.26, .55 - (t - 7.2) * .07)
    mus.add(SPLIT - 1.3, S.riser(1.3, .5)); mus.add(SPLIT, S.shimmer('C', 3.0, 1.0)); fx.add(SPLIT, S.whoosh(.8, .8))
    for k, ch in enumerate(['C', 'G', 'Am', 'F']):
        t0 = SPLIT + k * 1.27
        mus.add(t0, S.strings(ch, 1.45, v=.42 + .05 * k, att=.25)); mus.add(t0, S.sub(ch, 1.3, v=.3)); mus.add(t0, S.kick(.3))
    m = S.apply_reverb(mus.x, S.reverb_ir(2.0), .22)[:N]; f = S.apply_reverb(fx.x, S.reverb_ir(.6, 6000, 5), .12)[:N]
    vo = M33.voice_track(N)
    out = S.mix(vo, m, f, duck_db=8.0)[:N] if vo is not None else (m * .6 + f * .9)[:N]
    if vo is None:
        out = np.tanh(out * 1.1) / np.tanh(1.1); out = out / (np.max(np.abs(out)) + 1e-9) * .9
    fade = int(1.0 * S.SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    import soundfile as sf
    sf.write(path, out, S.SR)


def run(scr):
    os.makedirs(scr, exist_ok=True)
    html = open(os.path.join(HERE, 't01_scene.html')).read().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr, 'kəsim:', len(CUTS), CUTS[-4:])


if __name__ == '__main__':
    run(sys.argv[1])
