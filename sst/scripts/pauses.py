"""Repère les pauses (≥ 0,18 s) dans un extrait de voix : ce sont les points de coupe propres.
Usage : python3 pauses.py <clip.mov> <t0> <t1>"""
import sys, subprocess, numpy as np
f, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
sr = 16000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-to', str(t1), '-i', f, '-vn', '-ac', '1', '-ar', str(sr),
                                  '-af', 'highpass=f=120,lowpass=f=4000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
hop = 160; win = 400
e = np.array([np.sqrt(np.mean(x[i:i + win] ** 2) + 1e-12) for i in range(0, len(x) - win, hop)])
db = 20 * np.log10(e + 1e-9); db = np.convolve(db, np.ones(5) / 5, 'same')
floor = np.percentile(db, 12); thr = floor + 0.35 * (np.percentile(db, 90) - floor)
v = db > thr; segs = []; i = 0
while i < len(v):
    if v[i]:
        j = i
        while j < len(v) and v[j]: j += 1
        segs.append([i, j]); i = j
    else: i += 1
m = []
for s in segs:
    if m and (s[0] - m[-1][1]) * hop / sr < 0.18: m[-1][1] = s[1]
    else: m.append(s)
m = [s for s in m if (s[1] - s[0]) * hop / sr > 0.1]
print(f'seuil {thr:.1f} dB (plancher {floor:.1f})')
for a, b in m: print(f'  voix {t0 + a * hop / sr:6.2f} – {t0 + b * hop / sr:6.2f}')
