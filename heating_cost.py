"""Illustrative heat cost scenarios; unit prices supplied by the user."""
import argparse
import math

def compare(heat_kwh, electric_pence, gas_pence, cop, boiler_efficiency, zone_fraction):
    vals = (heat_kwh, electric_pence, gas_pence, cop, boiler_efficiency, zone_fraction)
    if not all(math.isfinite(v) for v in vals):
        raise ValueError("Inputs must be finite")
    if min(heat_kwh, electric_pence, gas_pence) < 0 or cop <= 0 or not 0 < boiler_efficiency <= 1 or not 0 <= zone_fraction <= 1:
        raise ValueError("Invalid demand, tariff, COP, efficiency or zoning fraction")
    e, g = electric_pence / 100, gas_pence / 100
    return {
        "direct electric (equal demand)": heat_kwh * e,
        "heat pump (equal demand)": heat_kwh / cop * e,
        "gas (equal demand)": heat_kwh / boiler_efficiency * g,
        "zoned direct electric (reduced demand)": heat_kwh * zone_fraction * e,
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name, default in [("heat-kwh", None), ("electric-pence", None), ("gas-pence", None), ("cop", 3.2), ("boiler-efficiency", .9), ("zone-fraction", 1.)]:
        p.add_argument("--" + name, type=float, default=default, required=default is None)
    a = p.parse_args()
    try:
        results = compare(a.heat_kwh, a.electric_pence, a.gas_pence, a.cop, a.boiler_efficiency, a.zone_fraction)
    except ValueError as e:
        p.error(str(e))
    for name, cost in results.items():
        print(f"{name:40} £{cost:,.2f}/year")

if __name__ == "__main__":
    main()
