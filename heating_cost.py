"""Illustrative heat cost scenarios; unit prices supplied by the user."""
import argparse
import math
import json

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

def break_even(electric_pence, gas_pence, boiler_efficiency, cop):
    """Illustrative equal-useful-heat thresholds, not a technology recommendation."""
    compare(1, electric_pence, gas_pence, cop, boiler_efficiency, 1)
    return {
        "heat_pump_cop_vs_gas": electric_pence * boiler_efficiency / gas_pence if gas_pence > 0 else None,
        "zoned_direct_electric_demand_fraction_vs_heat_pump": 1 / cop if electric_pence > 0 else None,
    }


def scenario_report(heat_kwh, electric_pence, gas_pence, cop, boiler_efficiency,
                    zone_fraction, compare_cop=()):
    costs = compare(heat_kwh, electric_pence, gas_pence, cop, boiler_efficiency, zone_fraction)
    sensitivity = []
    for c in compare_cop:
        other = compare(heat_kwh, electric_pence, gas_pence, c, boiler_efficiency, zone_fraction)
        sensitivity.append({"cop": c, "annual_cost_gbp": other["heat pump (equal demand)"]})
    return {
        "currency": "GBP",
        "period": "annual",
        "input_basis": "user-supplied useful heat demand and illustrative tariffs",
        "inputs": {
            "useful_heat_kwh": heat_kwh, "electric_pence_per_kwh": electric_pence,
            "gas_pence_per_kwh": gas_pence, "heat_pump_cop": cop,
            "boiler_efficiency": boiler_efficiency, "zone_fraction": zone_fraction,
        },
        "annual_cost_gbp": costs,
        "break_even": break_even(electric_pence, gas_pence, boiler_efficiency, cop),
        "cop_sensitivity": sensitivity,
        "limitations": [
            "Excludes standing charges, installation, maintenance, distribution losses and peak demand.",
            "Zoning models reduced useful heat demand, not improved conversion efficiency.",
            "Not a live tariff feed, equipment sizing recommendation or installer quotation.",
        ],
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name, default in [("heat-kwh", None), ("electric-pence", None), ("gas-pence", None), ("cop", 3.2), ("boiler-efficiency", .9), ("zone-fraction", 1.)]:
        p.add_argument("--" + name, type=float, default=default, required=default is None)
    p.add_argument("--json", action="store_true", help="Return a structured scenario report")
    p.add_argument("--compare-cop", type=float, action="append", default=[],
                   help="Add an illustrative heat-pump COP scenario; may be repeated")
    p.add_argument("--version", action="version", version="uk-heating-cost-sensitivity 0.2.0")
    a = p.parse_args()
    try:
        report = scenario_report(a.heat_kwh, a.electric_pence, a.gas_pence, a.cop, a.boiler_efficiency, a.zone_fraction, a.compare_cop)
    except ValueError as e:
        p.error(str(e))
    if a.json:
        print(json.dumps(report, indent=2, allow_nan=False))
        return
    for name, cost in report["annual_cost_gbp"].items():
        print(f"{name:40} £{cost:,.2f}/year")
    for row in report["cop_sensitivity"]:
        print(f"Heat pump at COP {row['cop']:g}: £{row['annual_cost_gbp']:,.2f}/year")

if __name__ == "__main__":
    main()
