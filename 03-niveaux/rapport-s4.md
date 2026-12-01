# TP5 — Du composant à la facture

Date : 2026-12-01  
Binôme : Nepturne de manga lango jordan et Audrey

`facturation.py` est la source fournie pour l'exercice et reste inchangée. Les valeurs
attendues ci-dessous sont calculées à partir des règles de gestion, avant l'exécution
des tests.

## Niveau composant — oracle avant exécution

| Fonction | Entrée | Attendu | Source de l'attendu |
|---|---|---:|---|
| `total_ht` | `[(2, 5000), (1, 3000)]` | 13 000 | « Le total HT d'une facture est la somme de quantité × prix unitaire de chaque ligne. » |
| `total_ht` | `[]` | 0 | « Liste vide : 0. » |
| `calculer_remise` | total `13000`, client fidèle | 1 300 | « La remise est de 10 % du total HT pour un client fidèle. » |
| `calculer_remise` | total `13000`, client non fidèle | 0 | « 0 sinon. » |
| `calculer_tva` | montant HT `200` | 39 | « La TVA est de 19,25 % du montant HT après remise », arrondie au plus proche avec 0,5 vers le haut : 200 × 0,1925 = 38,5. |
| `calculer_tva` | montant HT `11700` | 2 252 | Même règle : 11 700 × 0,1925 = 2 252,25, soit 2 252. |

## Niveau intégration — oracle avant exécution

Lignes : `[(2, 5000), (1, 3000)]`; total HT = 13 000. Le calcul du net et de la TVA
est fait séparément pour chaque statut de fidélité.

| Client fidèle | HT attendu | Remise attendue | Net attendu | TVA attendue | TTC attendu |
|---|---:|---:|---:|---:|---:|
| Oui | 13 000 | 1 300 | 11 700 | 2 252 | 13 952 |
| Non | 13 000 | 0 | 13 000 | 2 503 | 15 503 |

Source : remise de 10 % pour le client fidèle; TVA calculée sur le montant HT après
remise; le TTC vaut le net plus la TVA. Arrondis à l'entier le plus proche, 0,5 vers
le haut.

## Résultats des tests composants

À compléter après `python -m pytest -v`.

| Test | Verdict |
|---|---|
| `test_total_ht_deux_lignes` |  |
| `test_total_ht_liste_vide` |  |
| `test_remise_client_fidele` |  |
| `test_remise_client_non_fidele` |  |
| `test_tva_200` |  |
| `test_tva_11700` |  |

## Résultats des tests d'intégration

À compléter après exécution des deux tests `creer_facture`.

| Test | Verdict | Écart obtenu / attendu |
|---|---|---|
| `test_facture_client_fidele` |  |  |
| `test_facture_client_non_fidele` |  |  |

### Message d'échec pytest

À recopier après exécution, avec la comparaison entre valeur obtenue et valeur attendue.

## Analyse de l'écart

| Maillon | Analyse |
|---|---|
| Défaillance observée | À compléter après les tests d'intégration. |
| Attendu et source | À compléter avec la valeur du tableau et la règle de gestion correspondante. |
| Défaut | À compléter après lecture du code de la fonction en cause. |
| Erreur probable | À compléter. |
| Origine | À compléter parmi exigences, conception, codage, test et données, environnement et configuration, documentation. |
| Correction suggérée | À compléter sans modifier `facturation.py`. |

### Conclusion

À compléter : expliquer pourquoi les tests composants n'ont pas détecté l'écart, à quel
niveau il est apparu et le principe illustré. Préciser s'il s'agit de vérification ou de
validation et pourquoi.

## Autoévaluation

À confirmer par le binôme après lecture du rapport.

- [ ] Distinguer test composant et test d'intégration.
- [ ] Définir les attendus à partir des règles.
- [ ] Écrire et exécuter des tests pytest.
- [ ] Lire un échec et remonter au défaut.
- [ ] Distinguer vérification et validation.
