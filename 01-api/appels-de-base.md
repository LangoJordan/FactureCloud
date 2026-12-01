# TP2 — Appels API de base

Date : 2026-12-01  
Membres du binôme :

| Membre |
|---|
| Nepturne de manga lango jordan |
| TADJO NDE Jeremie |

Les attentes ci-dessous ont été écrites avant l'envoi des requêtes. Le TP2 indique le
port 8090 au démarrage de l'API (étape 1), mais utilise 8080 dans ses exemples d'appels
(étapes 3, 6 et 7). Pour rendre les exemples rejouables, l'API de ce dépôt écoute sur
les deux ports.

## Appels prévus

| N° | Requête | Réponse attendue (code et corps) | Source de l'attendu | Réponse obtenue | Verdict |
|---:|---|---|---|---|---|
| 1 | `GET http://localhost:8080/sante` | `200`, `{"statut":"ok"}` | Réponse de santé présentée en S1 et attendue au TP2. | `200`; `application/json`; `{"statut":"ok"}` | Conforme |
| 2 | `GET http://localhost:8080/factures/FC-2026-000001` | `200`, `{"client":"Atelier Mbarga","total_ttc":119250}` | Démonstration FactureCloud et résultat attendu explicitement au TP2. | `200`; `application/json`; `{"client":"Atelier Mbarga","total_ttc":119250}` | Conforme |
| 3 | `GET http://localhost:8080/factures/XXX` | `404`, `{"erreur":"FACTURE_INCONNUE"}` | Une facture absente ne doit pas être présentée comme existante; le TP2 donne le code et le corps attendus. | `404`; `application/json`; `{"erreur":"FACTURE_INCONNUE"}` | Conforme |

## Appel complémentaire du service de calcul

`GET http://localhost:8081/tva?montant=1000` répond `200`,
`Content-Type: application/json`, corps `{"montant_ht":1000,"tva":193}`.
Le port est `8081`, le paramètre est `montant`, et 1000 × 19,25 % = 192,5,
arrondi au plus proche avec 0,5 vers le haut, soit 193.

## Ce que je constate

L'appel 2 renvoie les clés `client` et `total_ttc`; `total_ttc` est un nombre JSON,
pas du texte. Le 404 de l'appel 3 est un code de la famille 4xx : la ressource demandée
n'existe pas, mais le service a répondu normalement.

L'appel facultatif `GET http://localhost:8081/tva?montant=abc` répond `400`,
`Content-Type: application/json`, corps `{"erreur":"MONTANT_INVALIDE"}`.

## Preuve d'exécution

Requêtes envoyées avec `curl.exe -i` le 2026-12-01 aux services locaux lancés depuis
les dossiers du projet. Les trois appels demandés et les appels complémentaires ont
renvoyé les codes, types de contenu et corps retranscrits ci-dessus. Les détails textuels
restent copiables et vérifiables; la capture complémentaire ci-dessous permet de voir
les résultats en un coup d'œil.

### Capture d'écran des réponses HTTP

La capture récapitule les réponses reçues directement des services locaux pour les
trois requêtes du TP2 et les deux essais du service de calcul.

![Capture des réponses HTTP réelles des services locaux](preuves/reponses-api.png)
