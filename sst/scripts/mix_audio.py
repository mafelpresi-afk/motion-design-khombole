"""Mixage audio de l'aftermovie SST V1 (96,47 s, 48 kHz stéréo), d'après edl_v1.json et 04_plan_de_montage.md (section 4).

A1 Voix    : les 6 extraits SB1a → SB5 (voix réelles, en synchro avec l'image) : coupe-bas 90 Hz, débruitage spectral
             (−10 dB, −15 dB pour les voix sans micro SB1 et SB3), égaliseur −2 dB à 300 Hz / +2 dB à 3 kHz,
             compresseur 3:1 (seuil −24 dB), fondus aux coupes, −16 LUFS par extrait.
A2 Direct  : ambiance de salle (plan 6), voix en direct de Dr Ndiaye (plans 15 et 17), question de la participante
             (plan 30), applaudissements réels (plan 33).
A3 Musique : hymne JOJ Dakar 2026 raccourci (hymne_court_96s.wav), −18 LUFS seul, aigus +1,5 dB, léger élargissement
             compatible mono, baisse automatique sous les voix (−15 dB, attaque 120 ms, relâche 400 ms ;
             −5 dB sur la question de la participante, laissée en ambiance).
A4 Effets  : synthétisés (aucun échantillon externe), d'après la feuille d'effets du plan de montage.
Master     : −14 LUFS intégrés, crête vraie ≤ −1 dBTP après encodage AAC (limiteur à −1,5 dBTP, détection sur-échantillonnée ×4).

Usage (depuis sst/) : python3 scripts/mix_audio.py media/render/mix_SST.wav [dossier_stems]
"""
import sys, os, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import minimum_filter1d, uniform_filter1d
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src'))
import audio_mix as K   # effets synthétisés du projet Khombole : whoosh, shimmer, impact, reverse_swell, ting

SR = 48000
DUR = 96.47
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
    x = ffload(VID.format(key), a0, b + margin, af)
    i = int(round((a - a0) * SR)); return x[i:i + int(round((b - a) * SR))]


# ------------------------------------------------------------------ A1 voix
SB = [  # nom, rush, in, out, placé à, débruitage (dB)
    ('SB1a', '17_23_28', 6.63, 8.94, 18.50, 15),
    ('SB1b', '17_23_28', 29.74, 32.25, 21.25, 15),
    ('SB2', '17_30_32', 3.75, 10.05, 26.62, 10),
    ('SB3', '17_26_23', 0.00, 9.24, 45.92, 15),
    ('SB4', '17_53_44', 8.70, 16.70, 55.30, 10),
    ('SB5', '17_54_40', 2.60, 5.95, 71.20, 10),
]
# ------------------------------------------------------------------ A2 son direct : rush, in, out, placé à, LUFS, fondus
DIRECT = [
    ('17_32_51', 0.00, 3.29, 12.50, -34, 0.35, 0.30),   # plan 6 : ambiance de salle sous l'hymne
    ('17_43_02', 0.10, 3.00, 32.92, -32, 0.12, 0.25),   # plan 15 : voix en direct de Dr Ndiaye
    ('17_26_23', 9.00, 11.76, 37.65, -32, 0.12, 0.25),  # plan 17 : idem
    ('17_55_19', 2.00, 4.76, 76.25, -23, 0.10, 0.25),   # plan 30 : question de la participante (sans sous-titre)
    ('17_53_38', 0.00, 4.10, 83.95, -21, 0.40, 0.90),   # plan 33 : applaudissements réels
]
# ------------------------------------------------------------------ baisse de la musique : début, fin, profondeur (dB)
DUCK = [(18.50, 23.76, -15), (26.62, 32.92, -15), (45.92, 63.30, -15), (71.20, 74.55, -14), (76.25, 79.01, -5)]


def music_bed():
    x, sr = sf.read('media/music/hymne_court_96s.wav'); assert sr == SR
    x = x[:N] if len(x) >= N else np.vstack([x, np.zeros((N - len(x), 2))])
    m = x.mean(1)
    m = m + (db(1.5) - 1) * sosfilt(butter(2, 10000, 'hp', fs=SR, output='sos'), m)      # aigus +1,5 dB
    side = sosfilt(butter(2, 300, 'hp', fs=SR, output='sos'), m)                          # élargissement compatible mono
    d = int(0.012 * SR); side = np.concatenate([np.zeros(d), side[:-d]]) * db(-15)
    st = np.stack([m + side, m - side], 1)
    st *= db(-18 - meter.integrated_loudness(st[int(2 * SR):int(90 * SR)]))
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
    S(K.impact(seed=103, sub=0.8, tail=2.6), 1.80, -18)            # impact doux sur le 1er temps fort
    S(K.whoosh(0.5, .5, 300, 4200, 0.0, 0.0, seed=104), 4.31, -22)  # flash + filé
    for k, (tm, f) in enumerate([(5.25, 2637.0), (5.94, 3136.0), (6.63, 3520.0)]):
        S(K.ting(f, seed=105 + k, p=-0.3 + 0.3 * k), tm, -26)      # 3 tics cristallins (thèmes)
    for k, (tm, p0) in enumerate([(7.32, -0.8), (8.01, 0.8), (8.70, -0.8)]):
        S(K.whoosh(0.5, .35, 250, 3200, p0, -p0 * 0.6, seed=110 + k), tm - 0.10, -24)  # entrées des 3 portraits
    S(K.shimmer(2.4, 30, seed=113), 10.08, -22)                    # titre
    S(K.whoosh(0.8, .55, 200, 3000, -0.5, 0.5, seed=114), 12.30, -20)   # volet en vague
    S(K.shimmer(1.4, 16, bell=False, seed=115), 23.86, -24)        # flash doré
    S(K.whoosh(0.8, .5, 200, 3000, -0.5, 0.5, seed=116), 45.52, -22)    # volet en vague
    S(K.whoosh(0.45, .3, 300, 2600, 0.7, -0.2, seed=117), 48.62, -26)   # carte M. Folly (entre par la droite)
    S(K.whoosh(0.45, .3, 300, 2600, -0.7, 0.2, seed=118), 51.38, -26)   # carte Dr Gueye (entre par la gauche)
    S(K.whoosh(0.55, .5, 250, 3800, -0.7, 0.7, seed=119), 67.71, -22)   # filé
    S(K.reverse_swell(1.1, seed=120), 89.15, -24)                  # montée douce vers 90,04
    S(K.shimmer(1.8, 20, bell=False, seed=121), 90.10, -28)
    S(K.impact(seed=122, sub=0.6, tail=2.4), 92.80, -20)           # impact doux + scintillement (logos)
    S(K.shimmer(2.6, 32, seed=123), 92.80, -21)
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
    fo = np.cos(np.clip((tt - 95.90) / 0.57, 0, 1) * np.pi / 2) ** 2   # fondu final, calé sur l'image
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
