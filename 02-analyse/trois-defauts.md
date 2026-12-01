# TP3-TP4 — Analyse de trois défauts

Date : 2026-12-01

Les attentes sont calculées à partir des règles écrites dans les docstrings et du
scénario client, avant les exécutions consignées. La source `fonctions_s3.py` est
conservée sans modification.

## Capture de l'exécution Python

![Capture des résultats d'exécution des trois fonctions de TP3](preuves/resultats-tp3.png)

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
| 100 | 19,25 | 19 | 19 | Conforme |
| 150 | 28,875 | 29 | 29 | Conforme |
| 200 | 38,5 | 39 | 38 | Écart |
| 600 | 115,5 | 116 | 116 | Conforme |
| 1 000 | 192,5 | 193 | 192 | Écart |
| 3 000 | 577,5 | 578 | 578 | Conforme |
| 5 000 | 962,5 | 963 | 962 | Écart |

### Expérience sur `round`

| Valeur | Résultat observé |
|---:|---:|
| `round(0.5)` | 0 |
| `round(1.5)` | 2 |
| `round(2.5)` | 2 |
| `round(3.5)` | 4 |
| `round(38.5)` | 38 |
| `round(115.5)` | 116 |

`round` suit l'arrondi au pair : à mi-chemin, Python choisit l'entier pair le plus
proche. Cela explique les écarts pour 200, 1 000 et 5 000, mais pas pour 600 et 3 000,
dont l'entier arrondi au pair est aussi celui attendu.

## Fonction 2 — `total_facture`

Attendu calculé à la main : total = somme de quantité × prix unitaire, y compris
toutes les lignes; une liste vide vaut 0.

| Cas | Lignes | Attendu | Obtenu | Verdict |
|---|---|---:|---:|---|
| a | aucune ligne | 0 | `None` | Écart |
| b | une ligne : (2, 5 000) | 10 000 | 10 000 | Conforme |
| c | deux lignes : (2, 5 000) et (1, 3 000) | 13 000 | 10 000 | Écart |
| d | trois lignes : (1, 100), (1, 200) et (1, 300) | 600 | 100 | Écart |

## Fonction 3 — `niveau_relance`

Attendu tiré des seuils « au-delà de 7, 15 et 30 jours » et de l'exemple client
« 15 jours = niveau 1 ».

| Jours de retard | 0 | 6 | 7 | 8 | 14 | 15 | 16 | 29 | 30 | 31 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Attendu | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 |
| Obtenu | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 |
| Verdict | Conforme | Conforme | Écart | Conforme | Conforme | Écart | Conforme | Conforme | Écart | Conforme |

## Chaînes d'analyse

L'analyse ci-dessous sépare le résultat visible par l'utilisateur (défaillance), la
ligne fautive (défaut) et la cause humaine probable (erreur).

### Fonction 1

| Maillon | Analyse |
|---|---|
| Défaillance observée | La TVA est inférieure d'un franc à l'attendu pour 200, 1 000 et 5 000 FCFA HT. |
| Attendu et source | 39, 193 et 963 FCFA; règle de la docstring : une demi-unité s'arrondit vers le haut. |
| Défaut | `fonctions_s3.py`, ligne 14 : `return round(tva)` utilise l'arrondi au pair de Python. |
| Erreur probable | La personne a supposé que `round` appliquait toujours l'arrondi scolaire au supérieur en cas de demi-unité. |
| Origine | Codage. |
| Correction suggérée | Appliquer explicitement un arrondi décimal « moitié vers le haut » et conserver des tests pour 38,5, 192,5 et 962,5. |

### Fonction 2

| Maillon | Analyse |
|---|---|
| Défaillance observée | Une facture vide donne `None`; une facture de plusieurs lignes ne comptabilise que la première. |
| Attendu et source | 0, 13 000 et 600 pour les cas a, c et d; la docstring demande la somme de toutes les lignes et 0 pour une liste vide. |
| Défaut | `fonctions_s3.py`, ligne 27 : `return total` est dans la boucle `for`, et il n'existe pas de retour après la boucle. |
| Erreur probable | La personne a indenté le retour comme s'il devait être exécuté après le calcul de chaque ligne, plutôt qu'après toutes les lignes. |
| Origine | Codage. |
| Correction suggérée | Déplacer `return total` après la boucle; la valeur initiale à 0 couvrira aussi la liste vide. |

### Fonction 3

| Maillon | Analyse |
|---|---|
| Défaillance observée | Les niveaux sont trop élevés exactement à 7, 15 et 30 jours; les autres valeurs testées sont conformes. |
| Attendu et source | À 7, 15 et 30 jours : niveaux 0, 1 et 2; règles « au-delà de » et exemple explicite du client à 15 jours dans la docstring. |
| Défaut | `fonctions_s3.py`, lignes 37, 39 et 41 : les seuils utilisent `>=` au lieu de `>`. |
| Erreur probable | La personne a inclus le jour du seuil alors que la règle client ne commence le niveau qu'après ce jour. |
| Origine | Codage. |
| Correction suggérée | Utiliser des comparaisons strictes `>` et conserver les cas de test sur chaque jour seuil. |

## Synthèse et réponse à la direction

| Fonction | Origine | Cas en écart | Gravité pour le client |
|---|---|---|---|
| `calculer_tva` | Codage | Certains montants dont la TVA finit exactement par 0,5. | Moyenne : l'écart vaut un franc et dépend du montant, mais touche directement la somme facturée. |
| `total_facture` | Codage | Toute facture de plusieurs lignes et la facture vide; le cas à une ligne passe. | Forte : des lignes sont omises du montant total ou une facture vide n'a pas de total. |
| `niveau_relance` | Codage | Quelques valeurs exactement aux seuils 7, 15 et 30 jours. | Moyenne : les relances peuvent être déclenchées un jour trop tôt. |

### Réponse sur le ticket TVA

Le calcul applique bien 19,25 %, mais l'arrondi ne suit pas la règle convenue lorsqu'il
tombe exactement entre deux francs. Dans nos essais, l'écart apparaît pour 200, 1 000
et 5 000 FCFA HT; les autres montants testés sont conformes. Nous proposons de corriger
l'arrondi et d'ajouter des contrôles sur ces montants limites avant la prochaine facture.

---

## TP4 — Attendus et approfondissement

Les tableaux suivants reprennent les règles des docstrings. Les attendus ont été
enregistrés dans Git avant les nouvelles exécutions TP4.

### Cas attendus

#### `calculer_tva`

Règle source : « 19,25 % du montant hors taxe (HT), arrondie au franc le plus proche.
Quand le calcul tombe exactement à mi-chemin, on arrondit vers le haut. »

| Entrée (montant HT) | Attendu | Obtenu | Verdict |
|---:|---:|---:|---|
| 100 | 19 | 19 | Conforme |
| 200 | 39 | 38 | Écart |
| 600 | 116 | 116 | Conforme |
| 1 000 | 193 | 192 | Écart |
| 5 000 | 963 | 962 | Écart |

#### `total_facture`

Règle source : « Le total est la somme de (quantité × prix unitaire) de toutes les
lignes. Une facture sans ligne a un total de 0. »

| Entrée (lignes) | Attendu | Obtenu | Verdict |
|---|---:|---:|---|
| `[]` | 0 | `None` | Écart |
| `[(2, 5000)]` | 10 000 | 10 000 | Conforme |
| `[(2, 5000), (1, 3000)]` | 13 000 | 10 000 | Écart |

#### `niveau_relance`

Règle source : « Niveau 1 au-delà de 7 jours, niveau 2 au-delà de 15 jours, niveau 3
au-delà de 30 jours. » Le client précise : « 15 jours de retard, c'est encore le
niveau 1. »

| Jours de retard | 0 | 6 | 7 | 14 | 15 | 29 | 30 | 45 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Attendu | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 3 |
| Obtenu | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 3 |
| Verdict | Conforme | Conforme | Écart | Conforme | Écart | Conforme | Écart | Conforme |

### Résultats et chaînes d'analyse TP4

| Fonction | Résultats observés et verdicts | Défaut et origine |
|---|---|---|
| `calculer_tva` | 200, 1 000 et 5 000 sont en écart; 100 et 600 sont conformes. | `round` à la ligne 14 arrondit les moitiés au pair; origine : codage. |
| `total_facture` | La liste vide renvoie `None`; deux lignes renvoient 10 000 au lieu de 13 000; une ligne est conforme. | Le retour ligne 27 est dans la boucle; origine : codage. |
| `niveau_relance` | Écarts à 7, 15 et 30 jours; 0, 6, 14, 29 et 45 sont conformes. | Les lignes 37, 39 et 41 incluent les seuils avec `>=`; origine : codage. |

### Pourquoi — recherche de cause racine

| Fonction | Pourquoi 1 | Pourquoi 2 | Cause racine / pourquoi 3 |
|---|---|---|---|
| `calculer_tva` | Les cas à mi-chemin ne suivent pas l'arrondi demandé. | L'appel à `round` choisit l'entier pair lors d'une égalité. | Le code suppose que l'arrondi intégré équivaut à l'arrondi « moitié vers le haut »; les cas de test sur les valeurs à .5 ne couvrent pas les deux résultats possibles. |
| `total_facture` | Le calcul s'arrête après la première ligne et ne renvoie rien pour la liste vide. | `return total` est dans le corps de la boucle, donc s'exécute au premier passage. | Le retour a été placé au mauvais niveau d'indentation; un test à une ligne ne peut pas révéler l'arrêt prématuré, d'où l'importance d'un cas à plusieurs lignes et de la liste vide. |
| `niveau_relance` | Le niveau augmente le jour même du seuil. | Le code utilise `>=` alors que « au-delà » signifie strictement supérieur. | La limite a été incluse à tort; les jours 7, 15 et 30, dont l'exemple client à 15, doivent être testés explicitement. |

### Pourquoi les premiers tests faciles ne suffisaient pas

- `calculer_tva` : des montants faciles dont la TVA n'est pas à mi-chemin ne révèlent
  pas la différence entre les deux règles d'arrondi.
- `total_facture` : une facture à une seule ligne valide le premier tour de boucle,
  mais ne vérifie ni l'accumulation ni l'absence de retour sur une liste vide.
- `niveau_relance` : des durées éloignées des seuils passent; seules les valeurs
  exactement égales à 7, 15 et 30 jours exposent l'inclusion incorrecte.
