from threading import Thread

from flask import Flask, jsonify
from werkzeug.serving import make_server

app = Flask(__name__)

FACTURES = {
    "FC-2026-000001": {
        "client": "Atelier Mbarga",
        "total_ttc": 119250,
    }
}


@app.get("/sante")
def sante():
    return jsonify({"statut": "ok"})


@app.get("/factures/<identifiant>")
def obtenir_facture(identifiant):
    facture = FACTURES.get(identifiant)
    if facture is None:
        return jsonify({"erreur": "FACTURE_INCONNUE"}), 404
    return jsonify(facture)


def main():
    # S1 specifies port 8090, while the TP2 examples use 8080.
    serveur_s1 = make_server("127.0.0.1", 8090, app, threaded=True)
    serveur_tp2 = make_server("127.0.0.1", 8080, app, threaded=True)
    print(" * Running on http://127.0.0.1:8090/")
    print(" * Running on http://127.0.0.1:8080/")
    Thread(target=serveur_s1.serve_forever, daemon=True).start()
    serveur_tp2.serve_forever()


if __name__ == "__main__":
    main()
