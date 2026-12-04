import unittest
from heating_cost import compare, break_even, scenario_report
import json
import subprocess
import sys

class CostTest(unittest.TestCase):
    def test_example(self):
        x = compare(10000, 26.32, 7.97, 3.2, .9, .78)
        self.assertAlmostEqual(x["direct electric (equal demand)"], 2632)
        self.assertAlmostEqual(x["heat pump (equal demand)"], 822.5)
        self.assertAlmostEqual(x["gas (equal demand)"], 885.5555556)
        self.assertAlmostEqual(x["zoned direct electric (reduced demand)"], 2052.96)
    def test_equal_demand(self):
        x = compare(100, 25, 7, 3, .9, 1)
        self.assertEqual(x["direct electric (equal demand)"], x["zoned direct electric (reduced demand)"])
    def test_break_even(self):
        x = break_even(26.32, 7.97, .9, 3.2)
        self.assertAlmostEqual(x["heat_pump_cop_vs_gas"], 26.32*.9/7.97)
        self.assertAlmostEqual(x["zoned_direct_electric_demand_fraction_vs_heat_pump"], 1/3.2)
        self.assertIsNone(break_even(25, 0, .9, 3)["heat_pump_cop_vs_gas"])
        self.assertIsNone(break_even(0, 7, .9, 3)["zoned_direct_electric_demand_fraction_vs_heat_pump"])

    def test_sensitivity(self):
        r = scenario_report(10000, 25, 7, 3, .9, .8, [2, 4])
        self.assertEqual(r["currency"], "GBP")
        self.assertEqual(r["cop_sensitivity"], [{"cop": 2, "annual_cost_gbp": 1250}, {"cop": 4, "annual_cost_gbp": 625}])
        self.assertTrue(r["limitations"])
        with self.assertRaises(ValueError):
            scenario_report(10000, 25, 7, 3, .9, .8, [0])

    def test_json_cli(self):
        run = subprocess.run([sys.executable, "heating_cost.py", "--heat-kwh", "10000",
                              "--electric-pence", "25", "--gas-pence", "7",
                              "--compare-cop", "2", "--json"], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(run.stdout)["cop_sensitivity"][0]["annual_cost_gbp"], 1250)

    def test_invalid_inputs(self):
        for bad in [(100,25,7,0,.9,1),(100,25,7,3,1.1,1),(100,25,7,3,.9,1.1),(float("nan"),25,7,3,.9,1)]:
            with self.assertRaises(ValueError):
                compare(*bad)

if __name__ == "__main__":
    unittest.main()
