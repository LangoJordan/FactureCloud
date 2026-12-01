# TP5 — Du composant à la facture

Date : 2026-12-01  
Membres du binôme :

| Membre |
|---|
| Nepturne de manga lango jordan |
| TADJO NDE Jeremie |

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

Exécution : `python -m pytest -v 03-niveaux\test_facturation.py`.

| Test | Verdict |
|---|---|
| `test_total_ht_deux_lignes` | Réussi |
| `test_total_ht_liste_vide` | Réussi |
| `test_remise_client_fidele` | Réussi |
| `test_remise_client_non_fidele` | Réussi |
| `test_tva_200` | Réussi |
| `test_tva_11700` | Réussi |

Résultat composant : 6 tests réussis.
Suite complète du dépôt : 16 tests réussis et 1 test d'intégration en écart. Cet unique
échec reproduit le défaut fourni et n'est pas corrigé dans la source pédagogique.

### Capture d'écran de l'exécution pytest

La capture montre la sortie réelle de pytest : le test d'intégration fidèle échoue sur
la TVA, alors que les autres tests du TP5 réussissent.

![Capture de la sortie pytest des tests composants et d'intégration](preuves/resultats-tp5.png)

## Résultats des tests d'intégration

Résultat intégration : 1 test réussi et 1 test en écart.

| Test | Verdict | Écart obtenu / attendu |
|---|---|---|
| `test_facture_client_fidele` | Écart | TVA : 2 503 au lieu de 2 252; TTC obtenu 14 203 au lieu de 13 952. |
| `test_facture_client_non_fidele` | Conforme | HT 13 000, remise 0, net 13 000, TVA 2 503, TTC 15 503. |

### Message d'échec pytest

```text
FAILED 03-niveaux/test_facturation.py::test_facture_client_fidele
assert facture["tva"] == 2252
E       assert 2503 == 2252
1 failed, 7 passed
```

La ligne fautive du test est `03-niveaux/test_facturation.py:38`. Le résultat obtenu
est 2 503; l'attendu calculé à partir de la règle est 2 252.

## Analyse de l'écart

| Maillon | Analyse |
|---|---|
| Défaillance observée | Pour un client fidèle, le TTC obtenu est 14 203 au lieu de 13 952; les champs HT, remise et net sont corrects. |
| Attendu et source | La TVA attendue est 2 252, calculée sur le net de 11 700 après remise, conformément à la règle de gestion. |
| Défaut | `facturation.py`, ligne 39 : `tva = calculer_tva(ht)` calcule la TVA sur le montant avant remise au lieu du net. |
| Erreur probable | La personne a réutilisé le HT initial pour la TVA et n'a pas appliqué l'ordre de calcul « après remise ». |
| Origine | Codage. |
| Correction suggérée | Calculer la TVA à partir de `net`, puis conserver les deux tests d'intégration avec et sans remise. |

### Conclusion

Les six tests composants vérifient séparément le total, la remise et la TVA; aucun ne
vérifie leur enchaînement dans une facture avec remise. L'écart apparaît au niveau
intégration, quand `creer_facture` transmet le mauvais montant à la TVA : les tests
composants ne suffisent donc pas à garantir l'intégration correcte des fonctions.

Il s'agit ici de vérification : les résultats sont comparés aux règles de gestion
écrites, sans essai d'acceptation par un utilisateur.

## Autoévaluation

Autoévaluation proposée au binôme à partir des objectifs du TP abrégé :

- [x] Distinguer test composant et test d'intégration.
- [x] Définir les attendus à partir des règles.
- [x] Écrire et exécuter des tests pytest.
- [x] Lire un échec et remonter au défaut.
- [x] Distinguer vérification et validation.
