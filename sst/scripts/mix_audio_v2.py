"""Mixage audio de l'aftermovie SST V2 (119,50 s, 48 kHz stéréo), d'après edl_v2.json (aucun sous-titre).

A1 Voix    : voix réelles en français, en synchro avec l'image : mot de bienvenue (SB1a, SB1b), Dr Ndiaye (SB2),
             la maîtresse de cérémonie qui annonce Dr Gueye (SB4), M. Folly (F1, F2), une participante (SB5).
             Coupe-bas 90 Hz, débruitage spectral, égaliseur −2 dB à 300 Hz / +2 dB à 3 kHz, compresseur 3:1, −16 LUFS par extrait.
A2 Direct  : son synchrone des moments de vie : Dr Gueye au micro (en wolof), rires de la salle, Dr Ndiaye qui rit et applaudit,
             exercice bras levés, participante au micro (en wolof), applaudissements ; ambiance de salle.
A3 Musique : hymne JOJ Dakar 2026 complet, sans coupe (hymne_JOJ_48k.wav), −18 LUFS seul, aigus +1,5 dB, léger élargissement
             compatible mono ; baisse automatique de −15 dB sous les voix, de −4 à −10 dB sous les rires et le son direct.
A4 Effets  : synthétisés (aucun échantillon externe).
Master     : −14 LUFS intégrés, crête vraie ≤ −1 dBTP après encodage AAC (limiteur à −1,5 dBTP, détection sur-échantillonnée ×4).

Usage (depuis sst/) : python3 scripts/mix_audio_v2.py media/render/mix_SST_V2.wav [dossier_stems]
"""
import sys, os, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import minimum_filter1d, uniform_filter1d
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src'))
import audio_mix as K   # effets synthétisés du projet Khombole : whoosh, shimmer, impact, reverse_swell, ting

SR = 48000
DUR = 119.50
N = int(round(SR * DUR))
meter = pyln.Meter(SR)
VID = 'media/dropbox/videos/V_05-12-2026_{}.mov'
VOICE_AF = ('highpass=f=90:poles=2,afftdn=nr={nr}:nf=-42:tn=1,equalizer=f=300:t=q:w=1:g=-2,'
            'equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-24dB:ratio=3:attack=10:release=150')


def db(x):
    return 10 ** (x / 20)


def ffload(path, a=None, b=None, af=None):
    cmd = ['ffmpeg', '-v', 'error']
    if a is not None:
        cmd += ['-ss', f'{a:.4f}', '-t', f'{b - a:.4f}']
    cmd += ['-i', path, '-vn']
    if af:
        cmd += ['-af', af]
    cmd += ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def lufs(x):
    return meter.integrated_loudness(np.stack([x, x], 1) if x.ndim == 1 else x)


def fades(x, fi, fo):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x


def place(bus, clip, t):
    i0 = int(round(t * SR)); m = min(len(clip), len(bus) - i0)
    if m > 0: bus[i0:i0 + m] += clip[:m]


def clip_from(key, a, b, af=None, margin=0.6):
    """Extrait [a, b] du son d'un rush ; le traitement voit `margin` s de contexte de chaque côté (débruitage)."""
    a0 = max(0.0, a - margin)
    x = ffload(f'media/lot2/{key}.mov' if key.startswith('IMG_') else VID.format(key), a0, b + margin, af)
    i = int(round((a - a0) * SR)); return x[i:i + int(round((b - a) * SR))]


# ------------------------------------------------------------------ A1 voix
SB = [  # nom, rush, in, out, placé à, débruitage (dB)
    ('SB1a', '17_23_28', 6.63, 8.94, 18.50, 15),
    ('SB1b', '17_23_28', 29.74, 32.25, 21.25, 15),
    ('SB2', '17_30_32', 3.75, 10.05, 26.62, 10),
    ('SB4', '17_53_44', 8.70, 16.70, 45.92, 10),
    ('F1', 'IMG_4826', 0.00, 3.55, 70.74, 10),
    ('F2', 'IMG_4826', 12.05, 17.10, 76.31, 10),
    ('SB5', '17_54_40', 2.60, 5.95, 84.98, 10),
]
# ------------------------------------------------------------------ A2 son direct : rush, in, out, placé à, LUFS, fondus
DIRECT = [
    ('17_32_51', 0.00, 3.29, 12.50, -34, 0.35, 0.30),    # plan 6 : ambiance de salle sous l'hymne
    ('17_43_02', 0.10, 3.00, 32.92, -32, 0.12, 0.25),    # plan 15 : voix en direct de Dr Ndiaye
    ('17_26_23', 9.00, 11.76, 37.65, -32, 0.12, 0.25),   # plan 17 : idem
    ('IMG_4817', 2.20, 4.96, 54.19, -20, 0.08, 0.20),    # plan 23 : Dr Gueye au micro (synchro)
    ('IMG_4817', 7.95, 10.71, 56.95, -21, 0.10, 0.30),   # plan 24 : rires de la salle
    ('IMG_4819', 2.60, 5.36, 59.71, -21, 0.08, 0.25),    # plan 25 : Dr Ndiaye rit et applaudit (synchro)
    ('IMG_4822', 2.20, 4.95, 62.47, -23, 0.10, 0.25),    # plan 26 : exercice bras levés (image au ralenti)
    ('IMG_4822', 13.50, 16.26, 65.22, -22, 0.08, 0.35),  # plan 27 : participante qui rit (synchro)
    ('IMG_4812', 6.59, 9.75, 81.36, -20, 0.10, 0.25),    # plan 32 : participante au micro (synchro)
    ('17_53_38', 0.00, 4.10, 87.90, -21, 0.40, 0.90),    # plan 34 : applaudissements réels, après le merci de SB5
]
# ------------------------------------------------------------------ baisse de la musique : début, fin, profondeur (dB)
DUCK = [(18.50, 23.76, -15), (26.62, 32.92, -15), (45.92, 53.92, -15),
        (54.19, 56.95, -8), (56.95, 59.71, -6), (59.71, 62.47, -6), (62.47, 65.22, -8), (65.22, 67.98, -6),
        (70.74, 74.29, -15), (76.31, 81.36, -15), (81.36, 84.52, -10), (84.98, 88.33, -14), (88.33, 90.04, -4)]


