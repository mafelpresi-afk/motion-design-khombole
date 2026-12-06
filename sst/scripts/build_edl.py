"""Plan de montage V1 de l'aftermovie SST (master 9:16, 1080x1920, 30 i/s, 1 min 36 s), calé sur la grille
de l'hymne JOJ raccourci (87,04 BPM, mesure = 2,757 s, coupe musicale 32,13 s -> 54,19 s).
Écrit edl_v1.json (source unique pour le storyboard, le document de plan et le rendu)."""
import json

V = 'V_05-12-2026_'
Z = {'logo': (40, 15, 660, 175), 'sst': (280, 185, 660, 285), 'formation': (25, 270, 680, 470), 'themes': (85, 470, 600, 735),
     'ndiaye': (700, 0, 1284, 700), 'gueye': (10, 760, 640, 1190), 'folly': (650, 760, 1280, 1190), 'infos': (25, 1190, 1262, 1330),
     'slogan': (200, 1330, 1000, 1480), 'pied': (900, 1480, 1270, 1570), 'all': (0, 0, 1284, 1606)}
P = []


def add(ch, t0, t1, label, src=None, i=None, speed=1.0, zone=None, trans='Cut sur le temps', texte='', audio='', sfx='', fx='', **extra):
    d = dict(n=len(P) + 1, ch=ch, t0=round(t0, 2), t1=round(t1, 2), label=label, trans=trans, texte=texte, audio=audio, sfx=sfx, fx=fx, **extra)
    if src:
        d.update(src=V + src, speed=speed, **{'in': round(i, 2), 'out': round(i + (t1 - t0) * speed, 2)})
    else:
        d['src'] = 'carton'
        if zone: d['zone'] = Z[zone]
    P.append(d)


C1, C2, C3, C4, C5, C6 = ('1 · Intro affiche', '2 · Accueil et installation', '3 · Dr Ndèye Khoudia Ndiaye',
                          '4 · Dr Gueye et M. Folly', '5 · Formation, échanges, moments collectifs', '6 · Conclusion')
# ---------------- 1. INTRO AFFICHE ----------------
add(C1, 0.00, 1.80, 'Noir bleu marine, filet doré qui dessine la vague', zone=None, trans='Ouverture au noir',
    texte='—', audio='Hymne 0:00 (attaque)', sfx='Montée de souffle 0→1,8 s (−24 dB), scintillement doré à 1,2 s',
    fx='Fond #071857 + grain 3 %. Filet or #E9D06F (courbe de la vague de l\'affiche) tracé de 0,3 à 1,6 s, particules dorées')
add(C1, 1.80, 4.56, 'Affiche : logo Alliance et partenariat SST', zone='logo', trans='Volet en vague rouge et bleu marine (12 images) sur le 1er temps fort',
    texte='(texte de l\'affiche)', audio='Hymne', sfx='Impact doux à 1,80 (−18 dB)',
    fx='Affiche ×1,35 → ×1,25 centrée sur zones 1–2, fond : affiche floutée 40 px assombrie 50 %')
add(C1, 4.56, 7.32, '« Formation » et les 3 thèmes', zone='themes', trans='Flash blanc 2 images + flou de filé',
    texte='Pulsation des pastilles sur les temps : 5,25 Hygiène · 5,94 Santé de la femme · 6,63 Gestion du stress', audio='Hymne',
    sfx='3 « tics » cristallins sur 5,25 / 5,94 / 6,63 (−26 dB)', fx='Panoramique vertical de « Formation » vers les thèmes, ×1,4 maximum, halo or sur chaque pastille')
add(C1, 7.32, 10.08, 'Triptyque des 3 intervenants (portraits de l\'affiche)', zone='ndiaye', trans='3 entrées latérales sur 7,32 / 8,01 / 8,70',
    texte='Dr Ndèye Khoudia Ndiaye · Dr Gueye Mame Cheikh · M. Folly (cartouches de l\'affiche)', audio='Hymne',
    sfx='3 souffles courts (−24 dB)', fx='3 bandes de 1080×640 : bande bleu roi (Ndiaye), bleu clair (Gueye), verte (Folly), poussée 100→104 %')
