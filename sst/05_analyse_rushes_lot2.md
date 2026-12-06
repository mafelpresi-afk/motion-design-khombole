# Aftermovie SST — Analyse des rushes, lot 2

**Source :** 16 fichiers `.mov` envoyés dans la conversation (IMG_4791 → IMG_4826), copiés dans `sst/media/lot2/`.
**Caméra :** iPhone 13 Pro Max, HEVC 1080p, 30 i/s, tous **verticaux** (rotation −90°), son AAC stéréo.
**Heure de tournage :** samedi 5 décembre 2026, de 17h28 à 18h29 : ce lot couvre la fin de l'exposé de Dr Ndiaye,
puis **l'exposé de Dr Gueye** (gestion du stress) et **l'intervention de M. Folly** (rééducation périnéale), qui manquaient au lot 1.

## 1. Constats qui déterminent le montage V2

1. **Doublons.** `IMG_4826` a été envoyé deux fois (fichiers identiques). `IMG_4796` et `IMG_4802` sont identiques, octet pour octet,
   aux rushes `17_29_11` et `17_32_51` du lot 1. Il reste **13 rushes nouveaux**, soit 2 min 15 s.
2. **Identités vérifiées à l'image**, en comparant avec le contrechamp de la table des intervenants (`17_23_28`, 26,8 s) :
   - **Dr Gueye** : lunettes, grand boubou blanc à rayures noires (`IMG_4817`, `IMG_4818`, et sa manche dans `IMG_4822`) ;
   - **M. Folly** : barbe, chemise à motifs vert et brun (`IMG_4826`) ;
   - **Dr Ndiaye** : foulard et robe noir et or (`IMG_4819`).
3. **Langues.**
   - **M. Folly parle un français clair** : deux phrases sont utilisables telles quelles, sans sous-titres.
   - **Dr Gueye et la participante de `IMG_4812` s'expriment surtout en wolof.** La transcription automatique (Whisper large-v3 et turbo, avec ou sans détection de langue) ne donne rien de fiable.
   - Leurs voix sont donc utilisées **comme son direct, synchrone avec l'image** (prise de parole, rires de la salle), sans prétendre en restituer les mots.
4. **Réactions du public : le lot en est riche.**
   - rires francs (`IMG_4817`, `IMG_4822`) ;
   - Dr Ndiaye qui rit et applaudit (`IMG_4819`) ;
   - **exercice de détente, bras levés** pendant l'exposé sur le stress (`IMG_4822`) ;
   - participantes qui filment avec leur téléphone (`IMG_4798`, `IMG_4821`) ;
   - plans d'écoute (`IMG_4791` → `IMG_4795`).
5. **Aucun logo SST n'apparaît dans les vidéos.**
   - Les seuls éléments de marque visibles sont le kakémono de l'Alliance et le programme imprimé.
   - La mise en valeur de SST passe donc par l'habillage : voir le plan de montage V2, section 3.
6. **Caméra souvent mobile.** Les passages filés sont écartés. Les meilleurs fragments sont stabilisés (vid.stab) et, pour les gestes, ralentis à 50–60 % par interpolation de mouvement.

## 2. Chronologie (heures de création des fichiers)

