# Aftermovie SST — Analyse de la musique

**Source :** `JOJ_DAKAR_2026___Hymne_des_Jeux_Olympiques_de_la_Jeunesse_AI_MUSIC.mp4` (fourni par la production)
**Usage :** piste audio uniquement (l'image n'est pas utilisée).

## Fiche technique

| Mesure | Valeur | Conséquence pour le montage |
|---|---|---|
| Durée | 122,3 s (musique audible de 0,9 s à ≈ 118,5 s) | Morceau entier = film de **1 min 58 s** avec sa vraie fin, sans coupe musicale |
| Format audio | AAC mono, 44,1 kHz, 72 kb/s | Qualité moyenne : léger élargissement stéréo et égalisation au mixage. Une source de meilleure qualité serait préférable si elle existe |
| Voix chantée | Aucune : la transcription automatique ne trouve aucune parole | Ne masque pas les prises de parole des intervenants |
| Sonie intégrée | −21,7 LUFS, crête vraie −7,2 dBFS, plage dynamique 4 LU | Morceau régulier, à remonter puis à baisser sous les voix |
| Tempo | **87,04 BPM** (temps = 0,689 s, mesure de 4 temps = 2,757 s) | Les coupes se calent sur ces temps |
| 1er temps fort | 1,80 s | Origine de la grille de montage |

## Grille des mesures (temps forts, en secondes)

```
1.80  4.56  7.32 10.08 12.83 15.59 18.35 21.11 | 23.86 26.62 29.38 32.13 34.89 37.65 40.41 43.16
45.92 48.68 51.44 54.19 56.95 59.71 62.47 65.22 | 67.98 70.74 73.49 76.25 79.01 81.77 84.52 87.28
90.04 92.80 95.55 98.31 101.07 103.83 106.58 109.34 | 112.10 114.86 117.61
```

## Structure musicale : phrases de 8 mesures, soit 22,05 s

| Partie | Temps | Caractère, d'après l'énergie et la brillance du spectre | Chapitre du film proposé |
|---|---|---|---|
| Amorce | 0,0 – 1,8 s | Attaque, montée | Noir puis apparition de l'affiche |
| A | 1,80 – 23,86 s | Retenue (−26 à −29 dB), creux vers 14–22 s | Intro cinématographique avec l'affiche, puis accueil et installation |
| B | 23,86 – 45,92 s | Montée progressive, plus brillante dès 31 s | Dr Ndèye Khoudia Ndiaye, directrice et présentatrice |
| C | 45,92 – 67,98 s | Plein régime stable (−24 dB) | Dr Gueye Mame Cheikh et M. Folly |
| D | 67,98 – 90,04 s | Partie la plus brillante, sommet du morceau | Formation, échanges, interactions (montage rythmé) |
| E | 90,04 – 112,10 s | Puissante, grave plein (−23 dB) | Moments collectifs, ralentis, émotion |
| Fin | 112,10 – 118,5 s | Dernier accord vers 116,5 s, extinction ≈ 118,5 s | Conclusion institutionnelle, logos, fondu au noir |

Les limites détectées automatiquement (4,25 · 23,5 · 45,5 · 63 · 79,5 · 84,5 · 90 · 95,5 · 100,75 · 106,5 · 112,25 · 117,25 s)
tombent sur la grille de mesures : les coupes principales seront placées sur ces temps forts.

## Règles audio retenues

- Musique sous les discours : **−15 dB** par rapport à la musique seule (baisse automatique déclenchée par la voix, attaque 120 ms, relâche 400 ms). Réglage retenu au mixage V1 : −20 dB faisait presque disparaître l'hymne (25 LU sous les voix).
- Voix des intervenants : nettoyage du souffle et de la salle, filtre coupe-bas à 90 Hz, compression douce, cible ≈ −16 LUFS sur les extraits.
- Mixage final : **−14 LUFS intégrés**, crête vraie ≤ −1 dBTP (normes Facebook, YouTube, Instagram et WhatsApp).
- Version courte possible : on retire une phrase de 8 mesures (22,05 s), coupe invisible d'un temps fort à l'autre, ce qui donne 1 min 36 s.

Scripts : `sst/scripts/beatgrid.py` (tempo et mesures), `sst/scripts/music_analysis.py` (énergie et sections), `sst/scripts/lyrics_check.py` (recherche de paroles).
