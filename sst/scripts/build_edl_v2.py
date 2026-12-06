"""Plan de montage V2 de l'aftermovie SST (master 9:16, 1080x1920, 30 i/s, 1 min 59,5 s), calé sur la grille
de l'hymne JOJ complet, sans coupe musicale (87,04 BPM, mesure = 2,757 s, 1er temps fort à 1,80 s, dernier accord ≈ 116,5 s).
Nouveautés par rapport à la V1 : interventions de Dr Gueye et de M. Folly (lot 2), réactions du public,
aucun sous-titre, marque SST mise en valeur (logo animé en ouverture, logo permanent discret, carton final SST).
Écrit edl_v2.json (source unique pour le storyboard, le document de plan et le rendu)."""
import json

Z = {'logo': (40, 15, 660, 175), 'sst': (280, 185, 660, 285), 'folly': (650, 760, 1280, 1190), 'all': (0, 0, 1284, 1606)}
P = []


def add(ch, t0, t1, label, src=None, i=None, speed=1.0, zone=None, trans='Cut sur le temps', texte='', audio='', sfx='', fx='', **extra):
    d = dict(n=len(P) + 1, ch=ch, t0=round(t0, 2), t1=round(t1, 2), label=label, trans=trans, texte=texte, audio=audio, sfx=sfx, fx=fx, **extra)
    if src:
        d.update(src=src if src.startswith('IMG_') else 'V_05-12-2026_' + src, speed=speed,
                 **{'in': round(i, 2), 'out': round(i + (t1 - t0) * speed, 2)})
    else:
        d['src'] = 'carton'
        if zone: d['zone'] = Z[zone]
    P.append(d)


C1, C2, C3, C4, C5, C6, C7 = ('1 · Ouverture SST et affiche', '2 · Accueil', '3 · Dr Ndèye Khoudia Ndiaye', '4 · Dr Gueye : gestion du stress',
                              '5 · M. Folly et échanges', '6 · Réactions et moments collectifs', '7 · Carton final SST')
# ---------------- 1. OUVERTURE (section A de l'hymne) ----------------
add(C1, 0.00, 1.80, 'Noir bleu marine, filet doré qui dessine la vague', trans='Ouverture au noir',
    audio='Hymne 0:00', sfx='Montée de souffle, scintillement à 1,2 s', fx='Fond #071857, particules dorées, filet or (courbe de l\'affiche)')
add(C1, 1.80, 4.56, 'Logo Santé Sans Tabou animé + « SST CONSULTING »', zone='sst', trans='Volet en vague rouge et bleu marine sur le 1er temps fort',
    texte='Logo SST (redessiné en HD d\'après l\'affiche) qui se construit : croix bleue tracée, feuille qui pousse, nervures, « SANTÉ / SANS TABOU » ; '
          'en dessous « SST CONSULTING » (Montserrat ExtraBold, or, interlettrage large)',
    audio='Hymne', sfx='Impact doux à 1,80, scintillement sur la feuille, reflet', fx='Carte blanche à liseré or, reflet lumineux à 3,9 s')
add(C1, 4.56, 7.32, 'Affiche : logo Alliance et « en partenariat avec SST Consulting »', zone='logo', trans='Flash blanc + filé vertical',
    texte='(texte de l\'affiche)', audio='Hymne', sfx='2 « tics » sur 5,25 et 6,63', fx='Anneau or pulsé sur le bandeau du partenariat SST, reflet')
add(C1, 7.32, 10.08, 'Triptyque des 3 intervenants (portraits de l\'affiche)', zone='all', trans='3 entrées latérales sur les temps',
    texte='Cartouches de l\'affiche : Dr Ndiaye, Dr Gueye, M. Folly', audio='Hymne', sfx='3 souffles courts')
add(C1, 10.08, 12.83, 'Affiche entière + « SANTÉ SANS TABOU — Retour en images »', zone='all', trans='Dézoom',
    texte='SANTÉ SANS TABOU / « Retour en images » / Samedi 5 décembre 2026 · Thiès', audio='Hymne', sfx='Scintillement ; souffle à 12,50',
    fx='Sortie par volet en vague 12,50 → 12,83')
