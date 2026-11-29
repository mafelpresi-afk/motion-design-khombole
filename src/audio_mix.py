"""Mixage audio de la vidéo Khombole (45 s, 48 kHz stéréo).

- Musique : instrumental de l'hymne JOJ Dakar 2026 fourni (piste déjà sans voix ; vérifié par séparation MDX-Net),
  monté pour durer 45 s : intro conservée, coupe musicale invisible à 31,0 s (sous la voix off) vers la fin du morceau.
- Voix off : enregistrement ElevenLabs fourni, découpé en 6 phrases calées sur les scènes.
- Ducking automatique de la musique pendant la voix off.
- Effets sonores synthétisés (whoosh, golden shimmer accordé en la mineur, cinematic impact, reverse swell, tintements).

Usage : python3 audio_mix.py <music.wav|mp4> <voiceover.mp3|wav> <out.wav>
"""
import sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, stft, istft, fftconvolve, resample_poly

SR = 48000
DUR = 45.0
N = int(SR * DUR)
rng = np.random.default_rng(2026)


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def db(x):
    return 10 ** (x / 20)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'hp', fs=SR, output='sos'), x, axis=0)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'lp', fs=SR, output='sos'), x, axis=0)


def bp(x, f1, f2, order=2):
    return sosfilt(butter(order, [f1, f2], 'bp', fs=SR, output='sos'), x, axis=0)


def pan(mono, p):
    """p in [-1,1] (scalar or array) -> stereo, constant power."""
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([mono * np.cos(a), mono * np.sin(a)], 1)


def ir(rt=1.6, lpf=6000, pre=0.012, seed=1):
    r = np.random.default_rng(seed)
    n = int(SR * rt * 1.2)
    tt = np.arange(n) / SR
    env = np.exp(-6.9 * tt / rt)
    L = lp(r.standard_normal(n) * env, lpf); R = lp(r.standard_normal(n) * env, lpf)
    z = np.zeros(int(pre * SR))
    out = np.stack([np.concatenate([z, L]), np.concatenate([z, R])], 1)
    return out / np.sqrt((out ** 2).sum() / 2)


def reverb(st, rt=1.6, wet=0.3, lpf=6000, seed=1):
    h = ir(rt, lpf, seed=seed)
    if st.ndim == 1:
        st = np.stack([st, st], 1)
    w = np.stack([fftconvolve(st[:, 0], h[:, 0]), fftconvolve(st[:, 1], h[:, 1])], 1)
    out = np.zeros_like(w); out[:len(st)] = st * (1 - wet)
    return out + w * wet


def env_ar(n, a, d):
    tt = np.arange(n) / SR
    return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-np.maximum(0, tt - a) / d)


# ---------------------------------------------------------------- SFX
def whoosh(dur=1.0, peak=0.55, f0=220, f1=3200, p0=-0.7, p1=0.7, seed=0):
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    x = r.standard_normal(n)
    f, t, Z = stft(x, SR, nperseg=1024, noverlap=768)
    u = t / dur
    bump = np.where(u < peak, (u / peak) ** 1.6, np.exp(-((u - peak) / (1 - peak)) * 2.2))
    fc = f0 * (f1 / f0) ** bump
    lf = np.log2(np.maximum(f, 20))[:, None]
    G = np.exp(-0.5 * ((lf - np.log2(fc)[None, :]) / 1.1) ** 2)
    _, y = istft(Z * G, SR, nperseg=1024, noverlap=768)
    y = y[:n]
    tt = np.arange(n) / SR / dur
    amp = np.where(tt < peak, (tt / peak) ** 2.2, np.exp(-((tt - peak) / (1 - peak)) * 3.5))
    y = y * amp
    y = y / (np.abs(y).max() + 1e-9)
    return reverb(pan(y, np.linspace(p0, p1, n)), rt=1.2, wet=0.22, seed=seed + 3)


NOTES = [880.0, 1046.5, 1318.5, 1760.0, 2093.0, 2637.0, 3520.0, 4186.0]  # la mineur


def shimmer(dur=2.2, density=36, bell=True, seed=0, bright=1.0):
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros((n, 2))
    tt = np.arange(n) / SR
    for _ in range(density):
        t0 = r.uniform(0, dur * 0.55)
        f = r.choice(NOTES[3:]) * 2 ** (r.uniform(-4, 4) / 1200)
        dec = r.uniform(0.07, 0.35)
        i0 = int(t0 * SR); m = n - i0
        tl = np.arange(m) / SR
        s = np.sin(2 * np.pi * f * tl) * np.exp(-tl / dec) * np.minimum(1, tl / 0.003) * r.uniform(0.3, 1.0)
        out[i0:] += pan(s, r.uniform(-0.8, 0.8))
    if bell:
        for f, a in [(880.0, .45), (1318.5, .35), (1760.0, .3), (1046.5, .25)]:
            for det in (-5, 5):
                ff = f * 2 ** (det / 1200)
                s = np.sin(2 * np.pi * ff * tt + r.uniform(0, 6)) * a * np.minimum(1, tt / 0.25) * np.exp(-tt / (dur * 0.45))
                out += pan(s, -0.35 if det < 0 else 0.35) * 0.5
    air = hp(r.standard_normal(n), 6500, 4) * np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 2 * 0.25 * bright
    out += pan(air, 0)
    out = out / (np.abs(out).max() + 1e-9)
    return reverb(out, rt=2.4, wet=0.38, lpf=9000, seed=seed + 11)


