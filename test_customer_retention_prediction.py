import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import customer_retention_prediction as m
class RetentionTests(unittest.TestCase):
    def test_a_quiet_single_order_with_a_complaint_is_high(self):
        result = m.risk({"days_since": 120, "orders": 1, "complaints": 1})
        self.assertEqual(result["label"], "high")
        self.assertGreaterEqual(result["score"], 3)

    def test_a_recent_repeat_buyer_is_low(self):
        self.assertEqual(m.risk({"days_since": 10, "orders": 5, "complaints": 0})["label"], "low")

    def test_the_sample_beats_the_majority_baseline(self):
        result = m.evaluate(m.SAMPLE)
        self.assertGreater(result["accuracy"], result["baseline_accuracy"])
        self.assertTrue(result["beats_baseline"])
        with self.assertRaises(ValueError):
            m.risk({"days_since": -1, "orders": 1, "complaints": 0})
