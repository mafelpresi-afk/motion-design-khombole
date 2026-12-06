"""Génère le LUT créatif « SST » (.cube 33 points) : contraste doux en S, noirs teintés bleu marine (#071857),
hautes lumières légèrement dorées (#E9D06F), saturation +8 % avec protection des tons chair.
À appliquer APRÈS la correction primaire (balance des blancs, exposition) de chaque plan."""
import numpy as np, sys
N = 33; out = sys.argv[1]
g = np.linspace(0, 1, N)
def scurve(x, k=0.18):  # S doux autour de 0.45
    return np.clip(x + k * (x - 0.45) * (1 - x) * x * 4 * (x < 0.45) * -1 + k * (x - 0.45) * x * (1 - x) * 4 * (x >= 0.45), 0, 1)
navy = np.array([0x07, 0x18, 0x57]) / 255.0; gold = np.array([0xE9, 0xD0, 0x6F]) / 255.0
lines = [f'TITLE "SST_Look_Navy_Gold"', f'LUT_3D_SIZE {N}', 'DOMAIN_MIN 0 0 0', 'DOMAIN_MAX 1 1 1']
for b in g:
    for gg in g:
        for r in g:
            c = np.array([r, gg, b])
            c = scurve(c)
            L = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
            sh = np.clip(1 - L / 0.35, 0, 1) ** 2 * 0.10      # teinte des ombres
            hi = np.clip((L - 0.65) / 0.35, 0, 1) ** 2 * 0.06  # teinte des hautes lumières
            c = c * (1 - sh) + (navy + (c - L) * 0.6 + L * 0.4) * sh
            c = c * (1 - hi) + gold * L * hi / max(gold.mean(), 1e-6) * 0.9 + c * hi * 0.1
            # saturation +8 % sauf tons chair (teinte 10–50°)
            mx, mn = c.max(), c.min(); hue = 0.0
            if mx - mn > 1e-6:
                if mx == c[0]: hue = (60 * ((c[1] - c[2]) / (mx - mn)) + 360) % 360
                elif mx == c[1]: hue = 60 * ((c[2] - c[0]) / (mx - mn)) + 120
                else: hue = 60 * ((c[0] - c[1]) / (mx - mn)) + 240
            skin = 1.0 if 10 <= hue <= 50 else 0.0
            s = 1.08 - 0.06 * skin
            L2 = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
            c = np.clip(L2 + (c - L2) * s, 0, 1)
            lines.append(f'{c[0]:.6f} {c[1]:.6f} {c[2]:.6f}')
open(out, 'w').write('\n'.join(lines) + '\n'); print('écrit', out, len(lines) - 4, 'entrées')
