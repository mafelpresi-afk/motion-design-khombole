"""Prérendu des plans vidéo de l'EDL en séquences JPEG 1080 × 1920 étalonnées (rendu final du 9:16).

Pour chaque plan vidéo : extrait exact du rush (in → out) + poignées de H images de chaque côté pour les transitions,
rotation si `rot`, stabilisation (vid.stab, 2 passes) si `stab`, arrêt sur image à `hold`, correction primaire du rush (grading/primaires.tsv),
look commun (LUT SST_Look_Navy_Gold.cube), ralenti par interpolation de mouvement (minterpolate, compensation de mouvement
bidirectionnelle) si speed < 1. Les zooms (poussées, recadrages), voiles et flous sont faits au compositing (render/index.html).

Usage (depuis sst/) : python3 scripts/prerender_shots.py edl_v1.json media/render/shots [n1 n2 ...]
       (V2 : python3 scripts/prerender_shots.py edl_v2.json media/render/shots_v2 ; rushes du lot 2 « IMG_xxxx » lus dans media/lot2/)
Sortie : <dossier>/sNN/f_0001.jpg … et <dossier>/manifest.json
L'image k (0-based) d'un plan correspond au temps du film t0 + (k - H) / 30.
"""
import sys, os, json, subprocess, shutil
from concurrent.futures import ProcessPoolExecutor

FPS = 30
H = 10                      # poignées (images) avant et après chaque plan
LUT = 'grading/SST_Look_Navy_Gold.cube'
TORGB = 'scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=gbrp'  # décodage Rec.709 explicite
MI = 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:scd=none'

prim = {l.split('\t')[0]: l.split('\t')[1] for l in open('grading/primaires.tsv') if not l.startswith('#')}


def dur_of(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames',
                        '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    return int(o.split(',')[0]) / FPS


def src_of(s):   # (fichier, clé de correction primaire) : lot 1 = V_05-12-2026_HH_MM_SS, lot 2 = IMG_xxxx
    if s['src'].startswith('IMG_'):
        return f"media/lot2/{s['src']}.mov", s['src']
    return f"media/dropbox/videos/{s['src']}.mov", s['src'][13:]


def job(s, outroot):
    n, sp = s['n'], s.get('speed', 1.0)
    src, key = src_of(s)
    nout = round((s['t1'] - s['t0']) * FPS)
    total = nout + 2 * H
    D = dur_of(src)
    a = s['in'] - H * sp / FPS
    b = s['in'] + (nout + H) * sp / FPS + 2 / FPS   # marge d'une image pour l'interpolation
    pad0 = max(0, round(-a * FPS / sp)) if a < 0 else 0
    a = max(0.0, a); b = min(D, b)
    if 'hold' in s: b = min(b, s['hold'] + 0.5 / FPS)   # arrêt sur image : la dernière image est répétée (tpad)
    d = f'{outroot}/s{n:02d}'
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    pre = ('transpose=1,' if s.get('rot') == 'cw' else '')
    chain = [TORGB]
    if s.get('rot') == 'cw':
        chain.insert(0, 'transpose=1')
    if s.get('stab'):
        trf = f'{d}/stab.trf'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-t', f'{b - a:.4f}', '-i', src, '-vf',
                        pre + f'vidstabdetect=shakiness=8:accuracy=15:stepsize=6:result={trf}', '-f', 'null', '-'], check=True)
        chain.insert(len(chain) - 1, f'vidstabtransform=input={trf}:smoothing=20:optzoom=1:zoomspeed=0.2:interpol=bicubic:crop=black')  # avant la conversion RVB
    chain += [prim.get(key, 'null'), f'lut3d={LUT}:interp=tetrahedral']
    if sp < 1.0:
        chain += [f'setpts={1 / sp:.6f}*PTS', MI]
    chain.append(f'tpad=start={pad0}:start_mode=clone:stop={total}:stop_mode=clone')
    chain.append('scale=1080:1920:flags=lanczos,format=yuvj444p')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-t', f'{b - a:.4f}', '-i', src, '-an',
           '-vf', ','.join(chain), '-frames:v', str(total), '-q:v', '2', f'{d}/f_%04d.jpg']
    subprocess.run(cmd, check=True)
    got = len([f for f in os.listdir(d) if f.endswith('.jpg')])
    return n, {'dir': f's{n:02d}', 'H': H, 'count': got, 'need': total, 'pad0': pad0}


if __name__ == '__main__':
    edl = json.load(open(sys.argv[1])); outroot = sys.argv[2]
    only = set(map(int, sys.argv[3:]))
    os.makedirs(outroot, exist_ok=True)
    shots = [s for s in edl['plans'] if s.get('src', '').startswith(('V_', 'IMG_')) and (not only or s['n'] in only)]
    mf = f'{outroot}/manifest.json'
    man = json.load(open(mf)) if os.path.exists(mf) else {}
    # les ralentis (les plus longs) d'abord
    shots.sort(key=lambda s: s.get('speed', 1.0))
    with ProcessPoolExecutor(4) as ex:
        for n, info in ex.map(job, shots, [outroot] * len(shots)):
            man[str(n)] = info
            print(f"plan {n:2d} : {info['count']}/{info['need']} images", flush=True)
    json.dump(dict(sorted(man.items(), key=lambda kv: int(kv[0]))), open(mf, 'w'), indent=1)
