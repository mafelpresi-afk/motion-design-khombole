"""Qualité d'image seconde par seconde : netteté (Laplacien), mouvement de caméra (corrélation de phase),
exposition (luma moyenne, % hautes lumières brûlées), dominante couleur (Lab a*, b*).
Usage : python3 video_qc.py <dossier_videos> <sortie.json>"""
import sys, glob, os, json, subprocess, numpy as np, cv2
res = {}
for f in sorted(glob.glob(sys.argv[1] + '/*.mov')):
    b = os.path.basename(f)[:-4]
    pr = json.load(open(f[:-4] + '.probe.json'))
    v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]
    rot = any('rotation' in sd and abs(sd['rotation']) == 90 for sd in v.get('side_data_list', []))
    W, H = (270, 480) if rot else (480, 270)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'fps=10,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    rows = []; prev = None
    for i, im in enumerate(fr):
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
        sharp = cv2.Laplacian(g, cv2.CV_32F).var()
        mot = 0.0
        if prev is not None:
            (dx, dy), _ = cv2.phaseCorrelate(prev, g, cv2.createHanningWindow(g.shape[::-1], cv2.CV_32F)); mot = float(np.hypot(dx, dy))
        prev = g
        lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
        rows.append((sharp, mot, g.mean(), (g > 250).mean() * 100, lab[..., 1].mean() - 128, lab[..., 2].mean() - 128))
    a = np.array(rows); sec = []
    for s in range(int(np.ceil(len(a) / 10))):
        c = a[s * 10:(s + 1) * 10]
        sec.append(dict(t=s, sharp=round(float(np.median(c[:, 0])), 1), motion=round(float(np.mean(c[:, 1])), 2),
                        luma=round(float(c[:, 2].mean()), 1), clip=round(float(c[:, 3].mean()), 2), a=round(float(c[:, 4].mean()), 1), b=round(float(c[:, 5].mean()), 1)))
    res[b] = sec
    sh = [x['sharp'] for x in sec]; mo = [x['motion'] for x in sec]
    print(f"{b:26s} netteté méd={np.median(sh):6.0f} (min {min(sh):5.0f})  mouvement moy={np.mean(mo):5.2f} px/img (max {max(mo):5.2f})  "
          f"luma={np.mean([x['luma'] for x in sec]):5.1f}  brûlé={np.mean([x['clip'] for x in sec]):4.1f}%  a*={np.mean([x['a'] for x in sec]):+4.1f} b*={np.mean([x['b'] for x in sec]):+4.1f}")
json.dump(res, open(sys.argv[2], 'w'), indent=0)
