# FactureCloud — guide de tests et validation logiciels

**Formation :** Master 2 Systèmes d'Information et Génie Logiciel (SIGL)

**Établissement :** Institut Universitaire de la Côte (IUC), campus de Logbessou

**Cours :** Tests et validation logiciels (TVL)

**Enseignant :** NGAI NYEMB Alain Fils

**Membres du binôme :**

| Membre |
|---|
| Nepturne de manga lango jordan |
| TADJO NDE Jeremie |

Ce dépôt accompagne les travaux pratiques du cours. Il sert à la fois de guide pour
rejouer les tests depuis un terminal Windows et de compte rendu des résultats mesurés.
Les sources données pour les exercices d'analyse et d'intégration sont conservées sans
modification : on teste leur comportement par rapport aux règles, puis on documente les
écarts au lieu de les corriger.

## Accès rapide aux comptes rendus et preuves

- **TP2 — appels HTTP, résultats et capture des réponses API :**
  [01-api/appels-de-base.md](01-api/appels-de-base.md)
- **TP3 — analyse des fonctions et chaînes défaut/erreur/défaillance :**
  [02-analyse/trois-defauts.md](02-analyse/trois-defauts.md)
- **TP4 — attendus, cas limites et causes racines :**
  [02-analyse/trois-defauts.md#tp4--attendus-et-approfondissement](02-analyse/trois-defauts.md#tp4--attendus-et-approfondissement)
- **TP5 — tests composants, intégration et capture pytest :**
  [03-niveaux/rapport-s4.md](03-niveaux/rapport-s4.md)
- **Installation et lancement des services :**
  [00-environnement/README.md](00-environnement/README.md)
- **Avancement des livrables :**
  [00-environnement/checklist.md](00-environnement/checklist.md)

Les captures intégrées aux rapports sont des captures de résultats réels : réponses
obtenues des services locaux, exécution des fonctions Python et sortie de pytest. Les
tableaux textuels restent présents pour que les valeurs soient faciles à copier et à
comparer.

## 1. Comprendre la démarche du cours

Pour chaque test, garder cet ordre :

1. **Lire la règle** ou le besoin : c'est la source de l'attendu.
2. **Écrire l'attendu avant l'exécution**, en le calculant à la main lorsque c'est un
   calcul.
3. **Lancer le test** et noter précisément le résultat obtenu.
4. **Comparer** : écrire « conforme » si attendu = obtenu, sinon « écart » et décrire
   la différence.
5. Si un écart est observé, remonter de la **défaillance** (ce que voit l'utilisateur)
   au **défaut** (le problème dans le code), puis à l'**erreur probable** (ce qui a été
   mal compris ou oublié lors de la réalisation).
6. Garder la preuve rejouable : commande, code HTTP ou sortie du test, date, verdict et
   historique Git.

Un résultat qui n'est pas conforme n'est pas automatiquement un mauvais test : si
l'attendu vient bien de la règle et que la source fournie contient volontairement un
défaut, l'échec du test est l'information recherchée. Ne modifie pas
`02-analyse/fonctions_s3.py` ni `03-niveaux/facturation.py`.

### Comment juger un résultat

- **HTTP 2xx** : la requête a réussi. Vérifier tout de même le corps JSON et son type
  (`Content-Type`), pas seulement le code.
- **HTTP 4xx** : requête ou ressource invalide/inexistante. Un `404` attendu pour une
  facture inconnue est une réponse correcte, pas un plantage.
- **HTTP 5xx** : erreur côté service; comparer à l'attendu et examiner le terminal du
  service.
- **pytest `PASSED`** : la condition assertée correspond au résultat.
- **pytest `FAILED`** : la valeur réelle diffère de l'assertion. Vérifier d'abord
  l'attendu et la règle. Pour le test fidèle de TP5, cet échec est précisément le
  défaut d'intégration à décrire, et non une raison de modifier le fichier fourni.

## 2. Préparer l'environnement (S1)

Ouvrir PowerShell ou l'invite de commandes à la racine du dépôt. Python est utilisé
dans un environnement local du projet :

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest --version
```

Le dossier `.venv` est ignoré par Git. Si l'environnement est déjà installé, il n'est
pas nécessaire de le recréer.

### Lancer les services

Lancer chaque commande dans un **terminal séparé** et laisser les terminaux ouverts.
Depuis la racine du dépôt :

**Terminal 1 — API de factures**

```powershell
cd api-factures
..\.venv\Scripts\python.exe main.py
```

**Terminal 2 — calcul de TVA**

```powershell
cd service-calcul
..\.venv\Scripts\python.exe main.py
```

**Terminal 3 — notifications simulées (facultatif pour les TP2–TP5)**

```powershell
cd service-notifications
..\.venv\Scripts\python.exe main.py
```

L'API de factures écoute sur `8090`, comme dans l'étape de lancement de la fiche TP2,
et également sur `8080`, port utilisé par les exemples S1 et TP2. Le service de calcul
écoute sur `8081`. Le service de notifications local écoute sur `8082`; il simule un
envoi et ne transmet aucun vrai message.

Vérifier que l'API répond :

```powershell
curl.exe -i http://localhost:8080/sante
curl.exe -i http://localhost:8090/sante
curl.exe -i http://localhost:8081/sante
```

Résultat attendu : `200 OK`, `Content-Type: application/json` et
`{"statut":"ok"}`. Si la connexion échoue, vérifier que le terminal du service est
toujours ouvert et que l'adresse utilise le bon port.

## 3. S2 / TP2 — requêtes HTTP, JSON et dépôt Git

### Faire les trois appels demandés

Envoyer les requêtes avec Postman ou directement depuis un autre terminal. Avec
`curl.exe`, l'option `-i` affiche le code et les en-têtes HTTP :

```powershell
curl.exe -i http://localhost:8080/sante
curl.exe -i http://localhost:8080/factures/FC-2026-000001
curl.exe -i http://localhost:8080/factures/XXX
```

Comparer les résultats à ceux de
[01-api/appels-de-base.md](01-api/appels-de-base.md) :

| Cas | Résultat attendu | Interprétation |
|---|---|---|
| Santé | `200`, `{"statut":"ok"}` | Le service est disponible. |
| Facture `FC-2026-000001` | `200`, `{"client":"Atelier Mbarga","total_ttc":119250}` | Le JSON contient `client` et `total_ttc`; `total_ttc` est un nombre. |
| Facture `XXX` | `404`, `{"erreur":"FACTURE_INCONNUE"}` | Ressource absente, réponse d'erreur fonctionnelle, pas un plantage. |

Tester ensuite le calcul de TVA, sur le port du second service :

```powershell
curl.exe -i "http://localhost:8081/tva?montant=1000"
curl.exe -i "http://localhost:8081/tva?montant=abc"
```

Pour `1000`, attendre `200` et `{"montant_ht":1000,"tva":193}` :
`1000 × 19,25 % = 192,5`, arrondi à `193`. Pour `abc`, attendre `400` et
`{"erreur":"MONTANT_INVALIDE"}`.

### Comprendre et vérifier Git

Dans un terminal à la racine, les commandes principales sont :

```powershell
git status
git log --oneline --decorate
git tag
```

`git status` indique les changements non enregistrés; `git log` affiche les commits;
`git tag` liste les étiquettes de séance. Le dépôt de ce projet contient les tags
`S2` et `S3`. Les commandes générales pour enregistrer un changement sont :

```powershell
git add chemin/du/fichier.md
git commit -m "message qui décrit le livrable"
```

Pour pousser les commits sur le dépôt GitHub déjà configuré :

```powershell
git push
git push origin S2 S3
```

Ne pas refaire l'initialisation (`git init`) d'un dépôt qui existe déjà.

## 4. TP3 — qualifier les défauts de trois fonctions

**Dossier de travail :** `02-analyse`

**Source à analyser :** `02-analyse/fonctions_s3.py` (**ne pas la modifier**)
**Compte rendu :** [02-analyse/trois-defauts.md](02-analyse/trois-defauts.md),
section « Fonction 1 », « Fonction 2 » et « Fonction 3 ».

### Étape A — écrire l'oracle avant d'exécuter

Lire les docstrings et noter dans le rapport les règles et résultats attendus à la main.
Les cas principaux sont :

- TVA : `100, 150, 200, 600, 1000, 3000, 5000` FCFA, à `19,25 %`, demi-unité
  arrondie vers le haut;
- total : liste vide, une ligne, puis plusieurs lignes;
- relance : `0, 6, 7, 8, 14, 15, 16, 29, 30, 31` jours, en respectant les seuils
  stricts et l'exemple client à 15 jours.

Calculer les attendus **avant** les commandes suivantes; enregistrer d'abord la preuve
des attendus dans Git si l'on refait l'exercice.

### Étape B — lancer les cas depuis l'invite

Ouvrir un nouveau terminal à la racine pour ce bloc (ou y revenir avec `cd ..`) puis
exécuter :

```powershell
cd 02-analyse
..\.venv\Scripts\python.exe -c "from fonctions_s3 import calculer_tva; print([(m, calculer_tva(m)) for m in [100,150,200,600,1000,3000,5000]])"
..\.venv\Scripts\python.exe -c "from fonctions_s3 import total_facture; cases=[[],[(2,5000)],[(2,5000),(1,3000)],[(1,100),(1,200),(1,300)]]; print([(l, total_facture(l)) for l in cases])"
..\.venv\Scripts\python.exe -c "from fonctions_s3 import niveau_relance; jours=[0,6,7,8,14,15,16,29,30,31]; print([(j, niveau_relance(j)) for j in jours])"
..\.venv\Scripts\python.exe -c "print([round(x) for x in [0.5,1.5,2.5,3.5,38.5,115.5]])"
```

Comparer chaque valeur affichée avec la colonne `Attendu`, puis compléter `Obtenu` et
`Verdict` dans le rapport. Constats observés :

- `round` arrondit les moitiés à l'entier pair le plus proche; les montants `200`,
  `1000` et `5000` donnent donc un écart de TVA.
- `total_facture([])` renvoie `None`; pour plusieurs lignes, la fonction ne compte que
  la première.
- `niveau_relance` donne un niveau trop élevé exactement à `7`, `15` et `30` jours.

Dans la chaîne d'analyse, ne pas confondre : **défaillance** = résultat visible;
**défaut** = ligne fautive dans le code; **erreur probable** = cause humaine supposée.

### Étape C — conserver les preuves dans Git

L'oracle doit être enregistré avant le test; le compte rendu final est enregistré
ensuite. Dans un terminal à la racine :

```powershell
git add 02-analyse
git commit -m "S3 : fonctions fournies et attendus de la fonction 1"
```

Après avoir rempli les résultats et l'analyse :

```powershell
git add 02-analyse/trois-defauts.md
git commit -m "S3 : analyse de trois défauts"
git tag S3
```

## 5. TP4 — compléter et approfondir l'analyse

**Dossier et source :** identiques au TP3.

**Compte rendu :** [02-analyse/trois-defauts.md](02-analyse/trois-defauts.md),
section « TP4 — Attendus et approfondissement ».

Le TP4 réutilise la même source avec un ensemble de cas resserré. Recalculer les
attendus, puis ouvrir un nouveau terminal à la racine (ou y revenir avec `cd ..`) et
exécuter :

```powershell
cd 02-analyse
..\.venv\Scripts\python.exe -c "from fonctions_s3 import calculer_tva; print([(m, calculer_tva(m)) for m in [100,200,600,1000,5000]])"
..\.venv\Scripts\python.exe -c "from fonctions_s3 import total_facture; cases=[[],[(2,5000)],[(2,5000),(1,3000)]]; print([(l, total_facture(l)) for l in cases])"
..\.venv\Scripts\python.exe -c "from fonctions_s3 import niveau_relance; jours=[0,6,7,14,15,29,30,45]; print([(j, niveau_relance(j)) for j in jours])"
```

Reporter chaque valeur. Pour les seuils, `7`, `15` et `30` doivent rester dans le
niveau précédent selon l'expression « au-delà de ». Pour chaque défaut, répondre à
plusieurs « pourquoi », puis expliquer pourquoi un premier test facile (un seul
montant ordinaire, une seule ligne ou un jour loin du seuil) ne révélait pas l'anomalie.

Enregistrer d'abord les attendus, puis l'analyse, comme le demande le TP4 :

```powershell
git add 02-analyse/trois-defauts.md
git commit -m "attendus"
```

Après les exécutions et la rédaction des causes racines :

```powershell
git add 02-analyse/trois-defauts.md
git commit -m "analyse des trois défauts"
```

## 6. TP5 — tests composants et intégration

**Dossier de travail :** `03-niveaux`

**Source :** `03-niveaux/facturation.py` (**ne pas la modifier**)

**Rapport :** [03-niveaux/rapport-s4.md](03-niveaux/rapport-s4.md)

**Tests :** `03-niveaux/test_facturation.py`

### Étape A — déterminer les résultats attendus

Les règles sont en tête de `facturation.py`. Avant d'exécuter pytest, calculer à la
main le total, la remise et la TVA et les reporter dans la section « oracle » du
rapport. Pour les deux lignes `[(2, 5000), (1, 3000)]`, le HT vaut `13 000`. Pour un
client fidèle, la remise vaut `1 300`, le net `11 700`, la TVA attendue `2 252` et le
TTC attendu `13 952`. Sans remise, le TTC attendu est `15 503`.

Enregistrer le rapport des attendus **avant** d'exécuter les tests :

```powershell
git add 03-niveaux/facturation.py 03-niveaux/rapport-s4.md
git commit -m "attendus-s4"
```

### Étape B — tests au niveau composant

Depuis la racine, exécuter les six tests isolés :

```powershell
.\.venv\Scripts\python.exe -m pytest -v 03-niveaux\test_facturation.py -k "not test_facture_client"
```

Ils vérifient séparément `total_ht`, `calculer_remise` et `calculer_tva`. Dans le
rapport, noter leur verdict un par un.

### Étape C — test d'intégration

Lancer les huit tests, y compris les deux appels à `creer_facture` :

```powershell
.\.venv\Scripts\python.exe -m pytest -v 03-niveaux\test_facturation.py
```

Résultat observé avec la source fournie : sept tests réussissent et
`test_facture_client_fidele` échoue; il obtient une TVA de `2 503` au lieu de `2 252`.
Le défaut est dans l'intégration : `creer_facture` calcule la TVA sur `ht` au lieu de
`net` après remise. Le test non fidèle passe, car le net est alors égal au HT.

Compléter la fiche d'analyse avec la ligne en cause, l'attendu et sa source, l'erreur
probable, l'origine et une correction **suggérée**. Le cours demande d'observer et de
documenter le défaut, pas de modifier `facturation.py`.

Enregistrer ensuite le rapport et les tests :

```powershell
git add 03-niveaux/rapport-s4.md 03-niveaux/test_facturation.py
git commit -m "tests-s4"
```

### Étape D — suite complète et historique

```powershell
.\.venv\Scripts\python.exe -m pytest -v
git status --short --branch
git log --oneline --decorate
```

La suite complète affiche un échec attendu en TP5, qui met en évidence l'anomalie
d'intégration fournie. Cela ne doit pas être présenté comme une suite entièrement
verte : conserver l'échec, la comparaison attendu/obtenu et son explication dans le
rapport. Pour ce TP, les six tests composants réussissent; c'est l'assemblage testé au
niveau intégration qui révèle le défaut.

## 7. Organisation du dépôt

```text
facturecloud/
├── 00-environnement/      Installation, ports et checklist
├── 01-api/                Preuves de requêtes HTTP du TP2
├── 02-analyse/            Fonctions fournies et rapports TP3-TP4
├── 03-niveaux/            Source, tests et rapport du TP5
├── api-factures/          API de consultation et état de santé
├── service-calcul/        API TVA et composant de calcul
├── service-notifications/ Simulation locale de notifications
├── tests/                 Tests des services
├── requirements.txt       Dépendances Python
└── pytest.ini             Configuration pytest
```

Les sources d'exercices et les livrables de preuve restent séparés du code des
services. Cela facilite la lecture, la répétition des commandes et l'historique des
résultats du binôme.
