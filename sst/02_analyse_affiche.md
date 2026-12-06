# Aftermovie SST — Analyse de l'affiche officielle

**Source Dropbox :** `Photo-05-12-2026-19-25-07.jpg`, capture d'écran de téléphone prise le 05/12/2026 à 19:25.
**Fichier de travail :** `sst/media/dropbox/photos/affiche_SST_crop.png`, affiche seule sans les bandes floues de la capture.

## Fiche technique

| Mesure | Valeur | Conséquence |
|---|---|---|
| Fichier reçu | 1284 × 1745 px, JPEG | Capture d'écran : bandes floues en haut (0–88 px) et en bas (1695–1745 px) |
| Affiche utile | **1284 × 1606 px** (format 4:5), lignes 89 à 1694 | Recadrage net, aucune perte |
| Netteté | Bonne pour une capture (variance du Laplacien 459), légère compression | Pleine hauteur en 1080p : très net (affiche réduite à 0,67×) |
| Limite de zoom | Les portraits font environ 580 px de large | Pas plus de **×1,4 à l'écran** sur un détail, sinon flou. Le fichier original du graphiste (PNG ou PDF) permettrait des zooms plus serrés |

## Contenu (repris textuellement, sans rien inventer)

- **Organisateur :** Alliance des Entrepreneures de Thiès, en partenariat avec **SST Consulting** (logo « Santé Sans Tabou »)
- **Titre :** *Formation* sur le thème : **Hygiène · Santé de la femme · Gestion du stress**
- **Présentation :** **Dr Ndèye Khoudia Ndiaye**, pharmacienne et coach en santé et bien-être
- **Intervenant :** **Dr Gueye Mame Cheikh**, pharmacien, écrivain et coach en développement personnel et art oratoire
- **Intervenant :** **M. Folly**, kinésithérapeute
- **Infos :** Samedi 5 décembre (2026) · 16h · École Performic, rond-point du Stade Lat Dior
- **Slogan :** « Prenez soin de vous, pour une vie saine et épanouie ! »

## Palette relevée sur l'affiche (valeurs exactes)

| Rôle | Couleur | Hex | Usage dans le film |
|---|---|---|---|
| Bleu marine | ■ | `#071857` | Fonds des titres, bandeaux, fondus de transition |
| Bleu roi | ■ | `#102A84` | Cartouches des noms, dégradés |
| Bleu clair | ■ | `#477FE9` | Reflets, filets lumineux |
| Rouge | ■ | `#BB2C21` (vif `#DA352A`) | Vagues de transition, soulignés, accent « Santé Sans Tabou » |
| Or | ■ | `#E9D06F` → `#A67B45` (dégradé) | Contours, liserés animés, mots-clés, particules |
| Vert | ■ | `#2C6128` (vif `#8BBD3D`) | Cartouche de M. Folly, logo Santé Sans Tabou |
| Blanc | ■ | `#FAF9FE` | Texte principal, fonds clairs |

**Typographie du film :** l'affiche utilise un sans-serif gras italique pour les noms et une écriture manuscrite pour *Formation* et le slogan.
Le film reprend ce couple : **Montserrat ExtraBold et Bold Italic** pour les noms, les fonctions et les titres de chapitre,
plus **une seule** écriture manuscrite d'accent (Dancing Script Bold, licence libre OFL) pour *Formation* et le slogan final.

## Zones de l'affiche utilisées pour l'intro animée

Coordonnées en pixels dans `affiche_SST_crop.png`, au format x0, y0 → x1, y1.

| # | Élément | Zone | Animation prévue |
|---|---|---|---|
| 1 | Logo et nom Alliance | 40,15 → 660,175 | Révélation par la vague rouge, liseré or |
| 2 | Partenariat SST Consulting et logo Santé Sans Tabou | 280,185 → 660,285 | Apparition en fondu et montée |
| 3 | Bandeau *Formation* et « sur le thème » | 25,270 → 680,470 | Balayage lumineux doré |
| 4 | Les 3 thèmes | 85,470 → 600,735 | Une pastille par temps musical |
| 5 | Dr Ndèye Khoudia Ndiaye et son cartouche | 700,0 → 1284,700 | Poussée lente avec parallaxe |
| 6 | Dr Gueye Mame Cheikh | 10,760 → 640,1190 | Volet gauche du triptyque |
| 7 | M. Folly | 650,760 → 1280,1190 | Volet droit du triptyque |
| 8 | Barre date, heure, lieu | 25,1190 → 1262,1330 | Bandeau d'infos bas d'écran |
| 9 | Slogan | 200,1330 → 1000,1480 | Repris en conclusion du film |
| 10 | Pied « Alliance des Entrepreneures de Thiès » | 900,1480 → 1270,1570 | Signature finale |

Les zones 5 à 7 servent aussi de **références visuelles** pour reconnaître chaque intervenant dans les rushes : présentation, puis interventions.

Script : `sst/scripts/poster_analysis.py`.