# ---------------- 2. ACCUEIL ----------------
add(C2, 12.83, 15.59, 'Plan large du fond de salle, kakémono Alliance', '17_32_51', 0.20, trans='Volet en vague (fin)',
    texte='« École Performic · Thiès » + filet or ; apparition du logo SST permanent (haut droite)', audio='Ambiance salle sous l\'hymne', fx='Poussée 100→108 %')
add(C2, 15.59, 17.66, 'Programme imprimé de la formation', '17_33_18', 1.80, audio='Hymne', fx='Stabilisation + poussée 100→110 %')
add(C2, 17.66, 19.04, 'Participantes attentives (wax bleu et rose)', 'IMG_4793', 0.55, audio='J-cut : la voix du mot de bienvenue démarre à 18,50')
add(C2, 19.04, 21.11, 'Mot de bienvenue : l\'organisatrice', '17_23_28', 7.17,
    texte='Synthé : « Mot de bienvenue » / « Alliance des Entrepreneures de Thiès »', audio='SB1a 17_23_28 [6,63–8,94] à 18,50 (synchro), hymne −15 dB')
add(C2, 21.11, 23.86, 'Organisatrice (suite), recadrée', '17_23_28', 29.60, trans='Coupe dans le même plan masquée par un recadrage ×1,15',
    audio='SB1b 17_23_28 [29,74–32,25] (synchro)', fx='Recadrage ×1,15')
# ---------------- 3. DR NDIAYE (section B) ----------------
add(C3, 23.86, 26.62, 'Dr Ndiaye en plan large devant sa diapositive', '17_30_17', 0.00, trans='Flash doré + reflet',
    texte='Synthé : « Dr Ndèye Khoudia Ndiaye » / « Pharmacienne · Coach en santé et bien-être » + pastille « Hygiène »', audio='Hymne plein')
