# FactureCloud - environnement local

Projet pédagogique de tests et validation des logiciels (TVL501).

## Architecture

- `api-factures` : API d'entrée, état de santé et consultation des factures.
- `service-calcul` : API sur le port 8081; logique métier dans
  `service-calcul/service_calcul/calcul.py`.
- `service-notifications` : simulation locale d'envoi de notification sur le port 8082
  (port de démonstration choisi pour le service).
- `02-analyse` : source fournie et analyse des défauts de S3.
- `03-niveaux` : source fournie et tests composants/intégration de S4.

Les services exposent `GET /sante`. L'API facture écoute sur 8090 conformément à S1;
elle écoute aussi sur 8080 car le TP2 utilise ce port dans ses exemples d'appels.

## Installation Windows

À la racine du dépôt :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Le dossier `.venv` est local et ignoré par Git.

## Lancement

Ouvrir un terminal par service puis lancer le Python de l'environnement du dépôt :

```powershell
cd api-factures
..\.venv\Scripts\python.exe main.py
```

```powershell
cd service-calcul
..\.venv\Scripts\python.exe main.py
```

```powershell
cd service-notifications
..\.venv\Scripts\python.exe main.py
```

Exemples :

- `GET http://localhost:8090/sante`
- `GET http://localhost:8080/factures/FC-2026-000001`
- `GET http://localhost:8081/tva?montant=1000`
- `POST http://localhost:8082/notifications` avec un JSON `destinataire` et `message`.

Le service de notifications est une simulation locale; aucun message n'est réellement
envoyé.

## Vérification

Depuis la racine :

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Les fichiers `02-analyse/fonctions_s3.py` et `03-niveaux/facturation.py` sont les
sources d'exercice originales. Ils ne doivent pas être modifiés.