def impact(seed=0, sub=1.0, tail=3.0):
    r = np.random.default_rng(seed)
    n = int(1.8 * SR)
    tt = np.arange(n) / SR
    f = 32 + 38 * np.exp(-tt / 0.18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    boom = np.sin(ph) * np.exp(-tt / 0.55) * np.minimum(1, tt / 0.004) * sub
    body = lp(r.standard_normal(n), 220, 4) * np.exp(-tt / 0.09) * 2.2
    crack = bp(r.standard_normal(n), 900, 5000) * np.exp(-tt / 0.022) * 0.6
    y = np.tanh(1.6 * (boom + body + crack)) / np.tanh(1.6)
    st = pan(y, 0)
    return reverb(st, rt=tail, wet=0.35, lpf=4500, seed=seed + 21)


def reverse_swell(dur=0.9, seed=0):
    r = np.random.default_rng(seed)
    burst = np.zeros(int(0.05 * SR)); burst[:] = r.standard_normal(len(burst)) * np.hanning(len(burst))
    w = reverb(burst, rt=1.6, wet=1.0, lpf=7000, seed=seed + 5)
    w = w[::-1]
    n = int(dur * SR)
    w = w[-n:]
    w = w * (np.linspace(0, 1, n) ** 1.5)[:, None]
    return w / (np.abs(w).max() + 1e-9)


def ting(f=2637.0, seed=0, p=0.0):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / 0.08)) * np.exp(-tt / 0.32) * np.minimum(1, tt / 0.002)
    return reverb(pan(y / 1.35, p), rt=1.8, wet=0.35, lpf=10000, seed=seed + 31)


# ---------------------------------------------------------------- build
def place(bus, clip, t, gain_db=0.0):
    i0 = int(round(t * SR))
    if i0 < 0:
        clip = clip[-i0:]; i0 = 0
    m = min(len(clip), len(bus) - i0)
    if m > 0:
        bus[i0:i0 + m] += clip[:m] * db(gain_db)


