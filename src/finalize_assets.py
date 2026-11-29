"""Finalise les calques image utilisés par l'animation (à partir des sorties de key.py, trophy2.py, bgplate.py)."""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter
SP, OUT = sys.argv[1], sys.argv[2]
p = Image.open(SP + '/img/people_cut.png')
a = np.asarray(p)[..., 3]
ys, xs = np.where(a > 8)
x0, y0 = max(0, xs.min() - 6), max(0, ys.min() - 6)
p = p.crop((x0, y0, p.size[0], p.size[1]))  # garde les bords coupés droite/bas intacts
p.save(OUT + '/people.png')
print('people', p.size, 'trim', x0, y0)
# halo doré (silhouette floutée) pour le rim-light
al = np.asarray(p)[..., 3].astype(np.float32) / 255
pad = 120
big = np.zeros((al.shape[0] + 2 * pad, al.shape[1] + 2 * pad), np.float32)
big[pad:pad + al.shape[0], pad:pad + al.shape[1]] = al
g = cv2.GaussianBlur(big, (0, 0), 28)
g = np.clip(g * 1.6, 0, 1)
rgba = np.dstack([np.full_like(g, 240), np.full_like(g, 196), np.full_like(g, 90), g * 255]).astype(np.uint8)
Image.fromarray(rgba, 'RGBA').save(OUT + '/people_glow.png')
# trophée
Image.open(SP + '/img/trophy_up.png').save(OUT + '/trophy.png')
# fond hôtel de ville
bg = Image.open(SP + '/img/bg_plate.png'); bg = bg.crop((0, 0, bg.size[0], bg.size[1] - 18)); bg.save(OUT + '/hotel_de_ville.jpg', quality=92)
# grain
rng = np.random.default_rng(7)
n = rng.normal(128, 40, (512, 512)).clip(0, 255).astype(np.uint8)
Image.fromarray(n, 'L').save(OUT + '/grain.png')
# sprite de particule dorée
S = 64; yy, xx = np.mgrid[0:S, 0:S]; d = np.sqrt((xx - S / 2 + .5) ** 2 + (yy - S / 2 + .5) ** 2) / (S / 2)
core = np.exp(-(d / 0.18) ** 2); halo = np.exp(-(d / 0.55) ** 2) * 0.35
al2 = np.clip(core + halo, 0, 1)
spr = np.dstack([np.full_like(al2, 255), np.full_like(al2, 225), np.full_like(al2, 150), al2 * 255]).astype(np.uint8)
Image.fromarray(spr, 'RGBA').save(OUT + '/spark.png')
# bokeh
S = 128; yy, xx = np.mgrid[0:S, 0:S]; d = np.sqrt((xx - S / 2 + .5) ** 2 + (yy - S / 2 + .5) ** 2) / (S / 2)
bk = np.clip((1 - d) / 0.12, 0, 1) * (0.55 + 0.45 * d ** 3)
spr = np.dstack([np.full_like(bk, 250), np.full_like(bk, 215), np.full_like(bk, 130), bk * 255]).astype(np.uint8)
Image.fromarray(spr, 'RGBA').filter(ImageFilter.GaussianBlur(2.5)).save(OUT + '/bokeh.png')
