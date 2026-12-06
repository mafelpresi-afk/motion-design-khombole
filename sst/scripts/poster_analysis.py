"""Analyse de l'affiche : zone utile (bandes floues de la capture d'écran), netteté, palette exacte."""
import sys, numpy as np, cv2
p = sys.argv[1]
im = cv2.imread(p); h, w = im.shape[:2]
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
lap = cv2.Laplacian(g, cv2.CV_32F)
row_sharp = np.abs(lap).mean(1)
print('rows sharpness (every 20px, first/last 160px):')
for y in list(range(0, 160, 10)) + list(range(h - 160, h, 10)): print(f'  y={y:4d} {row_sharp[y:y+10].mean():6.2f}')
# column check
col_sharp = np.abs(lap).mean(0); print('cols  x=0..20:', np.round(col_sharp[:20:4], 1), ' x=w-20..w:', np.round(col_sharp[-20::4], 1))
print('global sharpness (var Laplacian):', round(float(lap.var()), 1))
