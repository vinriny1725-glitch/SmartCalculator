import unittest
from statistics_calculator import *

class StatisticsTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_values("1, 2, 3"), [1.0, 2.0, 3.0])
    def test_count(self):
        self.assertEqual(count([1, 2, 3]), 3)
    def test_sum(self):
        self.assertEqual(total([1, 2, 3]), 6)
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)
    def test_median_odd(self):
        self.assertEqual(median([1, 3, 2]), 2)
    def test_median_even(self):
        self.assertEqual(median([1, 2, 3, 4]), 2.5)
    def test_mode(self):
        self.assertEqual(mode([1, 1, 2, 3]), [1])
    def test_multiple_modes(self):
        self.assertEqual(set(mode([1, 1, 2, 2])), {1, 2})
    def test_range(self):
        self.assertEqual(data_range([1, 5, 3]), 4)
    def test_variance(self):
        self.assertAlmostEqual(variance([1, 2, 3]), 1)
    def test_standard_deviation(self):
        self.assertAlmostEqual(standard_deviation([1, 2, 3]), 1)
    def test_empty(self):
        with self.assertRaises(ValueError):
            parse_values("")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_values("1,hello,3")
    def test_single_variance(self):
        with self.assertRaises(ValueError):
            variance([5])


    def test_nonfinite_values_rejected(self):
        with self.assertRaises(ValueError):
            mean([1, float("inf")])

    def test_nan_rejected(self):
        with self.assertRaises(ValueError):
            total([1, float("nan")])

    def test_empty_item_rejected(self):
        with self.assertRaises(ValueError):
            parse_values("1,,2")

    def test_boolean_rejected(self):
        with self.assertRaises(ValueError):
            mean([True, 2])

if __name__ == "__main__":
    unittest.main()
