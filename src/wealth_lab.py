"""Laboratorio educativo: cálculos sintéticos, no asesoría ni motor tributario."""
from decimal import Decimal
import json


def reconcile(gross, tax_rate, costs=0):
    """Devuelve premio bruto, retención hipotética y neto; tasas en fracción."""
    gross, tax_rate, costs = map(lambda x: Decimal(str(x)), (gross, tax_rate, costs))
    if not all(x.is_finite() for x in (gross, tax_rate, costs)) or gross < 0 or not 0 <= tax_rate <= 1 or costs < 0 or costs > gross * (1-tax_rate):
        raise ValueError('Supuestos fuera de rango')
    tax = gross * tax_rate
    return {'gross': gross, 'hypothetical_tax': tax, 'costs': costs, 'net': gross-tax-costs}


def purchasing_power(amount, inflation, years):
    """Valor en dinero de hoy, suponiendo inflación constante y saldo nominal fijo."""
    amount, inflation = map(lambda x: Decimal(str(x)), (amount, inflation))
    if not amount.is_finite() or not inflation.is_finite() or amount < 0 or inflation <= -1 or type(years) is not int or not 0 <= years <= 100:
        raise ValueError('Supuestos fuera de rango')
    return amount / (1+inflation)**years


if __name__ == '__main__':
    example = reconcile(100_000_000, '0.15')
    example['real_value_10y'] = purchasing_power(example['net'], '0.03', 10)
    print(json.dumps({'scenario': 'ficticio, tasa hipotética', **example}, default=str, ensure_ascii=False, indent=2))
