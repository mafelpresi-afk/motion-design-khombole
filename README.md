# Khombole — Meilleur Maire du Sénégal 2026 (motion design)

Vidéo institutionnelle de 45 s célébrant la distinction de **M. Magueye Boye, maire de Khombole**,
réalisée à partir de l'affiche originale (portraits, trophée et fond « Hôtel de ville » conservés tels quels).

**Rendus finaux :**

| Fichier | Format | Usage |
|---|---|---|
| `output/Khombole_Meilleur_Maire_2026.mp4` | 1920×1080 (16:9) | YouTube, Facebook, écrans, TV |
| `output/Khombole_Meilleur_Maire_2026_vertical.mp4` | 1080×1920 (9:16) | Reels, TikTok, Stories, Shorts, statut WhatsApp |

Les deux : 45 s, 30 i/s, H.264 High, AAC 48 kHz stéréo, −14,5 LUFS, même bande son et même minutage.
La version verticale est recomposée scène par scène (pas un recadrage) et garde les textes hors des zones
masquées par l'interface des réseaux (haut ≈ 250 px, bas ≈ 300 px).

## Découpage

| Temps | Scène | Voix off (calée sur l'animation) |
|---|---|---|
| 0 – 5 s | Introduction : étoile dorée, *Commune de Khombole*, *Département de Thiès – Sénégal*, *Fierté du Sénégal* | « Il est des distinctions qui récompensent l'excellence… » |
| 5 – 12 s | La distinction : balayage aux couleurs du drapeau, *Distinction – Édition 2026*, titre + impact + balayage doré | « Aujourd'hui, Khombole est à l'honneur. » |
| 12 – 22,2 s | Le lauréat : portraits en parallaxe, *M. Magueye Boye*, *Maire de Khombole*, Engagement / Leadership / Excellence / Service aux populations | « Monsieur Magueye Boye, maire de la commune de Khombole… » |
| 22,2 – 33,6 s | La consécration : trophée avec halo, rayons et particules, *Lauréat du Grand Prix des Meilleurs Maires du Sénégal* | « Une consécration… » puis « Lauréat du Grand Prix… » |
| 33,6 – 38,9 s | Hommage : portraits, sceau, bandeau crème et citation | (musique seule, temps de lecture) |
| 38,9 – 45 s | Signature : *Félicitations Monsieur le Maire !*, *Khombole à l'honneur*, *Fierté du Sénégal*, fondu au noir | « Félicitations, Monsieur le Maire. Khombole à l'honneur… » |

Les bornes des scènes 3 à 6 ont été décalées de moins de 1,5 s par rapport au brief pour que chaque texte apparaisse au moment exact où la voix off le prononce.

## Chaîne de production

| Fichier | Rôle |
|---|---|
| `src/index.html` | Animation complète (HTML/CSS/Canvas), pilotée par `renderFrame(t)` : rendu déterministe image par image |
| `src/index_vertical.html` | Même animation recomposée en 1080×1920 (`PAGE=index_vertical.html VW=1080 VH=1920 node render.js frames <dir>`) |
| `src/render.js` | Capture Playwright/Chromium (`node render.js frames <dir>`, ou `stills <dir> t1 t2…` pour des aperçus) |
| `src/audio_mix.py` | Montage musical, placement de la voix off, ducking, SFX synthétisés (whoosh, golden shimmer, impact), export |
| `src/key.py`, `src/trophy2.py`, `src/bgplate.py`, `src/finalize_assets.py` | Extraction des calques depuis l'affiche : détourage des portraits par incrustation (fond vert), trophée agrandi ×4 (LapSRN), fond inpainté |
| `src/transcribe.py` | Transcription horodatée de la voix off (Whisper small, sherpa-onnx) |
| `src/mdx.py`, `src/editpoint.py` | Contrôle de la musique (séparation MDX-Net : piste déjà instrumentale) et recherche du point de montage musical |
| `assets/` | Calques images et polices (Playfair Display, Montserrat) |

### Reconstruire

```bash
cd src
node render.js frames /tmp/frames 30 45 4
python3 audio_mix.py <musique.mp4> <voix_off.mp3> /tmp/mix.wav
# normalisation -14,5 LUFS + limiteur, puis encodage :
ffmpeg -framerate 30 -i /tmp/frames/f_%05d.jpg -i /tmp/mix_final.wav -c:v libx264 -preset slow -crf 16 \
  -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart ../output/Khombole_Meilleur_Maire_2026.mp4
```