add(C3, 26.62, 29.38, 'Dr Ndiaye au micro', '17_30_32', 3.75, audio='SB2 17_30_32 [3,75–10,05] de 26,62 à 32,92, hymne −15 dB')
add(C3, 29.38, 30.76, 'Plan d\'écoute : participante en blouse blanche', 'IMG_4795', 0.80, audio='SB2 continue')
add(C3, 30.76, 32.92, 'Dr Ndiaye au micro (fin de SB2)', '17_30_32', 7.89, audio='SB2 (synchro)')
add(C3, 32.92, 35.82, 'Dr Ndiaye en pied, geste vers l\'écran', '17_43_02', 0.10, audio='Hymne, voix en direct −32 dB')
add(C3, 35.82, 37.65, 'Participante attentive (foulard rose)', '17_29_11', 2.40, audio='Hymne')
add(C3, 37.65, 40.41, 'Dr Ndiaye, gros plan souriant', '17_26_23', 9.00, audio='Hymne, voix en direct −32 dB')
add(C3, 40.41, 43.16, 'Dr Ndiaye au micro, plan moyen', '17_30_32', 14.20, audio='Hymne')
add(C3, 43.16, 45.92, 'Ralenti : de la salle vers l\'estrade', '17_32_51', 4.00, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
# ---------------- 4. DR GUEYE (section C) ----------------
add(C4, 45.92, 48.68, 'La maîtresse de cérémonie annonce Dr Gueye', '17_53_44', 8.70, trans='Volet en vague',
    texte='Synthé : « Maîtresse de cérémonie »', audio='SB4 17_53_44 [8,70–16,70] de 45,92 à 53,92 (synchro) : « Nous allons donner la parole '
    'à Docteur Gueye, pharmacien, coach et écrivain. Il va nous parler de la gestion du stress. » · hymne −15 dB')
add(C4, 48.68, 50.06, 'M. Folly et Dr Gueye à la table des intervenants', '17_23_28', 26.55, speed=0.5, hold=27.00,
    texte='Étiquettes : « M. Folly » · « Dr Gueye »', audio='SB4 continue (plan de coupe)', fx='Ralenti 50 % puis arrêt sur image à 27,00 ; poussée 106→116 %')
add(C4, 50.06, 54.19, 'Dr Gueye, micro en main (portrait au ralenti)', '17_54_21', 0.00, speed=0.5,
    texte='Synthé : « Dr Gueye Mame Cheikh » / « Pharmacien · Écrivain · Coach » + pastille « Gestion du stress »',
    audio='SB4 continue (il ne parle pas : pas de faux synchronisme)', fx='Ralenti 50 %, stabilisation')
add(C4, 54.19, 56.95, 'Dr Gueye parle debout, micro en main ; la caméra s\'approche', 'IMG_4817', 2.20,
    audio='G1 : sa voix au micro, en synchro (wolof, sans sous-titre), hymne −8 dB', fx='Stabilisation légère')
add(C4, 56.95, 59.71, 'La salle éclate de rire', 'IMG_4817', 7.95, speed=0.8, audio='G2 : rires réels (vitesse normale), hymne −6 dB', fx='Ralenti 80 %')
add(C4, 59.71, 62.47, 'Dr Ndiaye rit aux éclats et applaudit', 'IMG_4819', 2.60, audio='R1 : rires et applaudissements (synchro), hymne −6 dB')
add(C4, 62.47, 65.22, 'Exercice de détente : les participantes lèvent les bras', 'IMG_4822', 2.88, speed=0.6,
    audio='R2 : brouhaha joyeux, hymne −8 dB', fx='Ralenti 60 % par interpolation, stabilisation')
add(C4, 65.22, 67.98, 'Une participante rit et réagit', 'IMG_4822', 13.50, audio='R3 : sa voix et ses rires (synchro), hymne −6 dB')
# ---------------- 5. M. FOLLY ET ÉCHANGES (section D) ----------------
add(C5, 67.98, 70.74, 'Carte M. Folly (portrait de l\'affiche)', zone='folly', trans='Entrée latérale verte',
    texte='Cartouche de l\'affiche + pastille « Rééducation périnéale »', audio='Hymne plein (section la plus lumineuse)', fx='Fond vert #2C6128 → #8BBD3D')
add(C5, 70.74, 72.81, 'M. Folly parle debout, parmi les participantes', 'IMG_4826', 0.00, trans='Filé latéral',
    audio='F1 IMG_4826 [0,00–3,55] de 70,74 à 74,29 (synchro) : « On va discuter en détail et à fond de ce problème. » · hymne −15 dB')
add(C5, 72.81, 76.25, 'Une participante écoute (même prise)', 'IMG_4826', 4.35, speed=0.45, trans='Coupe sur le temps, avant que la caméra ne quitte M. Folly',
    audio='F1 se termine, l\'hymne remonte', fx='Ralenti 45 %, stabilisation')
add(C5, 76.25, 81.36, 'M. Folly en gros plan', 'IMG_4826', 11.99, trans='Cut sur le temps',
    texte='Synthé « M. Folly · Kinésithérapeute » + pastille « Rééducation périnéale »', audio='F2 IMG_4826 [12,05–17,10] de 76,31 à 81,36 (synchro) : « On a dit dans le programme : '
    'la rééducation périnéale. Donc, c\'est dans un contexte global. » · hymne −15 dB', fx='Stabilisation')
add(C5, 81.36, 84.52, 'Une participante prend la parole', 'IMG_4812', 6.59, trans='Cut à la fin de la phrase de M. Folly (avant que la caméra ne le quitte)',
    texte='Pastille « Questions – réponses »',
    audio='Q1 : sa voix au micro (synchro, wolof), hymne −10 dB')
add(C5, 84.52, 87.28, 'Une participante remercie pour l\'initiative', '17_54_40', 2.14,
    audio='SB5 17_54_40 [2,60–5,95] de 84,98 à 88,33 (synchro) : « Je vous remercie pour cette initiative. » · hymne −14 dB', fx='Retrait du magenta')
add(C5, 87.28, 90.04, 'Ralenti : applaudissements', '17_53_38', 2.20, speed=0.5, audio='Applaudissements réels, hymne −4 dB',
    fx='Ralenti 50 %, stabilisation forte')
# ---------------- 6. RÉACTIONS ET MOMENTS COLLECTIFS (section E) ----------------
add(C6, 90.04, 92.80, 'Participantes (plan stable, ralenti léger)', '17_43_02', 27.45, speed=0.8, trans='Flash doré', audio='Hymne (section la plus puissante)')
add(C6, 92.80, 94.18, 'Une participante filme avec son téléphone', 'IMG_4798', 0.00, audio='Hymne')
add(C6, 94.18, 95.55, 'Les téléphones se lèvent', 'IMG_4821', 0.20, audio='Hymne')
add(C6, 95.55, 98.31, 'Ralenti : l\'assistance sourit et filme', 'IMG_4818', 0.00, speed=0.5, audio='Hymne', fx='Ralenti 50 %, stabilisation')
add(C6, 98.31, 99.69, 'Regard attentif', 'IMG_4791', 2.05, audio='Hymne')
add(C6, 99.69, 101.07, 'Participante en noir, attentive', 'IMG_4794', 0.50, audio='Hymne')
add(C6, 101.07, 102.45, 'Ralenti : une participante rit', 'IMG_4822', 5.49, speed=0.44, audio='Hymne', fx='Ralenti 44 % (partie nette du filé)')
add(C6, 102.45, 103.83, 'Panoramique lent sur l\'assistance', 'IMG_4798', 5.80, audio='Hymne')
add(C6, 103.83, 106.58, 'Ralenti : des participantes se lèvent', '17_32_51', 8.30, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
add(C6, 106.58, 109.34, 'Ralenti : rangée de participantes', '17_43_02', 23.50, speed=0.5, audio='Hymne', fx='Ralenti 50 %')
add(C6, 109.34, 112.10, 'Slogan sur l\'assistance assombrie', '17_43_02', 14.40, speed=0.5, trans='Fondu enchaîné 12 images',
    texte='« Prenez soin de vous, » / « pour une vie saine et épanouie ! » (slogan de l\'affiche)', audio='Hymne, montée finale',
    fx='Voile bleu marine 45 %, flou 4 px ; le logo permanent s\'efface')
# ---------------- 7. CARTON FINAL SST (fin de l'hymne) ----------------
add(C7, 112.10, 119.50, 'Carton final : logo Santé Sans Tabou, SST Consulting, Alliance', zone='sst', trans='Passage par le bleu marine',
    texte='Logo SST en grand (construit à nouveau) + « SST CONSULTING » · « Organisée par » + logo Alliance des Entrepreneures de Thiès · '
          '« Formation · Samedi 5 décembre 2026 » / « École Performic · Thiès »',
    audio='Dernier accord de l\'hymne (≈ 116,5 s), extinction naturelle', sfx='Impact doux + scintillement à 112,10, reflet à 116,5',
    fx='Fondu au noir 118,70 → 119,50')
STAB = {7, 22, 23, 26, 29, 30, 31, 34, 38}   # stabilisation (vid.stab) plan par plan ; pas sur les filés rapides (41), où le recadrage serait excessif
for p in P:
    if p['n'] in STAB: p['stab'] = True
json.dump(dict(version='V2', duree=119.50, fps=30, format='1080x1920', musique='media/music/hymne_JOJ_48k.wav', plans=P),
          open('edl_v2.json', 'w'), ensure_ascii=False, indent=1)
for p in P:
    assert p['t1'] > p['t0']
for a, b in zip(P, P[1:]):
    assert abs(a['t1'] - b['t0']) < 1e-6, (a['n'], b['n'])
print(len(P), 'plans, durée', P[-1]['t1'], 's')
