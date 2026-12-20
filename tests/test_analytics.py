import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analytics"))
from seller_metrics import (required_visits, orders_from_visits, acos_percent,
                            roas, tacos_percent, contribution, reorder_point)

class SellerMetricsTests(unittest.TestCase):
    def test_required_visits(self):
        self.assertEqual(required_visits(100, 0.02), 5000)
    def test_orders_from_visits(self):
        self.assertAlmostEqual(orders_from_visits(1000, 0.03), 30)
    def test_acos(self):
        self.assertAlmostEqual(acos_percent(20, 100), 20)
    def test_roas(self):
        self.assertEqual(roas(100, 20), 5)
    def test_tacos(self):
        self.assertAlmostEqual(tacos_percent(10, 200), 5)
    def test_contribution(self):
        self.assertEqual(contribution(100, [30, 10, 5]), 55)
    def test_reorder_point(self):
        self.assertEqual(reorder_point(10, 7, 20), 90)
    def test_invalid_zero_denominator(self):
        with self.assertRaises(ValueError):
            roas(10, 0)

if __name__ == "__main__":
    unittest.main()
