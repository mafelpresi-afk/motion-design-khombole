"""Vidéo de validation des extraits parlés (SB) : image étalonnée, voix nettoyée, sous-titre proposé et étiquette.
Usage : python3 soundbite_preview.py <sortie.mp4>"""
import sys, subprocess, os
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
prim = {l.split('\t')[0]: l.split('\t')[1] for l in open('grading/primaires.tsv') if not l.startswith('#')}
SB = [
 ('SB1a', '17_23_28', 6.50, 9.10, 'Organisatrice - mot de bienvenue', "Et tout d'abord, je vous remercie."),
 ('SB1b', '17_23_28', 29.60, 32.40, 'Organisatrice - mot de bienvenue', 'Nous vous remercions pour votre présence.'),
 ('SB2', '17_30_32', 3.75, 10.05, 'Dr Ndèye Khoudia Ndiaye (A VALIDER)', '(...) des problèmes de peau,\ndes allergies, des plaies (...)'),
 ('SB3', '17_26_23', 0.00, 9.30, 'Dr Ndèye Khoudia Ndiaye (A VALIDER)', "(...) d'avoir accepté mon invitation :\nM. Folly, qui est kinésithérapeute,\net Dr Gueye, qui est aussi mon promotionnaire."),
 ('SB4', '17_53_44', 8.70, 16.70, 'Maîtresse de cérémonie', 'Nous allons donner la parole à Docteur Gueye,\npharmacien, coach et écrivain.\nIl va nous parler de la gestion du stress.'),
 ('SB5', '17_54_40', 2.60, 5.95, 'Une participante', 'Je vous remercie pour cette initiative.'),
]
tmp = 'media/analysis/soundbites'; parts = []
for name, k, a, b, who, txt in SB:
    open(f'{tmp}/{name}_who.txt', 'w').write(f'{name} · {k} [{a:.2f}-{b:.2f}] · {who}')
    open(f'{tmp}/{name}_sub.txt', 'w').write(txt)
    vf = (f"{prim[k]},lut3d=grading/SST_Look_Navy_Gold.cube,scale=540:960,"
          f"drawbox=x=0:y=0:w=iw:h=54:color=0x071857@0.9:t=fill,"
          f"drawtext=fontfile={FONT}:textfile={tmp}/{name}_who.txt:x=12:y=18:fontsize=13:fontcolor=0xE9D06F,"
          f"drawtext=fontfile={FONT}:textfile={tmp}/{name}_sub.txt:x=(w-text_w)/2:y=h-200:fontsize=18:fontcolor=white:"
          f"line_spacing=8:box=1:boxcolor=0x071857@0.75:boxborderw=12")
    af = 'highpass=f=90,afftdn=nr=10:nf=-40,acompressor=threshold=-24dB:ratio=3:attack=10:release=150,loudnorm=I=-16:TP=-1.5'
    out = f'{tmp}/{name}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', f'media/dropbox/videos/V_05-12-2026_{k}.mov',
                    '-vf', vf, '-af', af, '-r', '30', '-c:v', 'libx264', '-crf', '23', '-preset', 'fast', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', out], check=True)
open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c', 'copy', '-movflags', '+faststart', sys.argv[1]], check=True)
print('ok', sys.argv[1])