add(C1, 10.08, 12.83, 'Affiche entière + titre « SANTÉ SANS TABOU — Retour en images »', zone='all', trans='Dézoom',
    texte='Haut : SANTÉ SANS TABOU (Montserrat ExtraBold 78 px, blanc, interlettrage +120) / « Retour en images » (Dancing Script 64 px, or). '
          'Bas : Samedi 5 décembre 2026 · Thiès (Montserrat SemiBold 34 px)', audio='Hymne', sfx='Scintillement à 10,08 (−22 dB) ; souffle à 12,50 (−20 dB)',
    fx='Affiche largeur 1080, lueur sur la barre d\'infos ; sortie par volet en vague 12,50→12,83')
# ---------------- 2. ACCUEIL ----------------
add(C2, 12.83, 15.59, 'Plan large du fond de salle, kakémono Alliance', '17_32_51', 0.20, trans='Volet en vague (fin)',
    texte='Bas gauche 13,20–15,30 : « École Performic · Thiès » + filet or', audio='Ambiance salle −32 dB sous l\'hymne', fx='Poussée 100→108 %')
add(C2, 15.59, 17.66, 'Programme imprimé de la formation', '17_33_18', 1.80, texte='—', audio='Hymne', fx='Stabilisation + poussée 100→110 %')
add(C2, 17.66, 19.04, 'Participante attentive (foulard rose)', '17_29_11', 0.40,
    audio='Décalage audio (J-cut) : la voix de SB1 démarre à 18,50', fx='—')
add(C2, 19.04, 21.11, 'Mot de bienvenue : l\'organisatrice', '17_23_28', 7.17,
    texte='Sous-titre : « Et tout d\'abord, je vous remercie. » · Synthé 19,30–21,00 : « Mot de bienvenue » / [Nom], Alliance des Entrepreneures de Thiès',
    audio='SB1a 17_23_28 [6,63–8,94] placé à 18,50 (synchro) · hymne baissé de −15 dB', fx='—')
add(C2, 21.11, 23.86, 'Organisatrice (suite), recadrée', '17_23_28', 29.60, trans='Coupe franche dans le même plan masquée par un recadrage ×1,15',
    texte='Sous-titre : « Nous vous remercions pour votre présence. »', audio='SB1b 17_23_28 [29,74–32,25] (synchro) · l\'hymne remonte à 23,6',
    fx='Recadrage ×1,15')
# ---------------- 3. DR NDIAYE ----------------
add(C3, 23.86, 26.62, 'Dr Ndiaye en plan large devant sa diapositive', '17_30_17', 0.00, trans='Flash doré 2 images + reflet lumineux',
    texte='Synthé 24,20–29,30 : « Dr Ndèye Khoudia Ndiaye » (Montserrat Bold Italic 52) / « Pharmacienne · Coach en santé et bien-être » (or) + pastille « Présentation »',
    audio='Hymne plein', sfx='Bruissement doux (−24 dB)')
add(C3, 26.62, 29.38, 'Dr Ndiaye au micro (début de SB2)', '17_30_32', 3.75,
    texte='Sous-titres SB2 (texte à valider)', audio='SB2 17_30_32 [3,75–10,05] en continu de 26,62 à 32,92 · hymne −15 dB (la coupe musicale de 32,13 est masquée sous la voix)')
add(C3, 29.38, 30.76, 'Plan de coupe : participante en gilet vert', '17_29_39', 0.00, audio='SB2 continue (L-cut)')
add(C3, 30.76, 32.92, 'Dr Ndiaye au micro (fin de SB2)', '17_30_32', 7.89, audio='SB2 (synchro)')
add(C3, 32.92, 35.82, 'Dr Ndiaye en pied, geste vers l\'écran', '17_43_02', 0.10, audio='Hymne remonte · voix en direct −30 dB')
add(C3, 35.82, 37.65, 'Participante attentive', '17_29_11', 2.40, audio='Hymne')
add(C3, 37.65, 40.41, 'Dr Ndiaye, gros plan souriant', '17_26_23', 9.00, audio='Hymne · voix en direct −30 dB')
add(C3, 40.41, 43.17, 'Dr Ndiaye au micro, plan moyen', '17_30_32', 14.20, audio='Hymne')
add(C3, 43.17, 45.92, 'Ralenti : de la salle vers l\'estrade', '17_32_51', 4.00, speed=0.5, audio='Hymne',
    fx='Ralenti 50 % par interpolation de mouvement (optical flow)')