def main(music_path, vo_path, out_path, stems_dir=None):
    # ---------- music (mono source) ----------
    mus = load(music_path)
    OFF, CUT, D = 1.0, 31.0, 71.694  # video t -> track t+OFF ; after CUT: track t+OFF+D
    t = np.arange(N) / SR
    idxA = ((t + OFF) * SR).astype(int)
    idxB = ((t + OFF + D) * SR).astype(int)
    idxA = np.clip(idxA, 0, len(mus) - 1); idxB = np.clip(idxB, 0, len(mus) - 1)
    xf = 0.06
    w = np.clip((t - (CUT - xf / 2)) / xf, 0, 1)
    music = mus[idxA] * np.cos(w * np.pi / 2) + mus[idxB] * np.sin(w * np.pi / 2)
    music *= np.clip(t / 0.35, 0, 1) ** 2  # fade-in
    fo = np.clip((t - 44.3) / 0.7, 0, 1)
    music *= np.cos(fo * np.pi / 2) ** 1.5  # fade-out final

    # ---------- voice-over ----------
    vo = load(vo_path)
    vo = hp(vo, 75)
    # compression douce
    e = np.sqrt(lp(vo ** 2, 25, 1).clip(0))
    lvl = 20 * np.log10(e + 1e-9)
    thr, ratio = -24.0, 2.6
    gr = np.where(lvl > thr, (lvl - thr) * (1 - 1 / ratio), 0)
    vo = vo * db(-gr)
    vo = vo / np.abs(vo).max() * db(-3)
    clips = [  # (src_in, src_out, video_start)
        (0.00, 5.85, 0.35),   # Il est des distinctions...
        (6.00, 8.42, 6.55),   # Aujourd'hui, Khombole est à l'honneur.
        (8.48, 16.52, 12.23),  # Monsieur Magueye Boye ... 2026.
        (16.55, 22.95, 22.30),  # Une consécration ...
        (23.00, 27.85, 28.70),  # Lauréat du Grand Prix ...
        (27.95, 33.07, 38.95),  # Félicitations ... une fierté pour le Sénégal.
    ]
    vobus = np.zeros(N)
    for a, b, start in clips:
        seg = vo[int(a * SR):int(b * SR)].copy()
        k = int(0.012 * SR)
        seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k)
        place(vobus, seg, start)
    vost = reverb(vobus, rt=0.9, wet=0.07, lpf=5000, seed=77)[:N]

    # ---------- ducking ----------
    act = np.sqrt(lp(vobus ** 2, 12, 1).clip(0))
    act = (act > db(-38)).astype(float)
    look = int(0.08 * SR)
    act = np.concatenate([act[look:], np.zeros(look)])
    g = np.zeros(N); a_att, a_rel = np.exp(-1 / (0.12 * SR)), np.exp(-1 / (0.5 * SR))
    s = 0.0
    for i in range(0, N, 48):  # contrôle tous les 1 ms
        x = act[i]
        s = x + (s - x) * (a_att ** 48 if x > s else a_rel ** 48)
        g[i:i + 48] = s
    duck = db(-8.0 * g)

    # niveaux
    vo_rms = np.sqrt(np.mean(vobus[np.abs(vobus) > db(-40)] ** 2))
    mu_rms = np.sqrt(np.mean(music[int(2 * SR):int(44 * SR)] ** 2))
    music_gain = (vo_rms / mu_rms) * db(-2.0)
    mus_st = np.stack([music, music], 1) * (music_gain * duck)[:, None]

    # ---------- SFX ----------
    sfx = np.zeros((N + 6 * SR, 2))
    R = 20 * np.log10(vo_rms)  # référence de niveau
    def S(clip, tm, rel_db):
        place(sfx, clip / (np.sqrt(np.mean(clip ** 2)) + 1e-9) * db(R), tm, rel_db)
    S(shimmer(2.6, 30, seed=1), 0.45, -17)
    S(whoosh(1.2, .6, 300, 2400, -0.4, 0.4, seed=2), 0.95, -24)
    S(shimmer(1.8, 22, bell=False, seed=3), 3.7, -22)
    S(whoosh(1.15, .5, 180, 3800, -0.9, 0.9, seed=4), 4.45, -14)
    S(whoosh(1.0, .6, 250, 2000, 0.3, -0.3, seed=5), 6.4, -25)
    S(reverse_swell(0.95, seed=6), 8.93 - 0.95, -19)
    S(impact(seed=7), 8.93, -9)
    S(shimmer(2.0, 30, seed=8), 9.75, -18)
    S(whoosh(1.1, .5, 200, 3000, 0.6, -0.8, seed=9), 10.85, -16)
    S(impact(seed=10, sub=0.6, tail=2.0), 12.3, -21)
    S(shimmer(1.6, 18, bell=False, seed=11), 13.6, -23)
    for k, tm in enumerate([15.6, 17.0, 18.4, 19.8]):
        S(ting([2637.0, 3136.0, 3520.0, 4186.0][k], seed=12 + k, p=-0.5), tm, -26)
    S(reverse_swell(0.6, seed=16), 22.12 - 0.6, -21)
    S(whoosh(0.9, .55, 200, 3500, -0.6, 0.6, seed=17), 21.6, -17)
    S(shimmer(3.0, 40, seed=18), 22.0, -16)
    S(whoosh(1.0, .55, 220, 1800, 0.2, -0.5, seed=19), 28.45, -24)
    S(impact(seed=20, sub=0.5, tail=2.2), 28.85, -22)
    S(shimmer(1.8, 24, bell=False, seed=21), 30.45, -23)
    S(whoosh(1.0, .55, 200, 3000, -0.7, 0.7, seed=22), 33.05, -17)
    S(shimmer(2.4, 28, seed=23), 33.5, -19)
    S(whoosh(1.0, .6, 200, 3200, 0.7, -0.7, seed=24), 38.3, -17)
    S(reverse_swell(0.8, seed=25), 39.05 - 0.8, -18)
    S(impact(seed=26), 39.05, -12)
    S(shimmer(2.6, 36, seed=27), 39.1, -17)
    S(shimmer(1.8, 22, bell=False, seed=28), 40.55, -22)
    S(shimmer(2.6, 30, seed=29), 42.25, -19)
    sfx = sfx[:N]
    fo2 = np.cos(np.clip((t - 44.2) / 0.8, 0, 1) * np.pi / 2)[:, None]

    mix = mus_st + vost + sfx * fo2
    mix[:int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))[:, None]
    mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    k = db(-3) / np.abs(mix).max()
    mix = mix * k
    sf.write(out_path, mix.astype(np.float32), SR, subtype='FLOAT')
    if stems_dir:
        for nm, st in [('music', mus_st), ('vo', vost), ('sfx', sfx * fo2)]:
            sf.write(f'{stems_dir}/{nm}.wav', (st * k).astype(np.float32), SR, subtype='FLOAT')
    print('music gain dB', 20 * np.log10(music_gain), 'vo rms dBFS', R)


if __name__ == '__main__':
    main(*sys.argv[1:5])
