# UK heating cost sensitivity calculator

A dependency-free Python model for comparing annual **useful heat demand** under different tariffs, heat-pump performance and occupied-zone assumptions. It is for early budgeting, not equipment sizing or a quote.

## Run
```sh
python3 heating_cost.py --heat-kwh 10000 --electric-pence 26.32 --gas-pence 7.97 --cop 3.2 --boiler-efficiency 0.9 --zone-fraction 0.78
python3 -m unittest -v
```

Set prices from your own bill (both on the same VAT basis). The example rates are illustrative, not a live tariff feed. A direct electric system and infrared panels consume the same electricity at equal useful heat output. The zone fraction applies only to a separate reduced-demand scenario. It must be justified by occupancy and comfort requirements, not an assumed efficiency gain.

For 10,000 kWh useful heat and the example rates: direct electric £2,632; heat pump £822.50; gas £885.56; zoned direct electric £2,052.96. Standing charges, maintenance, installation, distribution losses and peak electrical demand are not modelled. A real project requires a building heat-loss assessment and electrical survey.

### Interactive companion
Our heating information project's [running-cost calculator](https://infraredheatinginstallers.co.uk/tools/running-cost-calculator) provides a room-size and climate-based illustration. For commercial sites see its [warehouse heating guide](https://infraredheatinginstallers.co.uk/warehouse-heating). For current domestic tariff information, consult [Ofgem](https://www.ofgem.gov.uk/energy-price-cap).

Disclosure: this is an original open-source example published by the team maintaining the companion website; the model is not an independent assessment or an installer recommendation. MIT licence for the original code.
