import importlib.util
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "service-calcul"))


def load_service(name, relative_path):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError("Impossible de charger le service : {}".format(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


api = load_service("api_factures", "api-factures/main.py")
calcul = load_service("service_calcul_main", "service-calcul/main.py")
calcul_composant = load_service(
    "service_calcul_composant", "service-calcul/service_calcul/calcul.py"
)
notifications = load_service(
    "service_notifications", "service-notifications/main.py"
)


def test_sante_des_trois_services():
    for service in (api, calcul, notifications):
        response = service.app.test_client().get("/sante")
        assert response.status_code == 200
        assert response.get_json() == {"statut": "ok"}


def test_facture_connue():
    response = api.app.test_client().get("/factures/FC-2026-000001")
    assert response.status_code == 200
    assert response.get_json() == {
        "client": "Atelier Mbarga",
        "total_ttc": 119250,
    }


def test_facture_inconnue():
    response = api.app.test_client().get("/factures/XXX")
    assert response.status_code == 404
    assert response.get_json() == {"erreur": "FACTURE_INCONNUE"}


def test_tva_arrondie_au_franc_superieur():
    response = calcul.app.test_client().get("/tva?montant=1000")
    assert response.status_code == 200
    assert response.get_json() == {"montant_ht": 1000, "tva": 193}


def test_tva_composant_arrondit_les_moitiees_vers_le_haut():
    assert calcul_composant.calculer_tva(200) == 39
    assert calcul_composant.calculer_tva(1000) == 193


def test_tva_refuse_un_montant_non_numerique():
    response = calcul.app.test_client().get("/tva?montant=abc")
    assert response.status_code == 400
    assert response.get_json() == {"erreur": "MONTANT_INVALIDE"}


def test_tva_refuse_un_montant_non_entier():
    response = calcul.app.test_client().get("/tva?montant=1000.5")
    assert response.status_code == 400
    assert response.get_json() == {"erreur": "MONTANT_INVALIDE"}


def test_notification_est_simulee():
    response = notifications.app.test_client().post(
        "/notifications",
        json={"destinataire": "client@example.test", "message": "Facture disponible"},
    )
    assert response.status_code == 202
    assert response.get_json() == {
        "statut": "simule",
        "destinataire": "client@example.test",
        "message": "Facture disponible",
    }


def test_notification_refuse_un_message_vide():
    response = notifications.app.test_client().post(
        "/notifications",
        json={"destinataire": "client@example.test", "message": ""},
    )
    assert response.status_code == 400
    assert response.get_json() == {"erreur": "MESSAGE_INVALIDE"}
