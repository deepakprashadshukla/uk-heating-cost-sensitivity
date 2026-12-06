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

### Worked break-even and COP sensitivity

Use the same illustrative demand and tariffs from the quick start, and vary only the heat-pump COP. This is a useful first sensitivity check for a developer building an energy-budget model; it does not fetch current tariff prices.

```bash
python heating_cost.py --heat-kwh 10000 --electric-pence 26.32 --gas-pence 7.97 --cop 3.2 --boiler-efficiency 0.9 --zone-fraction 0.78 --compare-cop 2 --compare-cop 3 --compare-cop 4 --json > scenario.json
```

The `cop_sensitivity` array in the saved JSON contains these annual energy-only costs (rounded for display):

| Heat-pump COP | Annual cost | Difference from gas at 90% efficiency (£885.56/year) |
| ---: | ---: | ---: |
| 2 | £1,316.00 | £430.44 more |
| 3 | £877.33 | £8.22 less |
| 4 | £658.00 | £227.56 less |

The same JSON has a `break_even` object:

- `heat_pump_cop_vs_gas` ≈ **2.9721**. With these positive tariffs, the heat pump has a lower modelled energy cost than gas above this COP and a higher cost below it, for the same useful heat demand. A COP of 3 is very close to the break-even point; a small tariff or efficiency change could reverse the result.
- `zoned_direct_electric_demand_fraction_vs_heat_pump` = **0.3125** for the selected COP of 3.2. The zoned scenario would need to deliver just 31.25% of the original useful heat (a 68.75% reduction) to match the equal-demand heat pump's energy cost. This is not a prediction that such a reduction is achievable at the required comfort level. The threshold is based on `--cop 3.2`, not each entry in the COP sweep.

To adapt this example, enter useful heat delivered, not the total metered fuel input. For example, 10,000 kWh of gas input at a modelled efficiency of 90% corresponds to 9,000 kWh of useful heat; separate hot water and other gas uses if comparing space heating alone. Use a representative seasonal COP for annual analysis rather than a single best-case rating. Keep the demand, tariff basis and comfort requirements comparable. The model excludes fixed charges, capital costs and other costs listed below. A JSON `null` threshold is undefined, not a zero-cost recommendation.

## Limits

Standing charges, maintenance, installation, distribution losses and peak electrical demand are excluded. COP varies with operating conditions. This model does not size equipment or determine actual building heat loss; a real project needs a suitable survey. For current domestic tariff information, consult [Ofgem](https://www.ofgem.gov.uk/energy-price-cap) or your own bill.

## About and contributions

The [interactive running-cost calculator](https://infraredheatinginstallers.co.uk/tools/running-cost-calculator) is a room-size and climate-based illustration from the same heating information project. For commercial sites see its [warehouse heating guide](https://infraredheatinginstallers.co.uk/warehouse-heating). This is an affiliated open-source example, not an independent installer assessment.

Maintained in [Deepak Prashad Shukla's public portfolio](https://github.com/deepakprashadshukla). MIT licensed. Please report reproducible numerical or assumption errors through [GitHub Issues](https://github.com/deepakprashadshukla/uk-heating-cost-sensitivity/issues).
