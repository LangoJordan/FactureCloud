# Checklist de réalisation

Membres du binôme :

| Membre |
|---|
| Nepturne de manga lango jordan |
| TADJO NDE Jeremie |

Date : 2026-12-01

## S1-S2 - Environnement et services

- [x] Structure des trois services respectée.
- [x] Logique de calcul séparée dans `service-calcul/service_calcul/calcul.py`.
- [x] API FactureCloud sur le port S1 `8090`, avec compatibilité TP2 sur `8080`.
- [x] Service de calcul de TVA sur le port `8081`.
- [x] Service de notifications local simulé sur le port `8082`.
- [x] Environnement Python documenté et `.venv` exclu de Git.
- [x] Tests de santé, facture connue/inconnue, TVA et notification écrits.

## TP2 - API

- [x] Les trois réponses API de base et leurs sources sont consignées dans
  `01-api/appels-de-base.md`.
- [x] Le calcul de TVA et le cas invalide sont consignés.
- [ ] Publication GitHub : nécessite l'URL du dépôt du binôme et une authentification.

## TP3-TP4 - Analyse

- [x] `02-analyse/fonctions_s3.py` copié à l'emplacement exigé sans modification.
- [x] Attendus calculés à partir des règles avant les exécutions consignées.
- [x] Fiche des trois défauts, chaînes d'analyse, synthèse et réponse à la direction
  dans `02-analyse/trois-defauts.md`.
- [x] Exercices TP3 et TP4 conservés dans le même rapport.

## TP5 - Composant et intégration

- [x] `03-niveaux/facturation.py` copié à l'emplacement exigé sans modification.
- [x] Attendus de composant et d'intégration dans `03-niveaux/rapport-s4.md`.
- [x] Huit tests dans `03-niveaux/test_facturation.py`.
- [x] Résultats pytest, analyse de l'écart, vérification/validation et autoévaluation
  consignés dans le rapport.

Les preuves sont reproduites en texte pour rester copiables et rejouables, et
accompagnées de captures d'écran des réponses API, des exécutions TP3 et des résultats
pytest du TP5.