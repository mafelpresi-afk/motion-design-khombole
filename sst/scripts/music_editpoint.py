"""Cherche les coupes musicales invisibles : paires de temps forts (mesures) A -> B (B > A) dont le contexte
chroma + timbre est le plus semblable, pour raccourcir le morceau de N mesures sans que ça s'entende.
Usage : python3 music_editpoint.py <musique.wav> <grid.npy>"""
import sys, numpy as np, soundfile as sf
from scipy.signal import stft
x, sr = sf.read(sys.argv[1]); x = x.mean(1)
g = np.load(sys.argv[2], allow_pickle=True).item(); bars = g['bars']
hop = 480; f, t, Z = stft(x, sr, nperseg=4096, noverlap=4096 - hop, boundary=None); mag = np.abs(Z); fps = sr / hop
pc = np.round(12 * np.log2(np.maximum(f[1:], 1) / 440.0)) % 12
ch = np.stack([mag[1:][pc == k].sum(0) for k in range(12)]); ch /= np.linalg.norm(ch, axis=0, keepdims=True) + 1e-9
bands = np.logspace(np.log10(40), np.log10(16000), 25)
be = np.stack([np.log1p(mag[(f >= bands[i]) & (f < bands[i + 1])].sum(0)) for i in range(24)])
be = (be - be.mean(1, keepdims=True)) / (be.std(1, keepdims=True) + 1e-9)
feat = np.vstack([ch * 3, be * 0.5])
def ctx(tc, L=1.4):
    a, b = int((tc - L) * fps), int((tc + L) * fps); return feat[:, a:b]
def sim(a, b):
    A, B = ctx(a), ctx(b); n = min(A.shape[1], B.shape[1]); A, B = A[:, :n], B[:, :n]
    return float(((A * B).sum(0) / (np.linalg.norm(A, axis=0) * np.linalg.norm(B, axis=0) + 1e-9)).mean())
res = []
for i, a in enumerate(bars):
    for j, b in enumerate(bars):
        if j - i in (8, 16) and a > 8 and b < 112.5: res.append((sim(a, b), j - i, a, b))
res.sort(reverse=True)
print('meilleures coupes (similarité, mesures retirées, de -> vers, durée finale ≈ 118.5 - écart):')
for s, n, a, b in res[:12]: print(f'  {s:.3f}  -{n} mesures  {a:6.2f} s -> {b:6.2f} s   durée finale ≈ {118.5-(b-a):5.1f} s')
