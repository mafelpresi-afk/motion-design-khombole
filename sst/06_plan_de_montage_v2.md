# Aftermovie SST — Plan de montage V2, version finale (≈ 2 min, 9:16, sans sous-titres, marque SST en valeur)

**Demande :** reprendre le montage avec les interventions de Dr Gueye et de M. Folly et les réactions du public (lot 2),
mettre en valeur le logo et la marque **SST** (Santé Sans Tabou · SST Consulting) en vue du lancement de l'entreprise,
durée d'environ 2 minutes, **aucun sous-titre**.

**Format :** master 1080 × 1920 (9:16), 30 i/s, **1 min 59,5 s** (119,50 s). Fichier de montage : `edl_v2.json`
(écrit par `scripts/build_edl_v2.py`), 46 plans, dont 39 vidéo.

## 1. Principes

- **Images et voix réelles seulement.** Aucune scène inventée, aucun visage généré. Les cartons sont faits de l'affiche officielle, de texte et de formes.
- **Pas de sous-titres.**
  - On garde les voix qui se comprennent seules, en français : mot de bienvenue, Dr Ndiaye, annonce de Dr Gueye, M. Folly, remerciement d'une participante.
  - Les paroles en wolof (Dr Gueye, une participante) sont gardées en **son direct synchrone**, avec les rires de la salle, sans prétendre les traduire.
  - Les synthés (nom et fonction) et les pastilles de thème restent : ce sont des titres, pas des sous-titres.
- **Hymne JOJ complet, sans coupe musicale** (le V1 utilisait une version raccourcie). Le montage suit sa grille : mesure de 2,757 s, coupes sur les temps forts.
  Chaque section musicale porte un chapitre :

| Hymne | Temps | Caractère | Chapitre |
|---|---|---|---|
| Intro + A | 0 – 23,86 | Retenu | Ouverture SST, affiche, accueil |
| B | 23,86 – 45,92 | Montée | Dr Ndiaye |
| C | 45,92 – 67,98 | Plein | **Dr Gueye : gestion du stress**, rires, exercice bras levés |
| D | 67,98 – 90,04 | Le plus lumineux | **M. Folly**, questions-réponses, remerciements, applaudissements |
| E | 90,04 – 112,10 | Le plus puissant | **Réactions et moments collectifs**, slogan |
| Fin | 112,10 – 119,50 | Dernier accord (≈ 116,5) | **Carton final SST** |

## 2. Mise en valeur de la marque SST

1. **Ouverture (1,80 → 4,56 s).**
   - Le logo Santé Sans Tabou se construit sur le premier temps fort de l'hymne : la croix bleue se trace, la feuille pousse, les nervures et « SANTÉ / SANS TABOU » apparaissent.
   - Le logo est sur une carte blanche à liseré or. « **SST CONSULTING** » s'écrit en dessous, en or.
2. **Affiche (4,56 → 7,32 s).** Le bandeau « En partenariat avec SST Consulting » est souligné par un anneau or, pulsé sur deux temps.
3. **Logo permanent (12,95 → 109,34 s).**
   - Un médaillon blanc, discret, en haut à droite (sous la zone réservée aux interfaces des réseaux, y ≥ 250 px), montre le logo et « SANTÉ SANS TABOU ».
   - Il est masqué sur la carte de M. Folly.
4. **Carton final (112,10 → 119,50 s).**
   - Le logo SST, en grand, se construit à nouveau, avec « SST CONSULTING ».
   - Suivent « Organisée par » et le logo de l'Alliance des Entrepreneures de Thiès, puis « Formation · Samedi 5 décembre 2026 » et « École Performic · Thiès ».

