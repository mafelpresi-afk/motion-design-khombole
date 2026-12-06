"""Storyboard du plan de montage : une vignette par plan (image prise au milieu de l'extrait source,
corrigée avec la primaire du rush + le look SST), avec timecode final, durée, source et in/out.
Usage : python3 storyboard.py <edl.json> <sortie.jpg>"""
import sys, json, subprocess, numpy as np, cv2

edl = json.load(open(sys.argv[1]))
prim = {l.split('\t')[0]: l.split('\t')[1] for l in open('grading/primaires.tsv') if not l.startswith('#')}
P = cv2.imread('media/dropbox/photos/affiche_SST_crop.png')
TW, TH = 216, 384
NAVY = (0x57, 0x18, 0x07); GOLD = (0x6F, 0xD0, 0xE9)


def tc(t):
    return f'{int(t // 60):02d}:{t % 60:05.2f}'


def thumb(s):
    if s.get('src', '').startswith('V_'):
        k = s['src'][13:]
        f = f"media/dropbox/videos/{s['src']}.mov"
        t = (s['in'] + s['out']) / 2
        vf = ('transpose=1,' if s.get('rot') == 'cw' else '') + prim.get(k, 'null') + ',lut3d=grading/SST_Look_Navy_Gold.cube'
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f, '-frames:v', '1', '-vf', vf,
                              '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        im = cv2.imdecode(np.frombuffer(raw, np.uint8), 1)
        h, w = im.shape[:2]
        if w > h:  # plan horizontal : centré dans un cadre vertical bleu marine
            bg = np.full((TH, TW, 3), NAVY, np.uint8); r = cv2.resize(im, (TW, int(TW * h / w)))
            y = (TH - r.shape[0]) // 2; bg[y:y + r.shape[0]] = r; return bg
        return cv2.resize(im, (TW, TH))
    # carton graphique : zone d'affiche sur fond bleu marine
    bg = np.full((TH, TW, 3), NAVY, np.uint8)
    if 'zone' in s:
        x0, y0, x1, y1 = s['zone']; z = P[y0:y1, x0:x1]
        sc = min((TW - 16) / z.shape[1], (TH - 120) / z.shape[0]); r = cv2.resize(z, (int(z.shape[1] * sc), int(z.shape[0] * sc)))
        y = (TH - r.shape[0]) // 2; x = (TW - r.shape[1]) // 2; bg[y:y + r.shape[0], x:x + r.shape[1]] = r
    return bg


cards = []
for i, s in enumerate(edl['plans']):
    im = thumb(s)
    lab = np.full((112, TW, 3), (255, 255, 255), np.uint8)
    cv2.rectangle(lab, (0, 0), (TW, 26), NAVY, -1)
    cv2.putText(lab, f"{s['n']:>2}  {tc(s['t0'])}", (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.putText(lab, f"{s['t1'] - s['t0']:.2f}s", (TW - 62, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.5, GOLD, 1, cv2.LINE_AA)
    src = s['src'][13:] if s.get('src', '').startswith('V_') else s.get('src', 'carton')
    l2 = f"{src} [{s['in']:.2f}-{s['out']:.2f}]" if 'in' in s else src
    cv2.putText(lab, l2, (6, 46), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (40, 40, 40), 1, cv2.LINE_AA)
    words = s['label'].split(); line = ''; y = 66
    for w in words:
        if cv2.getTextSize(line + ' ' + w, cv2.FONT_HERSHEY_SIMPLEX, 0.4, 1)[0][0] > TW - 10:
            cv2.putText(lab, line.strip(), (6, y), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1, cv2.LINE_AA); y += 16; line = ''
        line += ' ' + w
    if y <= 106: cv2.putText(lab, line.strip(), (6, y), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1, cv2.LINE_AA)
    c = np.vstack([im, lab]); c = cv2.copyMakeBorder(c, 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=(230, 230, 230)); cards.append(c)
cols = 8; rows = []
for r in range(0, len(cards), cols):
    row = cards[r:r + cols]
    while len(row) < cols: row.append(np.full_like(cards[0], 230))
    rows.append(np.hstack(row))
cv2.imwrite(sys.argv[2], np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
print('storyboard :', len(cards), 'plans')
