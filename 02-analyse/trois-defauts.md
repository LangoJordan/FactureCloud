# TP3-TP4 — Analyse de trois défauts

Date : 2026-12-01

Les attentes sont calculées à partir des règles écrites dans les docstrings et du
scénario client, avant les exécutions consignées. La source `fonctions_s3.py` est
conservée sans modification.

## Règles des fonctions

- `calculer_tva` : appliquer 19,25 % au montant HT et arrondir au franc le plus
  proche; une valeur exactement à mi-chemin s'arrondit vers le haut.
- `total_facture` : additionner quantité × prix unitaire pour toutes les lignes; une
  facture vide vaut 0.
- `niveau_relance` : niveau 1 au-delà de 7 jours, niveau 2 au-delà de 15 jours,
  niveau 3 au-delà de 30 jours; avant ces seuils, niveau 0. L'exemple du client
  précise que 15 jours reste au niveau 1.

## Fonction 1 — `calculer_tva`

| Montant HT | Calcul à la main (`montant × 0,1925`) | Attendu | Obtenu | Verdict |
|---:|---:|---:|---:|---|
| 100 | 19,25 | 19 |  |  |
| 150 | 28,875 | 29 |  |  |
| 200 | 38,5 | 39 |  |  |
| 600 | 115,5 | 116 |  |  |
| 1 000 | 192,5 | 193 |  |  |
| 3 000 | 577,5 | 578 |  |  |
| 5 000 | 962,5 | 963 |  |  |

### Expérience sur `round`

| Valeur | Résultat observé |
|---:|---:|
| `round(0.5)` | À relever après exécution |
| `round(1.5)` | À relever après exécution |
| `round(2.5)` | À relever après exécution |
| `round(3.5)` | À relever après exécution |
| `round(38.5)` | À relever après exécution |
| `round(115.5)` | À relever après exécution |

## Fonction 2 — `total_facture`

Attendu calculé à la main : total = somme de quantité × prix unitaire, y compris
toutes les lignes; une liste vide vaut 0.

| Cas | Lignes | Attendu | Obtenu | Verdict |
|---|---|---:|---:|---|
| a | aucune ligne | 0 |  |  |
| b | une ligne : (2, 5 000) | 10 000 |  |  |
| c | deux lignes : (2, 5 000) et (1, 3 000) | 13 000 |  |  |
| d | trois lignes : (1, 100), (1, 200) et (1, 300) | 600 |  |  |

## Fonction 3 — `niveau_relance`

Attendu tiré des seuils « au-delà de 7, 15 et 30 jours » et de l'exemple client
« 15 jours = niveau 1 ».

| Jours de retard | 0 | 6 | 7 | 8 | 14 | 15 | 16 | 29 | 30 | 31 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Attendu | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 |
| Obtenu |  |  |  |  |  |  |  |  |  |  |
| Verdict |  |  |  |  |  |  |  |  |  |  |

## Chaînes d'analyse

À compléter après les exécutions, en séparant le résultat visible par l'utilisateur
(défaillance), la ligne fautive (défaut) et la cause humaine probable (erreur).

### Fonction 1

| Maillon | Analyse |
|---|---|
| Défaillance observée | À compléter après exécution. |
| Attendu et source | Voir tableau ci-dessus; règle de la docstring de `calculer_tva`. |
| Défaut | À compléter après lecture du code. |
| Erreur probable | À compléter. |
| Origine | À compléter : exigences, conception, codage, test et données, environnement et configuration, ou documentation. |
| Correction suggérée | À compléter. |

### Fonction 2

| Maillon | Analyse |
|---|---|
| Défaillance observée | À compléter après exécution. |
| Attendu et source | Voir tableau ci-dessus; règle de la docstring de `total_facture`. |
| Défaut | À compléter après lecture du code. |
| Erreur probable | À compléter. |
| Origine | À compléter parmi les six catégories. |
| Correction suggérée | À compléter. |

### Fonction 3

| Maillon | Analyse |
|---|---|
| Défaillance observée | À compléter après exécution. |
| Attendu et source | Voir tableau ci-dessus; règle et exemple du client dans la docstring de `niveau_relance`. |
| Défaut | À compléter après lecture du code. |
| Erreur probable | À compléter. |
| Origine | À compléter parmi les six catégories. |
| Correction suggérée | À compléter. |

## Synthèse et réponse à la direction

| Fonction | Origine | Cas en écart | Gravité pour le client |
|---|---|---|---|
| `calculer_tva` | À compléter. | À compléter. | À compléter. |
| `total_facture` | À compléter. | À compléter. | À compléter. |
| `niveau_relance` | À compléter. | À compléter. | À compléter. |

### Réponse sur le ticket TVA

À compléter après l'analyse.