# ---------------- 4. INTERVENANTS ----------------
add(C4, 45.92, 47.30, 'Plan de coupe pendant que la voix de Dr Ndiaye remercie ses intervenants', '17_43_02', 21.35, speed=0.5, trans='Volet en vague',
    texte='Sous-titre : « …d\'avoir accepté mon invitation : »', audio='SB3 17_26_23 [0,00–9,24] placé de 45,92 à 55,16 · hymne −15 dB',
    fx='Ralenti 50 %. On évite l\'image de 17_26_23 entre 0 et 2,5 s, où le vidéoprojecteur teinte Dr Ndiaye en vert : seule sa voix est utilisée')
add(C4, 47.30, 48.68, 'M. Folly (chemise à motifs) et Dr Gueye (boubou blanc) à la table des intervenants', '17_23_28', 26.55, speed=0.5,
    hold=27.00, texte='Étiquettes : « M. Folly » · « Dr Gueye » (identification confirmée par la production)',
    audio='SB3 continue (plan de coupe : ils ne parlent pas)',
    fx='Contrechamp filé pendant le mot de bienvenue : ralenti 50 % puis arrêt sur image à 27,00 (seul passage net, 0,4 s) ; poussée 106→116 %')
add(C4, 48.68, 51.44, 'Carte M. Folly (portrait de l\'affiche)', zone='folly', trans='Entrée latérale verte',
    texte='« M. Folly » / « Kinésithérapeute » + pastille « Rééducation périnéale » · sous-titre SB3 : « Monsieur Folly, qui est kinésithérapeute… » (à valider)',
    audio='SB3 continue (sa voix présente M. Folly)', fx='Fond vert #2C6128 → #8BBD3D, poussée 100→106 %')
add(C4, 51.44, 55.30, 'Carte Dr Gueye (portrait de l\'affiche)', zone='gueye', trans='Entrée latérale bleue',
    texte='« Dr Gueye Mame Cheikh » / « Pharmacien, écrivain, coach en développement personnel et art oratoire » · sous-titre : « …et Dr Gueye, qui est aussi mon promotionnaire. » (à valider)',
    audio='SB3 se termine à 55,16', fx='Fond bleu #102A84 → #477FE9')
add(C4, 55.30, 59.71, 'La maîtresse de cérémonie annonce Dr Gueye', '17_53_44', 8.70,
    texte='Synthé : « Maîtresse de cérémonie » / [Nom] · sous-titre : « Nous allons donner la parole à Docteur Gueye, pharmacien, coach et écrivain. »',
    audio='SB4 17_53_44 [8,70–16,70] placé de 55,30 à 63,30 · hymne −15 dB')
add(C4, 59.71, 63.30, 'Dr Gueye, micro en main (portrait au ralenti)', '17_54_21', 0.00, speed=0.5,
    texte='Synthé : « Dr Gueye Mame Cheikh » / « Pharmacien · Écrivain · Coach » + pastille « Gestion du stress » · sous-titre : « Il va nous parler de la gestion du stress. »',
    audio='SB4 continue (L-cut : on le voit pendant qu\'on l\'annonce)',
    fx='Ralenti 50 % sur [0,00–1,80], où il ne parle pas : pas de faux synchronisme labial. Stabilisation')
add(C4, 63.30, 65.22, 'Dépliant « Maison du Kiné » (rééducation périnéale, Thiès), si lien avec M. Folly confirmé', '17_43_42', 0.90,
    texte='Pastille verte : « Rééducation périnéale »', audio='Hymne remonte',
    fx='Rotation de 90° dans le sens horaire : le dépliant devient vertical et remplit le cadre 9:16. Poussée 100→110 %. Ne pas s\'attarder sur les numéros de téléphone')