**Logo :** l'affiche est la seule source, et le logo n'y mesure qu'environ 60 × 80 px, trop petit pour être agrandi.
Il a donc été **redessiné en vectoriel**, fidèlement (croix, feuille, nervures, couleurs et proportions relevées au pixel), dans `render/sst_logo.js`.
**À remplacer par le fichier officiel du logo** (PNG transparent ou SVG) dès qu'il est fourni.
Les coordonnées de SST (téléphone, réseaux, site) pourront aussi être ajoutées au carton final.

## 3. Plan par plan

### Chapitre 1 · Ouverture SST et affiche

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00:00 → 00:01:24 | 1,80 s | Carton (affiche) | — | Noir bleu marine, filet doré qui dessine la vague | Ouverture au noir | — | Hymne 0:00 | Montée de souffle, scintillement à 1,2 s | Fond #071857, particules dorées, filet or (courbe de l'affiche) |
| 2 | 00:01:24 → 00:04:17 | 2,76 s | Carton (affiche) | — | Logo Santé Sans Tabou animé + « SST CONSULTING » | Volet en vague rouge et bleu marine sur le 1er temps fort | Logo SST (redessiné en HD d'après l'affiche) qui se construit : croix bleue tracée, feuille qui pousse, nervures, « SANTÉ / SANS TABOU » ; en dessous « SST CONSULTING » (Montserrat ExtraBold, or, interlettrage large) | Hymne | Impact doux à 1,80, scintillement sur la feuille, reflet | Carte blanche à liseré or, reflet lumineux à 3,9 s |
| 3 | 00:04:17 → 00:07:10 | 2,76 s | Carton (affiche) | — | Affiche : logo Alliance et « en partenariat avec SST Consulting » | Flash blanc + filé vertical | (texte de l'affiche) | Hymne | 2 « tics » sur 5,25 et 6,63 | Anneau or pulsé sur le bandeau du partenariat SST, reflet |
| 4 | 00:07:10 → 00:10:02 | 2,76 s | Carton (affiche) | — | Triptyque des 3 intervenants (portraits de l'affiche) | 3 entrées latérales sur les temps | Cartouches de l'affiche : Dr Ndiaye, Dr Gueye, M. Folly | Hymne | 3 souffles courts | — |
| 5 | 00:10:02 → 00:12:25 | 2,75 s | Carton (affiche) | — | Affiche entière + « SANTÉ SANS TABOU — Retour en images » | Dézoom | SANTÉ SANS TABOU / « Retour en images » / Samedi 5 décembre 2026 · Thiès | Hymne | Scintillement ; souffle à 12,50 | Sortie par volet en vague 12,50 → 12,83 |

### Chapitre 2 · Accueil

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 00:12:25 → 00:15:18 | 2,76 s | `17_32_51` [0,20 → 2,96] | 100 % | Plan large du fond de salle, kakémono Alliance | Volet en vague (fin) | « École Performic · Thiès » + filet or ; apparition du logo SST permanent (haut droite) | Ambiance salle sous l'hymne | — | Poussée 100→108 % |
| 7 | 00:15:18 → 00:17:20 | 2,07 s | `17_33_18` [1,80 → 3,87] | 100 % | Programme imprimé de la formation | Cut sur le temps | — | Hymne | — | Stabilisation + poussée 100→110 % |
| 8 | 00:17:20 → 00:19:01 | 1,38 s | `IMG_4793` [0,55 → 1,93] | 100 % | Participantes attentives (wax bleu et rose) | Cut sur le temps | — | J-cut : la voix du mot de bienvenue démarre à 18,50 | — | — |
| 9 | 00:19:01 → 00:21:03 | 2,07 s | `17_23_28` [7,17 → 9,24] | 100 % | Mot de bienvenue : l'organisatrice | Cut sur le temps | Synthé : « Mot de bienvenue » / « Alliance des Entrepreneures de Thiès » | SB1a 17_23_28 [6,63–8,94] à 18,50 (synchro), hymne −15 dB | — | — |
| 10 | 00:21:03 → 00:23:26 | 2,75 s | `17_23_28` [29,60 → 32,35] | 100 % | Organisatrice (suite), recadrée | Coupe dans le même plan masquée par un recadrage ×1,15 | — | SB1b 17_23_28 [29,74–32,25] (synchro) | — | Recadrage ×1,15 |

### Chapitre 3 · Dr Ndèye Khoudia Ndiaye

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 00:23:26 → 00:26:19 | 2,76 s | `17_30_17` [0,00 → 2,76] | 100 % | Dr Ndiaye en plan large devant sa diapositive | Flash doré + reflet | Synthé : « Dr Ndèye Khoudia Ndiaye » / « Pharmacienne · Coach en santé et bien-être » + pastille « Hygiène » | Hymne plein | — | — |
| 12 | 00:26:19 → 00:29:11 | 2,76 s | `17_30_32` [3,75 → 6,51] | 100 % | Dr Ndiaye au micro | Cut sur le temps | — | SB2 17_30_32 [3,75–10,05] de 26,62 à 32,92, hymne −15 dB | — | — |
| 13 | 00:29:11 → 00:30:23 | 1,38 s | `IMG_4795` [0,80 → 2,18] | 100 % | Plan d'écoute : participante en blouse blanche | Cut sur le temps | — | SB2 continue | — | — |
| 14 | 00:30:23 → 00:32:28 | 2,16 s | `17_30_32` [7,89 → 10,05] | 100 % | Dr Ndiaye au micro (fin de SB2) | Cut sur le temps | — | SB2 (synchro) | — | — |
| 15 | 00:32:28 → 00:35:25 | 2,90 s | `17_43_02` [0,10 → 3,00] | 100 % | Dr Ndiaye en pied, geste vers l'écran | Cut sur le temps | — | Hymne, voix en direct −32 dB | — | — |
| 16 | 00:35:25 → 00:37:19 | 1,83 s | `17_29_11` [2,40 → 4,23] | 100 % | Participante attentive (foulard rose) | Cut sur le temps | — | Hymne | — | — |
| 17 | 00:37:19 → 00:40:12 | 2,76 s | `17_26_23` [9,00 → 11,76] | 100 % | Dr Ndiaye, gros plan souriant | Cut sur le temps | — | Hymne, voix en direct −32 dB | — | — |
| 18 | 00:40:12 → 00:43:05 | 2,75 s | `17_30_32` [14,20 → 16,95] | 100 % | Dr Ndiaye au micro, plan moyen | Cut sur le temps | — | Hymne | — | — |
| 19 | 00:43:05 → 00:45:28 | 2,76 s | `17_32_51` [4,00 → 5,38] | 50 % | Ralenti : de la salle vers l'estrade | Cut sur le temps | — | Hymne | — | Ralenti 50 % |

### Chapitre 4 · Dr Gueye : gestion du stress

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 00:45:28 → 00:48:20 | 2,76 s | `17_53_44` [8,70 → 11,46] | 100 % | La maîtresse de cérémonie annonce Dr Gueye | Volet en vague | Synthé : « Maîtresse de cérémonie » | SB4 17_53_44 [8,70–16,70] de 45,92 à 53,92 (synchro) : « Nous allons donner la parole à Docteur Gueye, pharmacien, coach et écrivain. Il va nous parler de la gestion du stress. » · hymne −15 dB | — | — |
| 21 | 00:48:20 → 00:50:02 | 1,38 s | `17_23_28` [26,55 → 27,24] | 50 % | M. Folly et Dr Gueye à la table des intervenants | Cut sur le temps | Étiquettes : « M. Folly » · « Dr Gueye » | SB4 continue (plan de coupe) | — | Ralenti 50 % puis arrêt sur image à 27,00 ; poussée 106→116 % |
| 22 | 00:50:02 → 00:54:06 | 4,13 s | `17_54_21` [0,00 → 2,06] | 50 % | Dr Gueye, micro en main (portrait au ralenti) | Cut sur le temps | Synthé : « Dr Gueye Mame Cheikh » / « Pharmacien · Écrivain · Coach » + pastille « Gestion du stress » | SB4 continue (il ne parle pas : pas de faux synchronisme) | — | Ralenti 50 %, stabilisation |
| 23 | 00:54:06 → 00:56:29 | 2,76 s | `IMG_4817` [2,20 → 4,96] | 100 % | Dr Gueye parle debout, micro en main ; la caméra s'approche | Cut sur le temps | — | G1 : sa voix au micro, en synchro (wolof, sans sous-titre), hymne −8 dB | — | Stabilisation légère |
| 24 | 00:56:29 → 00:59:21 | 2,76 s | `IMG_4817` [7,95 → 10,16] | 80 % | La salle éclate de rire | Cut sur le temps | — | G2 : rires réels (vitesse normale), hymne −6 dB | — | Ralenti 80 % |
| 25 | 00:59:21 → 01:02:14 | 2,76 s | `IMG_4819` [2,60 → 5,36] | 100 % | Dr Ndiaye rit aux éclats et applaudit | Cut sur le temps | — | R1 : rires et applaudissements (synchro), hymne −6 dB | — | — |
| 26 | 01:02:14 → 01:05:07 | 2,75 s | `IMG_4822` [2,88 → 4,53] | 60 % | Exercice de détente : les participantes lèvent les bras | Cut sur le temps | — | R2 : brouhaha joyeux, hymne −8 dB | — | Ralenti 60 % par interpolation, stabilisation |
| 27 | 01:05:07 → 01:07:29 | 2,76 s | `IMG_4822` [13,50 → 16,26] | 100 % | Une participante rit et réagit | Cut sur le temps | — | R3 : sa voix et ses rires (synchro), hymne −6 dB | — | — |

### Chapitre 5 · M. Folly et échanges

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 01:07:29 → 01:10:22 | 2,76 s | Carton (affiche) | — | Carte M. Folly (portrait de l'affiche) | Entrée latérale verte | Cartouche de l'affiche + pastille « Rééducation périnéale » | Hymne plein (section la plus lumineuse) | — | Fond vert #2C6128 → #8BBD3D |
| 29 | 01:10:22 → 01:12:24 | 2,07 s | `IMG_4826` [0,00 → 2,07] | 100 % | M. Folly parle debout, parmi les participantes | Filé latéral | — | F1 IMG_4826 [0,00–3,55] de 70,74 à 74,29 (synchro) : « On va discuter en détail et à fond de ce problème. » · hymne −15 dB | — | — |
| 30 | 01:12:24 → 01:16:08 | 3,44 s | `IMG_4826` [4,35 → 5,90] | 45 % | Une participante écoute (même prise) | Coupe sur le temps, avant que la caméra ne quitte M. Folly | — | F1 se termine, l'hymne remonte | — | Ralenti 45 %, stabilisation |
| 31 | 01:16:08 → 01:21:11 | 5,11 s | `IMG_4826` [11,99 → 17,10] | 100 % | M. Folly en gros plan | Cut sur le temps | Synthé « M. Folly · Kinésithérapeute » + pastille « Rééducation périnéale » | F2 IMG_4826 [12,05–17,10] de 76,31 à 81,36 (synchro) : « On a dit dans le programme : la rééducation périnéale. Donc, c'est dans un contexte global. » · hymne −15 dB | — | Stabilisation |
| 32 | 01:21:11 → 01:24:16 | 3,16 s | `IMG_4812` [6,59 → 9,75] | 100 % | Une participante prend la parole | Cut à la fin de la phrase de M. Folly (avant que la caméra ne le quitte) | Pastille « Questions – réponses » | Q1 : sa voix au micro (synchro, wolof), hymne −10 dB | — | — |
| 33 | 01:24:16 → 01:27:08 | 2,76 s | `17_54_40` [2,14 → 4,90] | 100 % | Une participante remercie pour l'initiative | Cut sur le temps | — | SB5 17_54_40 [2,60–5,95] de 84,98 à 88,33 (synchro) : « Je vous remercie pour cette initiative. » · hymne −14 dB | — | Retrait du magenta |
| 34 | 01:27:08 → 01:30:01 | 2,76 s | `17_53_38` [2,20 → 3,58] | 50 % | Ralenti : applaudissements | Cut sur le temps | — | Applaudissements réels, hymne −4 dB | — | Ralenti 50 %, stabilisation forte |

### Chapitre 6 · Réactions et moments collectifs

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 35 | 01:30:01 → 01:32:24 | 2,76 s | `17_43_02` [27,45 → 29,66] | 80 % | Participantes (plan stable, ralenti léger) | Flash doré | — | Hymne (section la plus puissante) | — | — |
| 36 | 01:32:24 → 01:34:05 | 1,38 s | `IMG_4798` [0,00 → 1,38] | 100 % | Une participante filme avec son téléphone | Cut sur le temps | — | Hymne | — | — |
| 37 | 01:34:05 → 01:35:16 | 1,37 s | `IMG_4821` [0,20 → 1,57] | 100 % | Les téléphones se lèvent | Cut sur le temps | — | Hymne | — | — |
| 38 | 01:35:16 → 01:38:09 | 2,76 s | `IMG_4818` [0,00 → 1,38] | 50 % | Ralenti : l'assistance sourit et filme | Cut sur le temps | — | Hymne | — | Ralenti 50 %, stabilisation |
| 39 | 01:38:09 → 01:39:21 | 1,38 s | `IMG_4791` [2,05 → 3,43] | 100 % | Regard attentif | Cut sur le temps | — | Hymne | — | — |
| 40 | 01:39:21 → 01:41:02 | 1,38 s | `IMG_4794` [0,50 → 1,88] | 100 % | Participante en noir, attentive | Cut sur le temps | — | Hymne | — | — |
| 41 | 01:41:02 → 01:42:14 | 1,38 s | `IMG_4822` [5,49 → 6,10] | 44 % | Ralenti : une participante rit | Cut sur le temps | — | Hymne | — | Ralenti 44 % (partie nette du filé) |
| 42 | 01:42:14 → 01:43:25 | 1,38 s | `IMG_4798` [5,80 → 7,18] | 100 % | Panoramique lent sur l'assistance | Cut sur le temps | — | Hymne | — | — |
| 43 | 01:43:25 → 01:46:17 | 2,75 s | `17_32_51` [8,30 → 9,68] | 50 % | Ralenti : des participantes se lèvent | Cut sur le temps | — | Hymne | — | Ralenti 50 % |
| 44 | 01:46:17 → 01:49:10 | 2,76 s | `17_43_02` [23,50 → 24,88] | 50 % | Ralenti : rangée de participantes | Cut sur le temps | — | Hymne | — | Ralenti 50 % |
| 45 | 01:49:10 → 01:52:03 | 2,76 s | `17_43_02` [14,40 → 15,78] | 50 % | Slogan sur l'assistance assombrie | Fondu enchaîné 12 images | « Prenez soin de vous, » / « pour une vie saine et épanouie ! » (slogan de l'affiche) | Hymne, montée finale | — | Voile bleu marine 45 %, flou 4 px ; le logo permanent s'efface |

### Chapitre 7 · Carton final SST

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 46 | 01:52:03 → 01:59:15 | 7,40 s | Carton (affiche) | — | Carton final : logo Santé Sans Tabou, SST Consulting, Alliance | Passage par le bleu marine | Logo SST en grand (construit à nouveau) + « SST CONSULTING » · « Organisée par » + logo Alliance des Entrepreneures de Thiès · « Formation · Samedi 5 décembre 2026 » / « École Performic · Thiès » | Dernier accord de l'hymne (≈ 116,5 s), extinction naturelle | Impact doux + scintillement à 112,10, reflet à 116,5 | Fondu au noir 118,70 → 119,50 |

## 4. Son

| Piste | Contenu | Niveau |
|---|---|---|
| A1 Voix | SB1a, SB1b (mot de bienvenue), SB2 (Dr Ndiaye), SB4 (annonce de Dr Gueye), F1, F2 (M. Folly), SB5 (participante), en synchro | −16 LUFS par extrait (≈ −12,6 au master) |
| A2 Direct | Dr Gueye au micro, rires, Dr Ndiaye qui rit et applaudit, exercice bras levés, participante au micro, applaudissements, ambiance | −20 à −34 LUFS |
| A3 Musique | Hymne JOJ complet (`media/music/hymne_JOJ_48k.wav`) | −18 LUFS seul ; −15 dB sous les voix, −4 à −10 dB sous le son direct |
| A4 Effets | Synthétisés : souffles, scintillements, impacts doux, « tics » | Au moins 8 dB sous la musique |
| Master | `media/render/mix_SST_V2.wav` | −14 LUFS intégrés, crête vraie ≤ −1,5 dBTP |

Script : `scripts/mix_audio_v2.py`.

## 5. Rendu et export

1. Prérendu des plans : `python3 scripts/prerender_shots.py edl_v2.json media/render/shots_v2`, avec étalonnage primaire du lot 2 dans `grading/primaires.tsv`, LUT `SST_Look_Navy_Gold`, ralentis par interpolation et stabilisation.
2. Compositing : `PAGE=index_v2.html node render/render.js frames media/render/frames_v2 30 119.5 4`.
3. Encodage :
   - commande : `FR=media/render/frames_v2 AU=media/render/mix_SST_V2.wav NAME=SST_Aftermovie_2026_V2 bash scripts/encode.sh` ;
   - les débits sont calculés d'après la durée : 5,96 Mb/s pour le master, 0,89 Mb/s pour la variante WhatsApp ;
   - commande de la version finale : `NAME=SST_Aftermovie_2026_Final` (mêmes images et même mixage) ;
   - master `output/SST_Aftermovie_2026_Final_9x16.mp4` : H.264 High 4.2, 1080 × 1920, Rec.709, 93 Mo ;
   - variante WhatsApp `output/SST_Aftermovie_2026_Final_WhatsApp.mp4` : 720 × 1280, 15,4 Mo.
4. Contrôle :
   - 3585 images, 119,5 s ;
   - −14,0 LUFS intégrés, crête vraie −1,4 dBTP (−1,2 sur la variante WhatsApp) ;
   - aucune image noire hors fondu d'ouverture, aucune image figée.
5. Storyboard tiré des images finales : `storyboard_v2.jpg`, avec la commande `python3 scripts/storyboard_frames.py edl_v2.json media/render/frames_v2 30 storyboard_v2.jpg`.

## 6. Décisions de la production (version finale, 6 décembre 2026)

- **Logo :** la production valide le logo SST reconstitué d'après l'affiche (`render/sst_logo.js`) pour la version finale.
  Si le fichier officiel est fourni plus tard, il suffira de le substituer dans `drawSSTLogo` et de relancer le rendu.
- **Carton final :** pas de coordonnées de SST.
- **Synthés :** l'organisatrice du mot de bienvenue et la maîtresse de cérémonie restent désignées par leur rôle, sans nom ;
  les fonctions des intervenants sont celles de l'affiche et des présentations filmées.
- **Finitions après la V2 :**
  - plan 31 : coupé à 81,36 s, sur la fin de la phrase de M. Folly, avant que la caméra ne le quitte (images floues retirées) ;
  - plan 32 : commence 0,41 s plus tôt (6,59 s du rush, sur un silence), son direct décalé d'autant ;
  - plan 41 : ne garde que la partie nette du filé (5,49 → 6,10 s, ralenti 44 %).
