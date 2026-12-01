from decimal import Decimal, ROUND_HALF_UP


def calculer_tva(montant_ht):
    tva = Decimal(montant_ht) * Decimal("0.1925")
    return int(tva.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