def music_bed():
    x, sr = sf.read('media/music/hymne_JOJ_48k.wav'); assert sr == SR   # hymne complet, sans coupe
    x = x[:N] if len(x) >= N else np.vstack([x, np.zeros((N - len(x), 2))])
    m = x.mean(1)
    m = m + (db(1.5) - 1) * sosfilt(butter(2, 10000, 'hp', fs=SR, output='sos'), m)      # aigus +1,5 dB
    side = sosfilt(butter(2, 300, 'hp', fs=SR, output='sos'), m)                          # élargissement compatible mono
    d = int(0.012 * SR); side = np.concatenate([np.zeros(d), side[:-d]]) * db(-15)
    st = np.stack([m + side, m - side], 1)
    st *= db(-18 - meter.integrated_loudness(st[int(2 * SR):int(112 * SR)]))
    return st


def duck_curve():
    tgt = np.zeros(N)
    for a, b, d in DUCK:
        tgt[int((a - 0.10) * SR):int(b * SR)] = np.minimum(tgt[int((a - 0.10) * SR):int(b * SR)], d)
    g = np.zeros(N); s = 0.0; step = 48
    ka, kr = np.exp(-step / (0.12 * SR)), np.exp(-step / (0.40 * SR))
    for i in range(0, N, step):
        x = tgt[i]; k = ka if x < s else kr
        s = x + (s - x) * k; g[i:i + step] = s
    return db(g)


def sfx_bus():
    bus = np.zeros((N + 6 * SR, 2))
    def S(clip, t, level):    # niveau = RMS maximal de l'effet sur 300 ms, en dBFS (musique seule ≈ −18)
        if clip.ndim == 1: clip = np.stack([clip, clip], 1)
        w = int(0.3 * SR); e = np.sqrt(uniform_filter1d((clip ** 2).mean(1), w)).max()
        place2(bus, clip / (e + 1e-9) * db(level), t)
    S(K.reverse_swell(1.75, seed=101), 0.05, -24)                  # montée de souffle → 1,80
    S(K.shimmer(2.0, 24, seed=102), 1.20, -26)                     # scintillement doré
    S(K.impact(seed=103, sub=0.8, tail=2.6), 1.80, -18)            # impact doux : apparition de la carte SST
    S(K.ting(2637.0, seed=130, p=0.1), 2.34, -27)                  # la feuille pousse
    S(K.shimmer(1.4, 14, bell=False, seed=131), 2.72, -29)         # nervures
    S(K.whoosh(0.5, .5, 300, 4200, 0.0, 0.0, seed=104), 4.31, -22)  # flash + filé
    for k, (tm, f) in enumerate([(5.25, 3136.0), (6.63, 3520.0)]):
        S(K.ting(f, seed=105 + k, p=0.2), tm, -26)                 # anneau or sur « SST Consulting »
    for k, (tm, p0) in enumerate([(7.32, -0.8), (8.01, 0.8), (8.70, -0.8)]):
        S(K.whoosh(0.5, .35, 250, 3200, p0, -p0 * 0.6, seed=110 + k), tm - 0.10, -24)  # entrées des 3 portraits
    S(K.shimmer(2.4, 30, seed=113), 10.08, -22)                    # titre
    S(K.whoosh(0.8, .55, 200, 3000, -0.5, 0.5, seed=114), 12.30, -20)   # volet en vague
    S(K.ting(3136.0, seed=132, p=0.6), 13.05, -31)                 # logo SST permanent
    S(K.shimmer(1.4, 16, bell=False, seed=115), 23.86, -24)        # flash doré
    S(K.whoosh(0.8, .5, 200, 3000, -0.5, 0.5, seed=116), 45.52, -22)    # volet en vague
    S(K.whoosh(0.45, .3, 300, 2600, 0.7, -0.2, seed=117), 67.92, -26)   # carte M. Folly (entre par la droite)
    S(K.whoosh(0.55, .45, 250, 3600, 0.7, -0.7, seed=119), 70.52, -24)  # filé vers M. Folly
    S(K.reverse_swell(1.0, seed=133), 89.04, -26)                  # montée vers la section E
    S(K.shimmer(1.6, 18, bell=False, seed=121), 90.04, -24)        # flash doré
    S(K.reverse_swell(1.1, seed=120), 108.25, -26)                 # vers le slogan
    S(K.impact(seed=122, sub=0.6, tail=2.4), 112.10, -20)          # carton final SST
    S(K.shimmer(2.6, 32, seed=123), 112.10, -21)
    S(K.ting(2637.0, seed=134, p=0.0), 112.70, -27)                # la feuille pousse
    S(K.shimmer(1.6, 16, bell=False, seed=135), 116.30, -28)       # reflet
    return bus[:N]


