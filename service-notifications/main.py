from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/sante")
def sante():
    return jsonify({"statut": "ok"})


@app.post("/notifications")
def envoyer_notification():
    contenu = request.get_json(silent=True)
    if not isinstance(contenu, dict):
        return jsonify({"erreur": "REQUETE_INVALIDE"}), 400

    destinataire = contenu.get("destinataire")
    message = contenu.get("message")
    if not isinstance(destinataire, str) or not destinataire.strip():
        return jsonify({"erreur": "DESTINATAIRE_INVALIDE"}), 400
    if not isinstance(message, str) or not message.strip():
        return jsonify({"erreur": "MESSAGE_INVALIDE"}), 400

    return jsonify(
        {
            "statut": "simule",
            "destinataire": destinataire,
            "message": message,
        }
    ), 202


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8082)
