"""Table du plan de montage (Markdown) à partir de edl_v1.json ou edl_v2.json."""
import json, sys
e = json.load(open(sys.argv[1]))
def tc(t):
    f = round((t % 1) * 30)
    s = int(t)
    if f == 30: s += 1; f = 0
    return f'{s // 60:02d}:{s % 60:02d}:{f:02d}'
ch = None; out = []
for p in e['plans']:
    if p['ch'] != ch:
        ch = p['ch']; out.append(f"\n### Chapitre {ch}\n")
        out.append('| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d\'entrée | Texte animé' + (' / sous-titre' if e.get('version') == 'V1' else '') + ' | Son | Effets sonores | Effets image |')
        out.append('|---|---|---|---|---|---|---|---|---|---|---|')
    fr = lambda x: f"{x:.2f}".replace('.', ',')
    nm = p['src'][13:] if p['src'].startswith('V_') else p['src']
    src = f"`{nm}` [{fr(p['in'])} → {fr(p['out'])}]" if p['src'] != 'carton' else 'Carton (affiche)'
    sp = f"{int(p['speed']*100)} %" if p.get('speed') else '—'
    cell = lambda s: (s or '—').replace('|', '/').replace('\n', ' ')
    out.append(f"| {p['n']} | {tc(p['t0'])} → {tc(p['t1'])} | {fr(p['t1']-p['t0'])} s | {src} | {sp} | {cell(p['label'])} | {cell(p['trans'])} | {cell(p['texte'])} | {cell(p['audio'])} | {cell(p['sfx'])} | {cell(p['fx'])} |")
print('\n'.join(out))
