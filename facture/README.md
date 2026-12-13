# Factures — vente de vêtements et shooting de lancement

Deux modèles à remplir, dans le même style, à ouvrir dans un navigateur (Chrome, Safari, Edge…).

| Fichier | Rôle |
|---|---|
| `index.html` | Facture client pour la vente de vêtements (lancement de collection, précommandes, boutique) |
| `exemple-facture.pdf` | Exemple de PDF vêtements tel que le client le reçoit (client et articles fictifs) |
| `shooting.html` | Facture, devis ou facture proforma pour les prestations d'un shooting photo / vidéo |
| `exemple-facture-shooting.pdf` | Exemple de PDF shooting (client, prix et conditions fictifs) |

## Facture vêtements (`index.html`)

- **En-tête de la marque** : logo (bouton « Ajouter votre logo »), nom, adresse, téléphone / WhatsApp, Instagram, NINEA / RCCM.
  Ces informations restent enregistrées dans le navigateur pour les factures suivantes.
- **Type de document** : Facture, Facture proforma (pour les précommandes) ou Reçu.
- **Numéro automatique** : « Nouvelle facture » passe de `FAC-2026-001` à `FAC-2026-002`, vide le client et les articles, et garde la marque.
- **Articles** : désignation, taille, quantité, prix unitaire ; le montant de chaque ligne se calcule seul.
- **Totaux en FCFA** : sous-total, remise de lancement (%), livraison, TVA 18 % (à cocher seulement si l'entreprise y est assujettie),
  total, acompte versé et reste à payer. Les lignes à zéro n'apparaissent pas sur le PDF.
- **Montant en lettres** : « Arrêtée la présente facture à la somme de … francs CFA ».
- **Paiement** : Espèces, Wave, Orange Money, Free Money, virement ou carte.
- **Boutons** : « Télécharger le PDF » (format A4), « Copier pour WhatsApp » (récapitulatif texte à coller au client),
  « Imprimer », « Nouvelle facture ». Une suppression ou une nouvelle facture peut être annulée pendant quelques secondes.

Le téléchargement du PDF a besoin d'une connexion internet (deux bibliothèques chargées depuis cdnjs : html2canvas 1.4.1 et jsPDF 2.5.1).

## Facture shooting (`shooting.html`)

- **Type de document** : Facture, Devis ou Facture proforma (« Arrêté le présent devis… » s'adapte).
- **En-tête** : studio ou photographe (logo, coordonnées, NINEA / RCCM), numéro `SH-2026-001`, date du document,
  date et lieu du shooting, objet.
- **Client** : marque, contact, adresse.
- **Prestations** : désignation, unité (jour, photo, personne, forfait…), quantité, prix unitaire.
  Des boutons ajoutent en un clic les prestations courantes avec un prix indicatif à ajuster : photographe (journée ou demi-journée),
  retouche photo, vidéo reel, mannequin, maquillage et coiffure, stylisme, location du lieu, transport, heure supplémentaire.
- **Livrables et droits** : nombre de photos et vidéos livrées, délai de livraison, droits d'utilisation des images (supports, durée).
- **Totaux en FCFA** : sous-total, remise (%), TVA 18 % optionnelle, total, acompte (bouton « 50 % ») et reste à payer, montant en lettres.
- **Conditions** : texte modifiable (acompte, report, annulation, heures supplémentaires) et case « Bon pour accord » à signer.
- Mêmes boutons que la facture vêtements : PDF A4, récapitulatif WhatsApp, impression, nouveau document avec annulation possible.
