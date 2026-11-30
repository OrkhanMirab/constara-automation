"""T02 «Nərdivan» — TEST XƏTTİ (Trial Reels, 2026-11-30). İstifadəçinin istəyi: hekayə tərzi.

İstifadəçi IG-də məşhur bir hekayəni misal gətirdi (sevgili iplə yuxarı dartır, başqası gəlir, buraxır, oğlan sıfırdan başlayır).
Səhnə KOPYALANMIR, eyni mesaj öz metaforumuzla: qız nərdivanı tutur, oğlan işıqlı pəncərəyə dırmaşır → parlaq maşın siqnal verir →
qız buraxıb maşına gedir → nərdivan yıxılır, DAY 0 → oğlan tək başına kərpic pilləkən tikir (hər pillə +1, yağış, Day 120 uçur −5) →
pilləkən pəncərədən yuxarı, dama çıxır, şəfəq. «BUILD STAIRS. NOT LADDERS OTHERS HOLD.» Hipotez: hekayə (dram + intiqam qövsü) tamamlama və göndərməni artırır.
Səhnə = m30 rig-i (IK, walkPose, climbPose) + t02_body.js; t02_scene.html bu skriptlə yığılır.
İşlətmə: python3 t02_nerdivan.py <scratch> [--no-audio] [--tts <kokoro>] ; cp render.mjs <scratch>/ ; node render.mjs <scratch>
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '_kino'))
import sound as S  # noqa: E402
import m33_gitara as M33  # noqa: E402
from m37_basketbol import noise  # noqa: E402

FPS, DUR = 30, 28.0
TT = dict(climbEnd=5.0, carIn=4.0, carStop=5.6, honk=[5.8, 6.5], turn=6.3, release=7.6, impact=9.2, carGo=9.5, dark=99, zero=10.6,
          build=12.4, rain0=14.0, crumble=15.4, rain1=17.2, top=20.0, herUp=20.5, wide=22.4, end=20.5, cta=24.6)
CAMS = [[0, 8.6, 3.1, 215], [4.0, 8.2, 3.0, 205], [5.6, 5.7, 3.6, 120], [10.6, 5.0, 1.5, 250, 'cut'], [12.4, 0, 0, 230, 'cut']]
# yaxın plan reaksiyalar (emosiya): [başla, bitir, ifadə, kim]
# emosiya = HEKAYƏ (istifadəçi 11-30: «üz mimikası yox, hisslərə zərbə»): üz kadrları çıxdı; tək ara kadr = asfaltda yuvarlanan üzük
CUS = [[9.3, 10.6, 'ring', '']]
NST, SW, RISE = 31, .3, .18
TEXTS = [
    (0.15, 3.0, "SHE HELD THE LADDER.", "gold"),
    (3.1, 5.6, "HE HAD A RING\nIN HIS POCKET.", "gold"),
    (5.7, 7.55, "THEN SOMEONE HONKED.", "red"),
    (7.6, 9.25, "SHE LET GO.", "red"),
    (10.6, 12.3, "DAY 0.\nNO LADDER. NO ONE.", "red"),
    (12.4, 15.3, "SO HE BUILT STAIRS.", "green"),
    (15.4, 17.1, "DAY 120. THEY CRUMBLED.", "red"),
    (17.2, 20.4, "HE KEPT BUILDING.", "green"),
    (20.5, 22.35, "A YEAR LATER,\nSHE LOOKED UP.", "white"),
    (22.4, 24.5, "HE DIDN'T LOOK DOWN.", "gold"),
    (24.6, 28.0, "SEND THIS TO SOMEONE\nSTARTING FROM ZERO.", "gold"),
]
VO = [(0.25, "She held the ladder."), (3.2, "He had a ring in his pocket."), (5.8, "Then someone honked."), (7.8, "She let go."),
      (10.75, "Day zero. No ladder. No one."), (12.5, "So he built stairs."), (15.5, "Day one twenty. They crumbled."),
      (17.3, "He kept building."), (20.6, "A year later, she looked up."), (22.55, "He didn't look down."), (24.7, "Send this to someone starting from zero.")]
DAYS = [[TT['build'], 1], [TT['crumble'], 120], [TT['top'], 365]]
TL = dict(fps=FPS, dur=DUR, times=TT, cams=CAMS, cus=CUS, texts=TEXTS, days=DAYS, crumbleStep=21, stride=1.4)


def eio(u): return .5 - .5 * math.cos(math.pi * min(1, max(0, u)))
def clip(v): return min(1, max(0, v))


def steps_at(t):
    prog = clip((t - TT['build']) / (TT['top'] - TT['build']))
    sg = 1 / (1 + math.exp(-(t - TT['crumble']) * 8))
    return max(0, NST * prog ** .9 - 2.2 * sg * (1 - clip((t - TT['crumble'] - 1.5) / (TT['top'] - TT['crumble'] - 1.5))))


def env(n, a, d):
    x = np.arange(n) / S.SR; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x * d)


def clank(v, seed):
    n = int(.25 * S.SR); x = np.arange(n) / S.SR
    s = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, k in ((620, 30), (1450, 45), (2300, 60))) + S.bp(noise(n, seed), 1500, 6000) * np.exp(-x * 90) * .5
    return (s * v * .08).astype(np.float32)


def tok(v, seed):
    n = int(.15 * S.SR); x = np.arange(n) / S.SR
    s = np.sin(2 * np.pi * (300 + 80 * (seed % 3)) * x) * np.exp(-x * 45) + S.bp(noise(n, seed), 800, 3500) * np.exp(-x * 80) * .6
    return (s * v * .22).astype(np.float32)


def horn(d=.28, v=1.0):
    n = int(d * S.SR); x = np.arange(n) / S.SR
    s = np.sign(np.sin(2 * np.pi * 415 * x)) * .5 + np.sign(np.sin(2 * np.pi * 523 * x)) * .5
    s = S.lp(s.astype(np.float32), 2500) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .03)
    return (s * v * .16).astype(np.float32)


def engine(d, v, f0=55, f1=90):
    n = int(d * S.SR); x = np.arange(n) / S.SR; f = np.linspace(f0, f1, n)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / S.SR)) * .4 + S.lp(noise(n, 3), 400) * .6
    return (S.lp(s.astype(np.float32), 700) * np.sin(np.pi * x / d) * v * .12).astype(np.float32)


def audio(path):
    M33.VO = VO
    N = int(DUR * S.SR); mus, fx = S.Bus(DUR), S.Bus(DUR)
    # dırmaşma: hər 0.3 m-də pillə
    last = 0
    for i in range(int(TT['release'] * 100)):
        t = i / 100; L = 2.9 * eio(t / TT['climbEnd']); k = int(L / .3)
        if k > last: fx.add(t, clank(.7, k), pan=.2); last = k
    fx.add(TT['carIn'], engine(TT['carStop'] - TT['carIn'] + .4, .9, 80, 50), pan=-.4)
    for h in TT['honk']:
        fx.add(h, horn(.22)); fx.add(h + .3, horn(.3)) if h == TT['honk'][1] else None
    n = int(.9 * S.SR); x = np.arange(n) / S.SR  # cırıltı
    fx.add(TT['release'] - .3, (S.bp(noise(n, 9), 300, 900) * np.sin(2 * np.pi * 7 * x) * np.exp(-x * 2) * .05).astype(np.float32))
    fx.add(TT['release'] + .1, S.whoosh(.9, .7)); fx.add(TT['impact'], S.boom(.55))
    for j in range(6): fx.add(TT['impact'] + .02 + j * .07, clank(.8 - j * .1, 40 + j), pan=-.2)
    fx.add(TT['carGo'], engine(1.6, 1.0, 60, 140), pan=-.6)
    for j in range(2): fx.add(TT['zero'] + .3 + j * .85, S.heartbeat(.45))
    # kərpiclər
    last = 0; t = TT['build']
    while t < TT['top']:
        k = int(steps_at(t))
        if k > last:
            for j in range(2): fx.add(t + j * .07, tok(.6 + .4 * k / NST, k * 2 + j), pan=.1)
            last = k
        last = min(last, k) if t > TT['crumble'] and t < TT['crumble'] + 1.5 else last
        t += 1 / 100
    fx.add(TT['crumble'], S.boom(.4))
    for j in range(8): fx.add(TT['crumble'] + .05 + j * .09, tok(.7, 90 + j), pan=-.3)
    n = int((TT['rain1'] - TT['rain0']) * S.SR); x = np.arange(n) / S.SR; d = TT['rain1'] - TT['rain0']
    fx.add(TT['rain0'], (S.bp(noise(n, 12), 1200, 7000) * np.minimum(1, np.minimum(x / .5, (d - x) / .5)) * .045).astype(np.float32))
    # musiqi: piano emosional qövs (isti → gərgin → sükut → kədər → qurulma → zəfər)
    def arp(t0, ch, d, v, step=.35):
        notes = S.CHORDS[ch][1][1:]; k = 0; t = t0
        while t < t0 + d - .05:
            mus.add(t, S.piano(S.hz(notes[k % len(notes)]), 1.6, v)); t += step; k += 1
    for k, ch in enumerate(['C', 'G', 'Am', 'F']):
        arp(.1 + k * 1.4, ch, 1.4, .5); mus.add(.1 + k * 1.4, S.piano(S.hz(S.CHORDS[ch][0].replace('1', '2')), 2.2, .45))
    mus.add(5.7, S.pad('Am', 2.0, cut=380, v=.2, att=.5)); mus.add(5.7, S.piano(S.hz('A1'), 2.5, .6))
    for j in range(3): fx.add(5.9 + j * .55, S.heartbeat(.35 + .1 * j))
    mus.add(7.65, S.piano(S.hz('E5'), 3.0, .8)); mus.add(7.65, S.rev_swell(.6, .5))
    # üzük: cingilti, yuvarlanma, fırlanıb yatma (sükut)
    def tink(v, f):
        n = int(.35 * S.SR); x = np.arange(n) / S.SR
        return ((np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 2.7 * x)) * np.exp(-x * 14) * v * .09).astype(np.float32)
    fx.add(9.32, tink(1, 3100)); fx.add(9.5, tink(.6, 3300))
    n = int(.8 * S.SR); x = np.arange(n) / S.SR; fx.add(9.4, (S.bp(noise(n, 21), 2500, 8000) * (1 - x / .8) * .03).astype(np.float32))
    tt = 10.0; gap = .14
    while gap > .018 and tt < 10.55: fx.add(tt, tink(.45, 3000)); tt += gap; gap *= .78
    mus.add(9.3, S.piano(S.hz('E5'), 3.5, .55))
    for t0, nm in [(10.9, 'A4'), (11.5, 'G4'), (12.0, 'E4'), (12.35, 'C4')]:
        mus.add(t0, S.piano(S.hz(nm), 2.4, .6))
    mus.add(10.4, S.pad('Am', 2.0, cut=350, v=.14, att=.6))
    for k, ch in enumerate(['Am', 'F', 'C', 'G', 'Am', 'F']):
        t0 = TT['build'] + k * 1.35
        if TT['crumble'] - .05 < t0 < TT['crumble'] + .7: continue
        arp(t0, ch, 1.35, .35 + .03 * k, step=.225)
    t0 = TT['build'] + 1.35
    while t0 < TT['herUp'] - .2:
        if not (TT['crumble'] < t0 < TT['crumble'] + .7): mus.add(t0, S.kick(.16 + .12 * (t0 - TT['build']) / 8))
        t0 += .45
    mus.add(TT['herUp'], S.pad('Am', 1.9, cut=500, v=.2, att=.3)); mus.add(TT['herUp'], S.piano(S.hz('A2'), 2.0, .6)); mus.add(TT['herUp'] + .9, S.piano(S.hz('E4'), 1.5, .45))
    mus.add(TT['wide'] - 1.0, S.riser(1.0, .45)); mus.add(TT['wide'], S.shimmer('C', 3.0, 1.0)); fx.add(TT['wide'], S.whoosh(.8, .7))
    for k, ch in enumerate(['C', 'G', 'Am', 'F', 'C', 'G']):
        t0 = TT['wide'] + k * 1.25
        mus.add(t0, S.strings(ch, 1.45, v=.38 + .05 * k, att=.25)); mus.add(t0, S.sub(ch, 1.3, v=.28)); mus.add(t0, S.kick(.28))
    for j, nm in enumerate(['E5', 'D5', 'C5', 'G4', 'E5', 'G5', 'C6']):
        mus.add(TT['wide'] + .1 + j * .62, S.piano(S.hz(nm), 2.0, .55))
    m = S.apply_reverb(mus.x, S.reverb_ir(2.0), .22)[:N]; f = S.apply_reverb(fx.x, S.reverb_ir(.7, 6000, 5), .12)[:N]
    vo = M33.voice_track(N)
    out = S.mix(vo, m, f, duck_db=8.0)[:N] if vo is not None else (m * .6 + f * .9)[:N]
    if vo is None:
        out = np.tanh(out * 1.1) / np.tanh(1.1); out = out / (np.max(np.abs(out)) + 1e-9) * .9
    fade = int(1.2 * S.SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    import soundfile as sf
    sf.write(path, out, S.SR)


def scene_html():
    m30 = open(os.path.join(HERE, 'm30_scene.html')).read().split('\n')
    i0 = next(i for i, l in enumerate(m30) if l.startswith('const T = window.TL'))
    i1 = next(i for i, l in enumerate(m30) if l.startswith('// ---------------- M30:'))
    rig = '\n'.join(m30[i0:i1]).replace('const G = x => 0, slopeA = x => 0;', 'let GY = 0; const G = x => GY, slopeA = x => 0;')
    rig = rig.replace(m30[i0], 'const T = window.TL, W = 1080, H = 1920;')
    m = open(os.path.join(HERE, 'm30_scene.html')).read()
    cp0 = m.index('function climbPose'); cp1 = m.index('\nfunction climberPanel')
    head = ('<!DOCTYPE html>\n<html><head><meta charset="utf-8">\n<style>\n'
            '@font-face{font-family:MO;src:url(file:///usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf)}\n'
            '@font-face{font-family:IN;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Bold.otf)}\n'
            'html,body{margin:0;background:#000;overflow:hidden}canvas{display:block}\n</style></head><body>\n'
            '<canvas id="c" width="1080" height="1920"></canvas>\n<script>\n/*TL*/\n')
    stairs = 'const SW = .3, RISE = .18, stairY = x => x < 0 ? 0 : (Math.floor(x / SW) + 1) * RISE;\n'
    return head + rig + '\n' + stairs + m[cp0:cp1] + '\n' + open(os.path.join(HERE, 't02_body.js')).read() + '\n' + open(os.path.join(HERE, 't02_cu.js')).read() + '\n</script></body></html>\n'


def run(scr):
    os.makedirs(scr, exist_ok=True)
    html = scene_html().replace('/*TL*/', 'window.TL=' + json.dumps(TL) + ';')
    open(os.path.join(scr, 'index.html'), 'w').write(html)
    if '--no-audio' not in sys.argv:
        audio(os.path.join(scr, 'audio.wav'))
    print('hazır:', scr)


if __name__ == '__main__':
    run(sys.argv[1])
