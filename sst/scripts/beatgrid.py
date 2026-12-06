import sys, numpy as np, soundfile as sf
from scipy.signal import stft
x, sr = sf.read(sys.argv[1]); x = x.mean(1)
hop = 240; fps = sr/hop
f, t, Z = stft(x, sr, nperseg=2048, noverlap=2048-hop, boundary=None); mag = np.abs(Z)
def onset(m):
    L = np.log1p(100*m); fl = np.maximum(0, np.diff(L, axis=1)).sum(0); fl = np.concatenate([[0], fl])
    return (fl - np.convolve(fl, np.ones(100)/100, 'same')).clip(0)
full = onset(mag); kick = onset(mag[f < 120])
seg = slice(int(1.5*fps), int(116.5*fps))
best = None
for bpm in np.arange(86.0, 90.5, 0.01):
    per = 60/bpm*fps
    for ph in np.arange(0, per, 1.0):
        idx = np.round(np.arange(ph, len(full), per)).astype(int); idx = idx[(idx >= seg.start) & (idx < seg.stop)]
        s = full[idx].mean()
        if best is None or s > best[0]: best = (s, bpm, ph)
s, bpm, ph = best; per = 60/bpm
print(f'tempo {bpm:.2f} bpm, beat {per:.4f} s, bar(4) {4*per:.3f} s, first beat {ph/fps:.3f} s')
beats = np.arange(ph/fps, len(x)/sr, per)
# downbeat: which of 4 phases has strongest kick
sc = []
for k in range(4):
    bb = beats[k::4]; idx = (bb*fps).astype(int); idx = idx[idx < len(kick)]
    sc.append(kick[idx].mean())
d = int(np.argmax(sc)); print('kick per phase', np.round(sc, 3), '-> downbeat phase', d)
bars = beats[d::4]
print('bars (s):', ' '.join(f'{b:.2f}' for b in bars))
np.save(sys.argv[2], dict(bpm=bpm, beats=beats, bars=bars), allow_pickle=True)
