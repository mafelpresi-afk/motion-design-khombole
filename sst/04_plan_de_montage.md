# Aftermovie « Santé Sans Tabou » — Plan de montage V1

**Formation SST** · Alliance des Entrepreneures de Thiès, en partenariat avec SST Consulting · samedi 5 décembre 2026 · École Performic, Thiès

| | |
|---|---|
| **Durée** | **1 min 36 s** (96,47 s), sur l'hymne JOJ Dakar 2026 raccourci d'une phrase de 8 mesures par une coupe invisible |
| **Master** | **1080 × 1920 (9:16)**, 30 i/s : 15 rushes sur 16 sont verticaux. Une adaptation 16:9 est décrite à la section 8 |
| **Plans** | 37 (8 cartons tirés de l'affiche et 29 plans réels) |
| **Voix réelles** | 6 extraits, soit environ 32 s de prises de parole originales, sous-titrées |
| **Images** | 100 % réelles : rushes de la formation et affiche officielle. Aucune image ni aucun visage généré |
| **Storyboard** | `sst/storyboard_v1.jpg` (une vignette étalonnée par plan) |
| **Validation des voix** | `output/SST_validation_prises_de_parole.mp4` (les 6 extraits avec les sous-titres proposés) |
| **Données machine** | `sst/edl_v1.json` (source unique du plan, du storyboard et du rendu) |

Les timecodes s'écrivent **min:s:images** (30 images par seconde). Les « in → out » sont en secondes dans le rush d'origine.

---

## 1. Structure narrative calée sur la musique

L'hymne est à 87,04 BPM : un temps dure 0,689 s, une mesure 2,757 s. **Chaque coupe tombe sur un temps** et chaque chapitre commence sur un temps fort.
La coupe musicale (32,13 s → 54,19 s, fondu de 40 ms) tombe **sous la voix de Dr Ndiaye** : elle est inaudible.

| Chapitre | Début → fin | Musique | Contenu | Consigne du brief |
|---|---|---|---|---|
| 1 · Intro affiche | 00:00 → 00:12,83 | Attaque, retenue | L'affiche animée par zones : logo, *Formation*, 3 thèmes, triptyque des intervenants, titre | ① |
| 2 · Accueil et installation | 00:12,83 → 00:23,86 | Retenue | Salle, programme imprimé, participantes, **mot de bienvenue** (voix réelle) | ② ④ |
| 3 · Dr Ndèye Khoudia Ndiaye | 00:23,86 → 00:45,92 | Montée, plein régime après la coupe | Plan d'établissement avec sa diapositive, synthé, **sa prise de parole au micro**, plans de coupe | ③ ④ |
| 4 · Dr Gueye et M. Folly | 00:45,92 → 01:07,98 | Sommet (partie la plus brillante) | **Sa voix présente les deux intervenants** sur leurs cartes, puis **la maîtresse de cérémonie annonce Dr Gueye**, portrait de Dr Gueye, dépliant de M. Folly | ⑤ ④ |
| 5 · Formation, échanges, collectif | 01:07,98 → 01:30,04 | Puissante | Panoramiques au ralenti sur l'assistance, **une participante prend la parole**, question, participantes qui se lèvent, applaudissements | ⑥ ⑦ |
| 6 · Conclusion | 01:30,04 → 01:36,47 | Dernier accord, extinction | Slogan de l'affiche, logos, date et lieu, fondu au noir | ⑦ |

## 2. Plan de montage plan par plan

### Chapitre 1 · Intro affiche

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00:00 → 00:01:24 | 1,80 s | Carton (affiche) | — | Noir bleu marine, filet doré qui dessine la vague | Ouverture au noir | — | Hymne 0:00 (attaque) | Montée de souffle 0→1,8 s (−24 dB), scintillement doré à 1,2 s | Fond #071857 + grain 3 %. Filet or #E9D06F (courbe de la vague de l'affiche) tracé de 0,3 à 1,6 s, particules dorées |
| 2 | 00:01:24 → 00:04:17 | 2,76 s | Carton (affiche) | — | Affiche : logo Alliance et partenariat SST | Volet en vague rouge et bleu marine (12 images) sur le 1er temps fort | (texte de l'affiche) | Hymne | Impact doux à 1,80 (−18 dB) | Affiche ×1,35 → ×1,25 centrée sur zones 1–2, fond : affiche floutée 40 px assombrie 50 % |
| 3 | 00:04:17 → 00:07:10 | 2,76 s | Carton (affiche) | — | « Formation » et les 3 thèmes | Flash blanc 2 images + flou de filé | Pulsation des pastilles sur les temps : 5,25 Hygiène · 5,94 Santé de la femme · 6,63 Gestion du stress | Hymne | 3 « tics » cristallins sur 5,25 / 5,94 / 6,63 (−26 dB) | Panoramique vertical de « Formation » vers les thèmes, ×1,4 maximum, halo or sur chaque pastille |
| 4 | 00:07:10 → 00:10:02 | 2,76 s | Carton (affiche) | — | Triptyque des 3 intervenants (portraits de l'affiche) | 3 entrées latérales sur 7,32 / 8,01 / 8,70 | Dr Ndèye Khoudia Ndiaye · Dr Gueye Mame Cheikh · M. Folly (cartouches de l'affiche) | Hymne | 3 souffles courts (−24 dB) | 3 bandes de 1080×640 : bande bleu roi (Ndiaye), bleu clair (Gueye), verte (Folly), poussée 100→104 % |
| 5 | 00:10:02 → 00:12:25 | 2,75 s | Carton (affiche) | — | Affiche entière + titre « SANTÉ SANS TABOU — Retour en images » | Dézoom | Haut : SANTÉ SANS TABOU (Montserrat ExtraBold 78 px, blanc, interlettrage +120) / « Retour en images » (Dancing Script 64 px, or). Bas : Samedi 5 décembre 2026 · Thiès (Montserrat SemiBold 34 px) | Hymne | Scintillement à 10,08 (−22 dB) ; souffle à 12,50 (−20 dB) | Affiche largeur 1080, lueur sur la barre d'infos ; sortie par volet en vague 12,50→12,83 |

### Chapitre 2 · Accueil et installation

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 00:12:25 → 00:15:18 | 2,76 s | `17_32_51` [0,20 → 2,96] | 100 % | Plan large du fond de salle, kakémono Alliance | Volet en vague (fin) | Bas gauche 13,20–15,30 : « École Performic · Thiès » + filet or | Ambiance salle −32 dB sous l'hymne | — | Poussée 100→108 % |
| 7 | 00:15:18 → 00:17:20 | 2,07 s | `17_33_18` [1,80 → 3,87] | 100 % | Programme imprimé de la formation | Cut sur le temps | — | Hymne | — | Stabilisation + poussée 100→110 % |
| 8 | 00:17:20 → 00:19:01 | 1,38 s | `17_29_11` [0,40 → 1,78] | 100 % | Participante attentive (foulard rose) | Cut sur le temps | — | Décalage audio (J-cut) : la voix de SB1 démarre à 18,50 | — | — |
| 9 | 00:19:01 → 00:21:03 | 2,07 s | `17_23_28` [7,17 → 9,24] | 100 % | Mot de bienvenue : l'organisatrice | Cut sur le temps | Sous-titre : « Et tout d'abord, je vous remercie. » · Synthé 19,30–21,00 : « Mot de bienvenue » / [Nom], Alliance des Entrepreneures de Thiès | SB1a 17_23_28 [6,63–8,94] placé à 18,50 (synchro) · hymne baissé de −15 dB | — | — |
| 10 | 00:21:03 → 00:23:26 | 2,75 s | `17_23_28` [29,60 → 32,35] | 100 % | Organisatrice (suite), recadrée | Coupe franche dans le même plan masquée par un recadrage ×1,15 | Sous-titre : « Nous vous remercions pour votre présence. » | SB1b 17_23_28 [29,74–32,25] (synchro) · l'hymne remonte à 23,6 | — | Recadrage ×1,15 |

### Chapitre 3 · Dr Ndèye Khoudia Ndiaye

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 00:23:26 → 00:26:19 | 2,76 s | `17_30_17` [0,00 → 2,76] | 100 % | Dr Ndiaye en plan large devant sa diapositive | Flash doré 2 images + reflet lumineux | Synthé 24,20–29,30 : « Dr Ndèye Khoudia Ndiaye » (Montserrat Bold Italic 52) / « Pharmacienne · Coach en santé et bien-être » (or) + pastille « Présentation » | Hymne plein | Bruissement doux (−24 dB) | — |
| 12 | 00:26:19 → 00:29:11 | 2,76 s | `17_30_32` [3,75 → 6,51] | 100 % | Dr Ndiaye au micro (début de SB2) | Cut sur le temps | Sous-titres SB2 (texte à valider) | SB2 17_30_32 [3,75–10,05] en continu de 26,62 à 32,92 · hymne −15 dB (la coupe musicale de 32,13 est masquée sous la voix) | — | — |
| 13 | 00:29:11 → 00:30:23 | 1,38 s | `17_29_39` [0,00 → 1,38] | 100 % | Plan de coupe : participante en gilet vert | Cut sur le temps | — | SB2 continue (L-cut) | — | — |
| 14 | 00:30:23 → 00:32:28 | 2,16 s | `17_30_32` [7,89 → 10,05] | 100 % | Dr Ndiaye au micro (fin de SB2) | Cut sur le temps | — | SB2 (synchro) | — | — |
| 15 | 00:32:28 → 00:35:25 | 2,90 s | `17_43_02` [0,10 → 3,00] | 100 % | Dr Ndiaye en pied, geste vers l'écran | Cut sur le temps | — | Hymne remonte · voix en direct −30 dB | — | — |
| 16 | 00:35:25 → 00:37:19 | 1,83 s | `17_29_11` [2,40 → 4,23] | 100 % | Participante attentive | Cut sur le temps | — | Hymne | — | — |
| 17 | 00:37:19 → 00:40:12 | 2,76 s | `17_26_23` [9,00 → 11,76] | 100 % | Dr Ndiaye, gros plan souriant | Cut sur le temps | — | Hymne · voix en direct −30 dB | — | — |
| 18 | 00:40:12 → 00:43:05 | 2,76 s | `17_30_32` [14,20 → 16,96] | 100 % | Dr Ndiaye au micro, plan moyen | Cut sur le temps | — | Hymne | — | — |
| 19 | 00:43:05 → 00:45:28 | 2,75 s | `17_32_51` [4,00 → 5,38] | 50 % | Ralenti : de la salle vers l'estrade | Cut sur le temps | — | Hymne | — | Ralenti 50 % par interpolation de mouvement (optical flow) |

### Chapitre 4 · Dr Gueye et M. Folly

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 00:45:28 → 00:47:09 | 1,38 s | `17_43_02` [21,35 → 22,04] | 50 % | Plan de coupe pendant que la voix de Dr Ndiaye remercie ses intervenants | Volet en vague | Sous-titre : « …d'avoir accepté mon invitation : » | SB3 17_26_23 [0,00–9,24] placé de 45,92 à 55,16 · hymne −15 dB | — | Ralenti 50 %. On évite l'image de 17_26_23 entre 0 et 2,5 s, où le vidéoprojecteur teinte Dr Ndiaye en vert : seule sa voix est utilisée |
| 21 | 00:47:09 → 00:48:20 | 1,38 s | `17_23_28` [26,55 → 27,24] | 50 % | M. Folly (chemise à motifs) et Dr Gueye (boubou blanc) à la table des intervenants | Cut sur le temps | Étiquettes : « M. Folly » · « Dr Gueye » (identification confirmée par la production) | SB3 continue (plan de coupe : ils ne parlent pas) | — | Contrechamp filé pendant le mot de bienvenue : ralenti 50 % puis arrêt sur image à 27,00 (seul passage net, 0,4 s) ; poussée 106→116 % |
| 22 | 00:48:20 → 00:51:13 | 2,76 s | Carton (affiche) | — | Carte M. Folly (portrait de l'affiche) | Entrée latérale verte | « M. Folly » / « Kinésithérapeute » + pastille « Rééducation périnéale » · sous-titre SB3 : « Monsieur Folly, qui est kinésithérapeute… » (à valider) | SB3 continue (sa voix présente M. Folly) | — | Fond vert #2C6128 → #8BBD3D, poussée 100→106 % |
| 23 | 00:51:13 → 00:55:09 | 3,86 s | Carton (affiche) | — | Carte Dr Gueye (portrait de l'affiche) | Entrée latérale bleue | « Dr Gueye Mame Cheikh » / « Pharmacien, écrivain, coach en développement personnel et art oratoire » · sous-titre : « …et Dr Gueye, qui est aussi mon promotionnaire. » (à valider) | SB3 se termine à 55,16 | — | Fond bleu #102A84 → #477FE9 |
| 24 | 00:55:09 → 00:59:21 | 4,41 s | `17_53_44` [8,70 → 13,11] | 100 % | La maîtresse de cérémonie annonce Dr Gueye | Cut sur le temps | Synthé : « Maîtresse de cérémonie » / [Nom] · sous-titre : « Nous allons donner la parole à Docteur Gueye, pharmacien, coach et écrivain. » | SB4 17_53_44 [8,70–16,70] placé de 55,30 à 63,30 · hymne −15 dB | — | — |
| 25 | 00:59:21 → 01:03:09 | 3,59 s | `17_54_21` [0,00 → 1,79] | 50 % | Dr Gueye, micro en main (portrait au ralenti) | Cut sur le temps | Synthé : « Dr Gueye Mame Cheikh » / « Pharmacien · Écrivain · Coach » + pastille « Gestion du stress » · sous-titre : « Il va nous parler de la gestion du stress. » | SB4 continue (L-cut : on le voit pendant qu'on l'annonce) | — | Ralenti 50 % sur [0,00–1,80], où il ne parle pas : pas de faux synchronisme labial. Stabilisation |
| 26 | 01:03:09 → 01:05:07 | 1,92 s | `17_43_42` [0,90 → 2,82] | 100 % | Dépliant « Maison du Kiné » (rééducation périnéale, Thiès), si lien avec M. Folly confirmé | Cut sur le temps | Pastille verte : « Rééducation périnéale » | Hymne remonte | — | Rotation de 90° dans le sens horaire : le dépliant devient vertical et remplit le cadre 9:16. Poussée 100→110 %. Ne pas s'attarder sur les numéros de téléphone |
| 27 | 01:05:07 → 01:07:29 | 2,76 s | `17_43_02` [6,10 → 7,48] | 50 % | Ralenti : la table des intervenants | Cut sur le temps | — | Hymne | — | Ralenti 50 % |

### Chapitre 5 · Formation, échanges, moments collectifs

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 01:07:29 → 01:10:22 | 2,76 s | `17_43_02` [13,00 → 14,38] | 50 % | Ralenti : panoramique sur l'assistance | Filé dans le sens du panoramique | Petit titre en haut : « ÉCHANGES » (Montserrat ExtraBold 40, or, interlettrage +300) | Hymne plein | Souffle (−22 dB) | Ralenti 50 % |
| 29 | 01:10:22 → 01:14:16 | 3,81 s | `17_54_40` [2,14 → 5,95] | 100 % | Une participante prend la parole | Cut sur le temps | Sous-titre : « Je vous remercie pour cette initiative. » | SB5 17_54_40 [2,60–5,95] placé à 71,20 · hymne −14 dB | — | Retrait de la dominante magenta |
| 30 | 01:14:16 → 01:16:08 | 1,70 s | `17_43_02` [20,50 → 21,35] | 50 % | Ralenti : participantes attentives | Cut sur le temps | — | Hymne | — | Ralenti 50 % |
| 31 | 01:16:08 → 01:19:00 | 2,76 s | `17_55_19` [2,00 → 4,76] | 100 % | Question d'une participante (gros plan) | Cut sur le temps | Pastille : « Questions – réponses » | Sa voix en ambiance sous l'hymne baissé de −5 dB (sans sous-titre) | — | Retrait du magenta |
| 32 | 01:19:00 → 01:21:23 | 2,76 s | `17_32_51` [8,30 → 9,68] | 50 % | Ralenti : des participantes se lèvent | Cut sur le temps | — | Hymne | — | Ralenti 50 % |
| 33 | 01:21:23 → 01:24:16 | 2,76 s | `17_43_02` [23,50 → 24,88] | 50 % | Ralenti : rangée de participantes | Cut sur le temps | — | Hymne | — | Ralenti 50 % |
| 34 | 01:24:16 → 01:27:08 | 2,75 s | `17_53_38` [2,20 → 3,58] | 50 % | Ralenti : applaudissements | Cut sur le temps | — | Applaudissements réels −20 dB sous l'hymne | — | Ralenti 50 % ; stabilisation forte |
| 35 | 01:27:08 → 01:30:01 | 2,76 s | `17_43_02` [27,45 → 29,66] | 80 % | Participantes (plan stable, ralenti léger) | Cut sur le temps | — | Hymne | — | Ralenti 80 % |

### Chapitre 6 · Conclusion

| # | TC entrée → sortie | Durée | Source [in → out] | Vitesse | Image | Transition d'entrée | Texte animé / sous-titre | Son | Effets sonores | Effets image |
|---|---|---|---|---|---|---|---|---|---|---|
| 36 | 01:30:01 → 01:32:24 | 2,76 s | `17_43_02` [14,40 → 15,78] | 50 % | Slogan sur l'assistance assombrie | Fondu enchaîné 12 images | « Prenez soin de vous, » (Dancing Script 76, blanc) / « pour une vie saine et épanouie ! » (Dancing Script 62, or) — slogan de l'affiche | Hymne (montée finale) | Montée douce (−24 dB) | Voile bleu marine 45 %, flou léger 4 px |
| 37 | 01:32:24 → 01:36:14 | 3,67 s | Carton (affiche) | — | Carton final : logos Alliance et SST | Passage par le bleu marine | Logo Alliance des Entrepreneures de Thiès + « en partenariat avec SST Consulting » et logo Santé Sans Tabou · « Formation · Samedi 5 décembre 2026 · École Performic, Thiès » · filet or qui se dessine | Dernier accord de l'hymne, extinction naturelle | Impact doux + scintillement à 92,80 (−20 dB) | Fondu au noir 95,90 → 96,47 |


---

## 3. Prises de parole retenues (voix originales)

La vidéo `output/SST_validation_prises_de_parole.mp4` les enchaîne avec les sous-titres proposés. **SB2 et SB3 sont à valider à l'écoute** : la voix y est lointaine et en partie mêlée de wolof.

| Réf. | Qui | Rush [in → out] | Placé à | Texte (sous-titre) | Fiabilité |
|---|---|---|---|---|---|
| SB1a | Organisatrice (mot de bienvenue) | `17_23_28` [6,63 → 8,94] | 00:18,50 | « Et tout d'abord, je vous remercie. » | ✅ Confirmé par 2 modèles |
| SB1b | Organisatrice | `17_23_28` [29,74 → 32,25] | 00:21,25 | « Nous vous remercions pour votre présence. » | ✅ Confirmé |
| SB2 | Dr Ndèye Khoudia Ndiaye | `17_30_32` [3,75 → 10,05] | 00:26,62 | « (…) des problèmes de peau, des allergies, des plaies (…) » | ⚠️ À valider (sujet sûr, mots approximatifs) |
| SB3 | Dr Ndèye Khoudia Ndiaye | `17_26_23` [0,00 → 9,24] | 00:45,92 | « (…) d'avoir accepté mon invitation : M. Folly, qui est kinésithérapeute, et Dr Gueye, qui est aussi mon promotionnaire. » | ⚠️ À valider (« kinésithérapeute » et « promotionnaire » sont probables) |
| SB4 | Maîtresse de cérémonie | `17_53_44` [8,70 → 16,70] | 00:55,30 | « Nous allons donner la parole à Docteur Gueye, pharmacien, coach et écrivain. Il va nous parler de la gestion du stress. » | ✅ Confirmé (correspond mot pour mot au programme) |
| SB5 | Une participante | `17_54_40` [2,60 → 5,95] | 01:11,20 | « Je vous remercie pour cette initiative. » | ✅ Confirmé |

**Découpage des sous-titres en lignes (temps du film) :**
SB3 : 45,92–47,68 « …d'avoir accepté mon invitation : » · 49,11–51,22 « Monsieur Folly, qui est kinésithérapeute, » · 51,99–55,16 « et Dr Gueye, qui est aussi mon promotionnaire. »
SB4 : 55,41–57,71 « Nous allons donner la parole à Docteur Gueye, » · 58,35–60,40 « pharmacien, coach et écrivain. » · 61,05–63,18 « Il va nous parler de la gestion du stress. »

Le synchronisme labial est respecté partout. Quand une voix continue sur un autre plan (L-cut ou J-cut), le plan montré est un plan de coupe ou une personne qui **ne parle pas**. Exemple : Dr Gueye est montré au ralenti sur les 1,8 premières secondes du rush, avant qu'il ne prenne la parole.

## 4. Mixage audio

| Piste | Contenu | Traitement | Niveau |
|---|---|---|---|
| A1 Voix | SB1 à SB5 | Coupe-bas 90 Hz · débruitage spectral modéré (−10 dB ; −15 dB pour SB1 et SB3, sans micro) · réduction de réverbération 30 % · égaliseur −2 dB à 300 Hz, +2 dB à 3 kHz · compresseur 3:1 (seuil −24 dB) · fondus de 3 images à chaque coupe | **−16 LUFS** court terme |
| A2 Son direct | Ambiance de salle (plan 6), voix en direct de Dr Ndiaye (plans 15 et 17), voix de la participante (`17_55_19`), applaudissements (`17_53_38`) | Coupe-bas 80 Hz | −34 à −21 LUFS |
| A3 Musique | `sst/media/music/hymne_court_96s.wav` (version montée) | Égaliseur léger (+1,5 dB à 10 kHz, sa source est en mono à 72 kb/s), léger élargissement stéréo | −18 LUFS seule · **baisse automatique de −15 dB sous la voix** (attaque 120 ms, relâche 400 ms ; −14 dB sous SB5 ; −5 dB sous la question du plan 30, laissée en ambiance) |
| A4 Effets | Voir le tableau suivant | — | −26 à −18 dB |
| Master | — | Limiteur | **−14 LUFS intégrés, crête ≤ −1 dBTP** |

*Premiere Pro* : Son essentiel → Musique → Atténuation (« Ducking ») sur la piste Voix, sensibilité 6, réduction −15 dB, fondus 400 ms.
*DaVinci Resolve* : Fairlight → compresseur de la piste Musique en « side-chain » sur la piste Voix.
*CapCut* : réduire manuellement le volume de la musique à environ 18 % (−15 dB) sur la durée de chaque extrait de voix.

### Effets sonores

| Temps | Effet | Niveau |
|---|---|---|
| 00:00,00 → 01,80 | Montée de souffle (« riser ») | −24 dB |
| 00:01,20 | Scintillement doré | −26 dB |
| 00:01,80 | Impact doux, grave, sur le 1er temps fort | −18 dB |
| 00:04,56 | Souffle court (flash) | −22 dB |
| 00:05,25 · 05,94 · 06,63 | 3 « tics » cristallins (thèmes) | −26 dB |
| 00:07,32 · 08,01 · 08,70 | 3 souffles courts (portraits) | −24 dB |
| 00:10,08 | Scintillement (titre) | −22 dB |
| 00:12,50 | Souffle de vague (transition) | −20 dB |
| 00:23,86 | Bruissement doux (flash doré) | −24 dB |
| 00:45,92 | Souffle de vague | −22 dB |
| 00:48,68 · 00:51,44 | Petits bruissements (cartes) | −26 dB |
| 01:07,98 | Souffle filé | −22 dB |
| 01:24,53 | Applaudissements **réels** du rush `17_53_38` | −20 dB |
| 01:30,04 | Montée douce | −24 dB |
| 01:32,80 | Impact doux + scintillement (logos) | −20 dB |

## 5. Textes animés

**Charte :** Montserrat (ExtraBold, Bold Italic, SemiBold) + Dancing Script Bold pour le slogan et « Retour en images ».
Couleurs de l'affiche : bleu marine `#071857`, bleu roi `#102A84`, rouge `#BB2C21`, or `#E9D06F` → `#A67B45`, vert `#2C6128`, blanc `#FAF9FE`.
**Zones sûres en 9:16 :** aucun texte dans les 250 px du haut ni les 300 px du bas (interface des réseaux). Les sous-titres sont posés à y = 1480.

| Élément | Style | Animation |
|---|---|---|
| **Synthé** (nom et fonction) | Cartouche bleu roi, nom en Montserrat Bold Italic 52 px blanc, fonction en Montserrat SemiBold 30 px or, filet or de 4 px | Le filet se dessine de gauche à droite (8 images), le texte monte avec un fondu (décalage de 2 images par mot), sortie par volet (8 images) |
| **Sous-titres** | Montserrat SemiBold 44 px, blanc, boîte bleu marine à 75 %, 2 lignes maximum | Coupe sèche, calée sur les mots |
| **Pastilles** (thème) | Fond or, texte bleu marine Montserrat ExtraBold 30 px en capitales | Rebond 0 → 108 → 100 % (10 images) |
| **Titres** (« SANTÉ SANS TABOU », « ÉCHANGES ») | Montserrat ExtraBold, interlettrage large, blanc ou or | Lettre par lettre (1 image d'écart), légère montée |
| **Slogan** | Dancing Script : blanc, puis or | Écriture progressive par masque (1 s par ligne) |

| Temps | Texte (tous les mots viennent de l'affiche, du programme ou des voix) |
|---|---|
| 00:10,08 → 12,83 | **SANTÉ SANS TABOU** · *Retour en images* · Samedi 5 décembre 2026 · Thiès |
| 00:13,20 → 15,30 | École Performic · Thiès |
| 00:19,30 → 21,00 | Synthé : **Mot de bienvenue** · [nom de l'oratrice] · Alliance des Entrepreneures de Thiès |
| 00:24,20 → 29,30 | Synthé : **Dr Ndèye Khoudia Ndiaye** · Pharmacienne · Coach en santé et bien-être · pastille « Présentation » |
| 00:48,68 → 51,44 | Carte : **M. Folly** · Kinésithérapeute · pastille « Rééducation périnéale » |
| 00:47,42 → 48,80 | Étiquettes de nom sur le plan 21 : **M. Folly** (cartouche vert) · **Dr Gueye** (cartouche bleu roi), reliées à chacun par un filet or |
| 00:51,44 → 55,30 | Carte : **Dr Gueye Mame Cheikh** · Pharmacien, écrivain et coach en développement personnel et art oratoire |
| 00:55,60 → 59,40 | Synthé : **Maîtresse de cérémonie** · [nom] |
| 00:59,90 → 01:03,10 | Synthé : **Dr Gueye Mame Cheikh** · Pharmacien · Écrivain · Coach · pastille « Gestion du stress » |
| 01:03,30 → 05,22 | Pastille « Rééducation périnéale » (si le dépliant est retenu) |
| 01:08,20 → 10,50 | **ÉCHANGES** |
| 01:16,40 → 18,80 | Pastille « Questions – réponses » |
| 01:30,30 → 32,70 | *Prenez soin de vous,* / *pour une vie saine et épanouie !* |
| 01:32,80 → 01:35,90 | Logos Alliance et Santé Sans Tabou · « En partenariat avec SST Consulting » · « Formation · Samedi 5 décembre 2026 · École Performic, Thiès » |

## 6. Transitions

La règle : **coupe franche sur le temps** dans 80 % des cas. Les transitions marquées ne servent qu'à ouvrir les chapitres.

| Temps | Transition | Réglage |
|---|---|---|
| 00:01,80 | Volet en **vague rouge et bleu marine** (forme de la vague de l'affiche) | 12 images, accélération en sortie |
| 00:04,56 | Flash blanc + flou de filé | 2 + 4 images |
| 00:12,50 → 12,83 | Volet en vague | 10 images |
| 00:23,86 | **Flash doré** + reflet lumineux | 2 images + 12 images de reflet à 40 % en mode « Superposition » |
| 00:21,11 | Coupe dans le même plan masquée par un **recadrage ×1,15** | — |
| 00:45,92 | Volet en vague | 10 images |
| 01:07,98 | **Filé** dans le sens du panoramique | 6 images |
| 01:30,04 | Fondu enchaîné | 12 images |
| 01:32,80 | Passage par le bleu marine | 8 images |
| 01:35,90 → 01:36,47 | Fondu au noir | 17 images |

## 7. Étalonnage et ralentis

1. **Correction primaire par rush** : `sst/grading/primaires.tsv`, avec les réglages ffmpeg et leur équivalent température/teinte pour logiciel de montage. Les corrections principales :
   `17_54_40` et `17_55_19` : **−10 de teinte** pour retirer le magenta.
   `17_53_44` et `17_29_39` : **−650 K**, trop jaune.
   `17_30_17` et `17_30_32` : **+6 de teinte** pour compenser le vert du vidéoprojecteur.
2. **Look commun** : LUT `sst/grading/SST_Look_Navy_Gold.cube`, en calque de réglage sur toute la séquence, **opacité 70–100 %**. Contraste doux, noirs teintés bleu marine, hautes lumières légèrement dorées, saturation +8 % qui épargne les tons chair.
3. **Ralentis** : les rushes sont en 30 i/s natifs, donc l'interpolation de mouvement est obligatoire. Premiere : « Flux optique ». DaVinci : « Speed Warp ». CapCut : « Ralenti fluide ».
   **50 % maximum**, sur les plans 19, 20, 21, 25, 27, 28, 30, 32, 33, 34 et 36, et 80 % sur le plan 35. Le plan 21 finit par un **arrêt sur image** : son passage net ne dure que 0,4 s.
4. **Stabilisation** (Premiere : Stabilisation de déformation, 5 %) sur les plans 7 (programme), 25 (Dr Gueye) et 34 (applaudissements, très mobiles).

## 8. Version 16:9 (1920 × 1080)

Pas de recadrage : on n'agrandit pas une vidéo verticale de ×1,78.
- **Plans vidéo** : la vidéo 9:16 est mise à 1080 px de haut (608 × 1080) et placée à gauche (x = 220), sur un fond bleu marine avec les vagues de l'affiche en filigrane. Les synthés et sous-titres passent dans la colonne de droite (x 900 → 1820), en plus grand.
- **Cartons de l'affiche** : affiche 4:5 en pleine hauteur, centrée, sur un fond d'affiche flouté.
- Même montage, même minutage, même mixage.

## 9. Export

| Livrable | Réglages |
|---|---|
| `SST_Aftermovie_2026_9x16.mp4` | 1080 × 1920, 30 i/s, H.264 High, débit variable 2 passes à 7,5 Mb/s (pointe 10 ; fichier de 94 Mo, sous la limite de 100 Mo de GitHub), AAC 320 kb/s 48 kHz stéréo, −14 LUFS. Master à 16 Mb/s possible avec `VBR=16M MAXR=20M BUF=32M bash scripts/encode.sh` |
| `SST_Aftermovie_2026_16x9.mp4` | 1920 × 1080, mêmes réglages |
| `SST_Aftermovie_2026_WhatsApp.mp4` | 720 × 1280, environ 1,2 Mb/s vidéo + AAC 128 kb/s, pour rester sous 16 Mo (1 min 36 s) |

## 10. Ce qui manque, et la version longue de 1 min 58 s

Les rushes reçus s'arrêtent à 17h55, au moment où Dr Gueye prend la parole. **Ce plan V1 n'utilise que ce qui existe**, sans aucune scène inventée.
Pour atteindre 1 min 58 s avec l'hymne complet, sans coupe musicale, il faudrait :

1. **Les photos** des participantes et des intervenants, annoncées mais absentes du dossier.
2. **Les vidéos de Dr Gueye** (exposé sur la gestion du stress) et de **M. Folly** (rééducation périnéale), filmées par un autre téléphone ou plus tard dans la soirée.
3. L'**accueil** (15h45), la **clôture** et la **photo de groupe**.

Avec ces médias, le chapitre 4 passe à deux phrases musicales (44 s : une pour chaque intervenant, avec sa propre voix) et le chapitre 5 gagne des photos de groupe en diaporama rythmé.

**À confirmer :**
- Le nom de l'organisatrice du mot de bienvenue et celui de la maîtresse de cérémonie.
- Le dépliant « Maison du Kiné » est-il celui de M. Folly, et peut-on le montrer ?
- Les mots de SB2 et SB3, à valider à l'écoute.
- Les logos en haute définition, et l'affiche originale du graphiste.

## 11. Rendu de la V1 (9:16)

**Fichier :** `output/SST_Aftermovie_2026_9x16.mp4` (1080 × 1920, 30 i/s, 1 min 36 s), plus `output/SST_Aftermovie_2026_WhatsApp.mp4` (720 × 1280, moins de 16 Mo).

| Étape | Script | Ce qu'il fait |
|---|---|---|
| 1. Prérendu des plans | `scripts/prerender_shots.py` | Pour chacun des 29 plans vidéo : extrait exact du rush avec 10 images de marge de chaque côté pour les transitions, rotation du dépliant, stabilisation vid.stab des plans 7, 25 et 34, arrêt sur image du plan 21, correction primaire puis LUT SST, ralentis par interpolation de mouvement (compensation bidirectionnelle) |
| 2. Habillage et montage image | `render/index.html` + `render/render.js` | Compositing image par image : cartons de l'affiche, vagues, flash, filés, fondus, poussées et recadrages, synthés, pastilles, titres, sous-titres, slogan, carton final, grain léger |
| 3. Mixage | `scripts/mix_audio.py` | Voix SB1 → SB5 nettoyées, à −16 LUFS avant master, son direct, hymne avec baisse automatique de −15 dB sous les voix, effets synthétisés, master à −14 LUFS et −1 dBTP |
| 4. Encodage | `scripts/encode.sh` | H.264 High en 2 passes (16 Mb/s), Rec.709, AAC 320 kb/s, version WhatsApp |

Tout est rejouable dans l'ordre. Une correction (texte, nom, minutage) se fait dans `render/index.html` ou `edl_v1.json`, puis on relance les étapes 2 et 4. Seul un changement de plan vidéo demande l'étape 1.

**Choix provisoires de la V1, à valider :**
- Synthé du mot de bienvenue : « Mot de bienvenue · Alliance des Entrepreneures de Thiès », sans nom. Synthé « Maîtresse de cérémonie », sans nom.
- Sous-titres de SB2 et SB3 : meilleure transcription disponible.
- Le dépliant « Maison du Kiné » est montré comme prévu au plan (son lien avec M. Folly reste à confirmer).

**Confirmé par la production (6 décembre) :** l'homme au boubou blanc est **Dr Gueye** (plans 25 et 27), l'homme en chemise à motifs est **M. Folly**.
Ajout du plan 21 : M. Folly et Dr Gueye côte à côte à la table des intervenants (`17_23_28` [26,55 → 27,00]), avec leurs étiquettes de nom, sous la voix de Dr Ndiaye qui les remercie.