add(C4, 65.22, 67.98, 'Ralenti : la table des intervenants', '17_43_02', 6.10, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
# ---------------- 5. ÉCHANGES & COLLECTIF ----------------
add(C5, 67.98, 70.74, 'Ralenti : panoramique sur l\'assistance', '17_43_02', 13.00, speed=0.5, trans='Filé dans le sens du panoramique',
    texte='Petit titre en haut : « ÉCHANGES » (Montserrat ExtraBold 40, or, interlettrage +300)', audio='Hymne plein', sfx='Souffle (−22 dB)', fx='Ralenti 50 %')
add(C5, 70.74, 74.55, 'Une participante prend la parole', '17_54_40', 2.14,
    texte='Sous-titre : « Je vous remercie pour cette initiative. »', audio='SB5 17_54_40 [2,60–5,95] placé à 71,20 · hymne −14 dB',
    fx='Retrait de la dominante magenta')
add(C5, 74.55, 76.25, 'Ralenti : participantes attentives', '17_43_02', 20.50, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
add(C5, 76.25, 79.01, 'Question d\'une participante (gros plan)', '17_55_19', 2.00,
    texte='Pastille : « Questions – réponses »', audio='Sa voix en ambiance sous l\'hymne baissé de −5 dB (sans sous-titre)', fx='Retrait du magenta')
add(C5, 79.01, 81.77, 'Ralenti : des participantes se lèvent', '17_32_51', 8.30, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
add(C5, 81.77, 84.53, 'Ralenti : rangée de participantes', '17_43_02', 23.50, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
add(C5, 84.53, 87.28, 'Ralenti : applaudissements', '17_53_38', 2.20, speed=0.5, audio='Applaudissements réels −20 dB sous l\'hymne',
    sfx='—', fx='Ralenti 50 % ; stabilisation forte')
add(C5, 87.28, 90.04, 'Participantes (plan stable, ralenti léger)', '17_43_02', 27.45, speed=0.8, audio='Hymne', fx='Ralenti 80 %')
# ---------------- 6. CONCLUSION ----------------
add(C6, 90.04, 92.80, 'Slogan sur l\'assistance assombrie', '17_43_02', 14.40, speed=0.5, trans='Fondu enchaîné 12 images',
    texte='« Prenez soin de vous, » (Dancing Script 76, blanc) / « pour une vie saine et épanouie ! » (Dancing Script 62, or) — slogan de l\'affiche',
    audio='Hymne (montée finale)', sfx='Montée douce (−24 dB)', fx='Voile bleu marine 45 %, flou léger 4 px')
add(C6, 92.80, 96.47, 'Carton final : logos Alliance et SST', zone='logo', trans='Passage par le bleu marine',
    texte='Logo Alliance des Entrepreneures de Thiès + « en partenariat avec SST Consulting » et logo Santé Sans Tabou · '
          '« Formation · Samedi 5 décembre 2026 · École Performic, Thiès » · filet or qui se dessine',
    audio='Dernier accord de l\'hymne, extinction naturelle', sfx='Impact doux + scintillement à 92,80 (−20 dB)', fx='Fondu au noir 95,90 → 96,47')
for p in P:
    if p['src'].endswith('17_43_42'): p['rot'] = 'cw'  # dépliant filmé couché
    if p['src'][13:] in ('17_33_18', '17_54_21', '17_53_38'): p['stab'] = True   # stabilisation (section 7)
json.dump(dict(version='V1', duree=96.47, fps=30, format='1080x1920', plans=P), open('edl_v1.json', 'w'), ensure_ascii=False, indent=1)
for p in P:
    assert p['t1'] > p['t0']
for a, b in zip(P, P[1:]):
    assert abs(a['t1'] - b['t0']) < 1e-6, (a['n'], b['n'])
print(len(P), 'plans, durée', P[-1]['t1'], 's')
