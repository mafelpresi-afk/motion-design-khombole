# Facture client — vente de vêtements

Modèle de facture à remplir pour la vente de vêtements (lancement de collection, précommandes, ventes en boutique).

| Fichier | Rôle |
|---|---|
| `index.html` | La facture à remplir : ouvrez-la dans un navigateur (Chrome, Safari, Edge…) |
| `exemple-facture.pdf` | Exemple de PDF tel que le client le reçoit (client et articles fictifs) |

## Ce que fait la facture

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
