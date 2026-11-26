import unittest
from heating_cost import compare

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
    def test_invalid_inputs(self):
        for bad in [(100,25,7,0,.9,1),(100,25,7,3,1.1,1),(100,25,7,3,.9,1.1),(float("nan"),25,7,3,.9,1)]:
            with self.assertRaises(ValueError):
                compare(*bad)

if __name__ == "__main__":
    unittest.main()