def place2(bus, clip, t):
    i0 = int(round(t * SR)); m = min(len(clip), len(bus) - i0)
    if m > 0: bus[i0:i0 + m] += clip[:m]


def limiter(x, ceil_db=-1.5, look=0.005, rel=0.08):   # marge de 0,5 dB pour l'encodage AAC
    """Limiteur à anticipation ; crêtes mesurées sur le signal sur-échantillonné ×4 (crête vraie)."""
    os4 = resample_poly(x, 4, 1, axis=0)
    pk = np.abs(os4).max(1).reshape(-1, 4).max(1)[:len(x)]
    req = np.minimum(1.0, db(ceil_db) / np.maximum(pk, 1e-9))
    L = int(look * SR)
    g = minimum_filter1d(req, 2 * L + 1, origin=-L)
    g = uniform_filter1d(g, L + 1, origin=L // 2)   # moyenne sur le passé : reste ≤ au gain requis
    out = np.empty_like(g); s = 1.0; k = np.exp(-1 / (rel * SR))
    for i in range(0, len(g), 32):       # relâche progressive (pas de 0,67 ms)
        blk = g[i:i + 32]; m = blk.min()
        s = m if m < s else m + (s - m) * k ** 32
        out[i:i + 32] = np.minimum(blk, s)
    return x * out[:, None]


def main(out, stems=None):
    voice = np.zeros(N)
    for name, key, a, b, at, nr in SB:
        x = clip_from(key, a, b, VOICE_AF.format(nr=nr))
        x = x * db(-16 - lufs(x))
        x = fades(x, 0.05, 0.10)
        place(voice, x, at)
        print(f'{name:5s} {key} [{a:5.2f}–{b:5.2f}] → {at:6.2f} s  ({len(x) / SR:4.2f} s)')
    direct = np.zeros(N)
    for key, a, b, at, L, fi, fo in DIRECT:
        x = clip_from(key, a, b, 'highpass=f=80:poles=2', margin=0)
        x = fades(x * db(L - lufs(x)), fi, fo)
        place(direct, x, at)
    mus = music_bed() * duck_curve()[:, None]
    sfx = sfx_bus()
    vo = np.stack([voice, voice], 1); di = np.stack([direct, direct], 1)
    mix = mus + vo + di + sfx
    tt = np.arange(N) / SR
    fo = np.cos(np.clip((tt - 118.70) / 0.80, 0, 1) * np.pi / 2) ** 2   # fondu final, calé sur l'image
    mix *= fo[:, None]
    mix[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
    g = db(-14 - lufs(mix))
    for _ in range(3):                    # sonie −14 LUFS puis limiteur (on recale le gain après limitation)
        y = limiter(mix * g)
        l = lufs(y); g *= db(-14 - l)
        if abs(l + 14) < 0.05: break
    sf.write(out, y.astype(np.float32), SR, subtype='FLOAT')
    tp = 20 * np.log10(np.abs(resample_poly(y, 4, 1, axis=0)).max())
    print(f'master : {lufs(y):.2f} LUFS intégrés, crête vraie ≈ {tp:.2f} dBTP, gain {20 * np.log10(g):+.1f} dB')
    if stems:
        os.makedirs(stems, exist_ok=True)
        for nm, s in [('A1_voix', vo), ('A2_direct', di), ('A3_musique', mus), ('A4_effets', sfx)]:
            sf.write(f'{stems}/{nm}.wav', (s * g * fo[:, None]).astype(np.float32), SR, subtype='FLOAT')


if __name__ == '__main__':
    main(*sys.argv[1:3])