| Heure | Rush | Moment |
|---|---|---|
| 17h28–17h29 | `IMG_4791` → `IMG_4798` | Participantes attentives pendant l'exposé de Dr Ndiaye |
| 17h57 | `IMG_4812` | Une participante prend la parole (échange après l'exposé de Dr Ndiaye) |
| 18h02 | `IMG_4817`, `IMG_4818` | **Dr Gueye** parle debout, micro en main, et descend dans l'assistance ; rires |
| 18h11 | `IMG_4819` | **Dr Ndiaye rit et applaudit** |
| 18h16 | `IMG_4821` | Participantes qui filment |
| 18h23 | `IMG_4822` | **Exercice bras levés**, rires (Dr Gueye passe avec le micro) |
| 18h28 | `IMG_4826` | **M. Folly** parle debout, parmi les participantes |

## 3. Fiche par rush

**N** = netteté, **S** = stabilité, **E** = exposition, sur 5. Les fenêtres sont en secondes dans le rush, mesurées (netteté, mouvement) puis vérifiées sur les planches `media/analysis/lot2/sheets/`.

| Rush | Durée | Contenu | N/S/E | Son | Fenêtres utiles | Verdict |
|---|---|---|---|---|---|---|
| `IMG_4791` | 3,5 s | Participante (haut blanc ajouré) : la caméra monte de la table (programme, bouteille) vers son visage | 4/3/4 | « Merci. Allez, bravo ! » (faible) | 2,0–3,5 | ✅ Plan d'écoute |
| `IMG_4792` | 2,9 s | Participante à lunettes (robe rouge, blanc et noir), regard caméra | 3/5/4 | Bruit fort à 2 s | 0,2–1,9 | ⚠️ Regard caméra : peu naturel |
| `IMG_4793` | 2,9 s | Participante (foulard et robe wax bleu et rose), une autre en orange derrière, très attentives | 5/4/4 | — | 0,5–2,9 | ✅ **Meilleur plan d'écoute** |
| `IMG_4794` | 2,4 s | Participante en noir, écoute | 3/5/3 | — | 0–2,4 | ✅ Secondaire (un peu doux) |
| `IMG_4795` | 2,2 s | Participante en blouse blanche, lunettes | 4/4/4 | — | 0,8–2,2 | ✅ Plan d'écoute |
| `IMG_4796` | 4,5 s | = `17_29_11` (lot 1) | | | | Doublon |
| `IMG_4798` | 8,8 s | Panoramique lent sur l'assistance : une participante **filme avec son téléphone**, puis les rangées | 4/3/4 | Ambiance | 0–2,8 ; 5,8–8,7 | ✅ Engagement du public |
| `IMG_4802` | 12,1 s | = `17_32_51` (lot 1) | | | | Doublon |
| `IMG_4812` | 28,5 s | **Une participante prend la parole** au micro (haut bordeaux, sac rose), très expressive | 5/5/4 | Micro, bon (15,6 dB), en wolof | 5–27 | ✅ **Échange** (son direct) |
| `IMG_4817` | 15,7 s | **Dr Gueye debout, micro en main**, au fond (0,8–3,6) ; la caméra s'approche (3,7–5,6) ; il descend vers l'assistance (5,7–7,3) ; **la salle rit** (8,0–10,2) | 4/3/4 | Sa voix au micro (surtout wolof), rires | 0,8–5,6 ; 8,0–10,2 ; 10,4–15,6 | ✅ **Clé : Dr Gueye** |
| `IMG_4818` | 12,5 s | Assistance qui filme et sourit ; Dr Gueye passe entre les rangs (5,0–7,5) | 3/2/4 | Voix, rires | 0–2,8 ; 8,5–12,5 | ⚠️ Mobile, fragments seulement |
| `IMG_4819` | 7,9 s | **Dr Ndiaye rit aux éclats et applaudit**, assise près du vidéoprojecteur | 5/4/5 | Rires, applaudissements | 2,6–7,6 | ✅ **Réaction clé** |
| `IMG_4821` | 5,2 s | Participantes qui **filment avec leur téléphone** | 4/4/4 | Ambiance | 0–4,2 | ✅ Engagement |
| `IMG_4822` | 17,7 s | **Exercice : les participantes lèvent les bras** en riant (2,8–4,7) ; une participante en rouge rit (5,2–6,1) ; une participante en blanc parle et rit (13,4–17,3) | 3/2/4 | Brouhaha joyeux continu | 2,9–4,6 (ralenti) ; 5,25–6,1 ; 13,5–17,3 | ✅ **Moment fort** (gestion du stress) |
| `IMG_4826` | 17,5 s | **M. Folly debout, micro en main**, parmi les participantes (0–2,9) ; panoramique filé sur la salle (3–11 ; net à 4,4–5,9 : participante au foulard rose) ; **gros plan de M. Folly** (11,7–17,3) | 4/3/4 | Micro, français clair | 0–2,9 ; 4,4–5,9 ; 12,0–17,5 | ✅ **Clé : M. Folly** |

## 4. Paroles de M. Folly retenues (sans sous-titres)

Les coupes sont placées sur les creux d'énergie de la voix : 3,52 s, puis la pause de 14,6 à 15,6 s.

| Extrait | Rush [in–out] | Texte (Whisper large-v3, recoupé) |
|---|---|---|
| F1 | `IMG_4826` [0,00–3,55] | « On va discuter en détail et à fond de ce problème. » |
| F2 | `IMG_4826` [12,05–17,10] | « On a dit dans le programme : la rééducation périnéale. Donc, c'est dans un contexte global. » |
| (non retenu) | `IMG_4826` [3,52–11,50] | « …ou bien de cette question de santé physique de la femme… sur le plan uro-gynécologique et obstétrique. » |

## 5. Mesures

- Audio : `media/analysis/lot2/audio_qc.log`.
- Image, seconde par seconde : `media/analysis/lot2/video_qc.json`.
- Transcriptions : `media/analysis/lot2/transcripts_v3.json`.
- Les dominantes couleur sont faibles (a* de 1,6 à 10, b* de 0,6 à 8,9). `IMG_4793` est la plus chaude (a* = 10,1 : wax rose).
  L'étalonnage primaire (`grading/primaires.tsv`) est complété pour ce lot, puis le look commun `SST_Look_Navy_Gold.cube` s'applique.
