# UK heating cost sensitivity calculator

[![Tests](https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity/actions/workflows/tests.yml/badge.svg)](https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity/actions/workflows/tests.yml) [![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Compare useful heat demand and energy tariffs with transparent assumptions.** A dependency-free Python model for early-stage budgeting, reproducible scenarios and sensitivity analysis. No API key, account or live tariff claims.

[Quick start](#quick-start) · [Model](#model-and-assumptions) · [Machine-readable results](#machine-readable-results) · [Interactive companion](https://infraredheatinginstallers.co.uk/tools/running-cost-calculator)

## Quick start

Python 3.10+; clone or download the [v0.2.0 source release](https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity/releases/tag/v0.2.0). Both Python 3.10 and 3.13 CI checks passed.

```bash
git clone --branch v0.2.0 https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity.git
cd uk-heating-cost-sensitivity
python heating_cost.py --heat-kwh 10000 --electric-pence 26.32 --gas-pence 7.97 --cop 3.2 --boiler-efficiency 0.9 --zone-fraction 0.78
python -m unittest discover -v
```

Illustrative output for the supplied assumptions:

| Scenario | Annual cost |
| --- | ---: |
| Direct electric, same useful heat demand | £2,632.00 |
| Heat pump, COP 3.2 | £822.50 |
| Gas, 90% efficiency | £885.56 |
| Zoned direct electric, 78% useful heat demand | £2,052.96 |

These are arithmetic examples, not current tariffs or comparative installation quotes.

## Model and assumptions

Let H be annual useful heat demand (kWh), E and G electricity/gas unit prices (GBP/kWh), C heat pump COP, η boiler efficiency, and Z the fraction of useful heat needed in a reduced-demand occupied-zone scenario.

- Direct electric: H × E.
- Heat pump: H × E / C.
- Gas: H × G / η.
- Zoned direct electric: H × Z × E.

At equal useful heat demand, direct electric heaters and infrared panels have the same modelled consumption. Zoning reduces the heat demand in this separate scenario; it is not an assumed conversion-efficiency gain. Validate the zone fraction against real occupancy, comfort and heat-loss requirements. Use bills on the same VAT basis.

## Machine-readable results

Add `--json` for the inputs, assumptions, annual costs, break-even thresholds and optional COP sensitivity values. For example:

```bash
python heating_cost.py --heat-kwh 10000 --electric-pence 26.32 --gas-pence 7.97 --compare-cop 2 --compare-cop 3 --compare-cop 4 --json
```

The equal-demand heat-pump/gas break-even COP is E × η / G when G > 0. The break-even reduced-demand fraction for direct electric versus a heat pump is 1/C when E > 0. Undefined thresholds are represented as JSON null. These are mathematical break-even points only, not purchase recommendations.

## Limits

Standing charges, maintenance, installation, distribution losses and peak electrical demand are excluded. COP varies with operating conditions. This model does not size equipment or determine actual building heat loss; a real project needs a suitable survey. For current domestic tariff information, consult [Ofgem](https://www.ofgem.gov.uk/energy-price-cap) or your own bill.

## About and contributions

The [interactive running-cost calculator](https://infraredheatinginstallers.co.uk/tools/running-cost-calculator) is a room-size and climate-based illustration from the same heating information project. For commercial sites see its [warehouse heating guide](https://infraredheatinginstallers.co.uk/warehouse-heating). This is an affiliated open-source example, not an independent installer assessment.

Maintained in [Deepak Prashad Shukla's public portfolio](https://github.com/deepakprashadshukla). MIT licensed. Please report reproducible numerical or assumption errors through [GitHub Issues](https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity/issues).
