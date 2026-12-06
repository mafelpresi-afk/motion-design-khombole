"""Storyboard V2 tiré des images finales rendues (habillage compris) : une vignette par plan, prise au milieu du plan,
avec numéro, timecode final, durée et source.
Usage : python3 scripts/storyboard_frames.py <edl.json> <dossier_frames> <fps> <sortie.jpg>"""
import sys, json, cv2, numpy as np

edl = json.load(open(sys.argv[1])); FR = sys.argv[2]; FPS = float(sys.argv[3]); OUT = sys.argv[4]
TW, TH, COLS, LAB = 216, 384, 8, 58
NAVY = (0x57, 0x18, 0x07); GOLD = (0x6F, 0xD0, 0xE9); WHITE = (245, 245, 245)


def tc(t):
    return f'{int(t // 60):02d}:{t % 60:05.2f}'


P = edl['plans']; rows = (len(P) + COLS - 1) // COLS
sheet = np.full((rows * (TH + LAB) + 20, COLS * TW + (COLS + 1) * 10, 3), NAVY, np.uint8)
for i, s in enumerate(P):
    t = (s['t0'] + s['t1']) / 2; f = int(round(t * FPS))
    im = cv2.imread(f'{FR}/f_{f:05d}.jpg')
    if im is None:
        im = np.zeros((TH, TW, 3), np.uint8)
    im = cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA)
    r, c = divmod(i, COLS); x = 10 + c * (TW + 10); y = 10 + r * (TH + LAB)
    sheet[y:y + TH, x:x + TW] = im
    src = s.get('src') or s.get('label', '')
    src = src[13:] if src.startswith('V_') else src
    cv2.putText(sheet, f"{s['n']:02d}  {tc(s['t0'])}  {s['t1'] - s['t0']:.2f}s", (x + 2, y + TH + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.45, GOLD, 1, cv2.LINE_AA)
    cv2.putText(sheet, src[:30], (x + 2, y + TH + 42), cv2.FONT_HERSHEY_SIMPLEX, 0.4, WHITE, 1, cv2.LINE_AA)
cv2.imwrite(OUT, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
print(OUT, sheet.shape)
