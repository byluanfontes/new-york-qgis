import unittest
from urban_toolkit import development_capacity, feasibility

class ToolkitTests(unittest.TestCase):
    def test_capacity(self):
        self.assertEqual(development_capacity(10000, 5, 12000),
                         {"maximum_floor_area": 50000, "remaining_floor_area": 38000})
    def test_overbuilt(self):
        self.assertEqual(development_capacity(100, 2, 300)["remaining_floor_area"], 0)
    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            development_capacity(-1, 5)
    def test_feasibility(self):
        result = feasibility(50000, .8, 50, .9, .3, .05, 20000000)
        self.assertAlmostEqual(result["annual_noi"], 1260000)
        self.assertAlmostEqual(result["stabilized_value"], 25200000)
        self.assertAlmostEqual(result["yield_on_cost"], .063)
    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            feasibility(50000, .8, 50, .9, .3, 0, 20000000)

if __name__ == "__main__":
    unittest.main()
