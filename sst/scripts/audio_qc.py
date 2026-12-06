"""Contrôle audio par clip : sonie intégrée, crête, plancher de bruit, rapport voix/bruit estimé."""
import sys, glob, os, subprocess, re, numpy as np
for f in sorted(glob.glob(sys.argv[1] + '/*.mov')):
    b = os.path.basename(f)[:-4]
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]; P = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    w = 1600; r = np.array([np.sqrt(np.mean(x[i:i + w] ** 2)) + 1e-9 for i in range(0, len(x) - w, w)])
    db = 20 * np.log10(r); nf, sp = np.percentile(db, 10), np.percentile(db, 90)
    print(f'{b:26s} I={I:>6s} LUFS  crête={P:>6s} dB  bruit≈{nf:6.1f} dB  voix≈{sp:6.1f} dB  écart={sp-nf:5.1f} dB')
