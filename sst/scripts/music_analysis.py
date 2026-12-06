import sys, numpy as np, soundfile as sf
from scipy.signal import stft, find_peaks
x, sr = sf.read(sys.argv[1]); x = x.mean(1) if x.ndim > 1 else x
hop = 480  # 10 ms @48k
f, t, Z = stft(x, sr, nperseg=2048, noverlap=2048 - hop, boundary=None)
mag = np.abs(Z); fps = sr / hop
# onset strength (spectral flux, log)
L = np.log1p(100 * mag)
flux = np.maximum(0, np.diff(L, axis=1)).sum(0); flux = np.concatenate([[0], flux])
flux = (flux - np.convolve(flux, np.ones(50) / 50, 'same')).clip(0)
# tempo by autocorrelation (60-180 bpm)
ac = np.correlate(flux, flux, 'full')[len(flux) - 1:]
lags = np.arange(len(ac)) / fps
rng = (lags > 60 / 180) & (lags < 60 / 60)
cand = np.argsort(ac * rng)[::-1][:6]
print('tempo candidates (bpm):', [round(60 / lags[c], 2) for c in cand])
per = lags[cand[0]]
# beat phase: best offset
P = int(round(per * fps)); best = max(range(P), key=lambda o: flux[o::P].sum())
beats = np.arange(best, len(flux), per * fps) / fps
print('beat period %.4f s (%.2f bpm), first beat %.3f s' % (per, 60 / per, beats[0]))
# RMS curve per second + spectral centroid + low/high band
rms = np.array([np.sqrt(np.mean(x[int(i * sr):int((i + 1) * sr)] ** 2)) for i in range(int(len(x) / sr))])
cent = (f[:, None] * mag).sum(0) / (mag.sum(0) + 1e-9)
low = mag[(f < 150)].sum(0); high = mag[(f > 4000)].sum(0)
print('\nsec  RMSdB  centroid  low  high')
for s in range(len(rms)):
    a, b = int(s * fps), int((s + 1) * fps)
    print(f'{s:4d} {20*np.log10(rms[s]+1e-9):6.1f} {cent[a:b].mean():7.0f} {20*np.log10(low[a:b].mean()+1e-9):5.1f} {20*np.log10(high[a:b].mean()+1e-9):5.1f}')
# novelty-based section boundaries (chroma + band energies, checkerboard kernel)
freqs = f[1:]; pc = np.round(12 * np.log2(np.maximum(freqs, 1) / 440.0)) % 12
ch = np.stack([mag[1:][pc == k].sum(0) for k in range(12)]); ch /= np.linalg.norm(ch, axis=0, keepdims=True) + 1e-9
bands = np.logspace(np.log10(40), np.log10(16000), 21)
be = np.stack([np.log1p(mag[(f >= bands[i]) & (f < bands[i + 1])].sum(0)) for i in range(20)])
be = (be - be.mean(1, keepdims=True)) / (be.std(1, keepdims=True) + 1e-9)
feat = np.vstack([ch * 2, be * 0.5])
# downsample to 4 fps
k = int(fps / 4); n = feat.shape[1] // k
F = feat[:, :n * k].reshape(feat.shape[0], n, k).mean(2)
F /= np.linalg.norm(F, axis=0, keepdims=True) + 1e-9
S = F.T @ F
W = 16; g = np.outer(np.hanning(2 * W), np.hanning(2 * W)); sgn = np.ones((2 * W, 2 * W)); sgn[:W, W:] = -1; sgn[W:, :W] = -1; K = g * sgn
nov = np.array([(S[i - W:i + W, i - W:i + W] * K).sum() if W <= i < n - W else 0 for i in range(n)])
pk, _ = find_peaks(nov, distance=20, prominence=np.std(nov) * 0.6)
print('\nsection boundaries (s):', [round(p / 4, 2) for p in pk])
np.save(sys.argv[2], beats)
