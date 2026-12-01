from decimal import Decimal, InvalidOperation

from flask import Flask, jsonify, request

from service_calcul.calcul import calculer_tva as calculer_tva_composant

app = Flask(__name__)


@app.get("/sante")
def sante():
    return jsonify({"statut": "ok"})


@app.get("/tva")
def calculer_tva():
    montant = request.args.get("montant", "")
    try:
        montant_ht = Decimal(montant)
    except InvalidOperation:
        return jsonify({"erreur": "MONTANT_INVALIDE"}), 400

    if (
        not montant_ht.is_finite()
        or montant_ht < 0
        or montant_ht != montant_ht.to_integral_value()
    ):
        return jsonify({"erreur": "MONTANT_INVALIDE"}), 400

    tva = calculer_tva_composant(montant_ht)
    return jsonify({"montant_ht": int(montant_ht), "tva": tva})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8081)
