import tempfile
import unittest
from pathlib import Path
from smart_tools import (
    percentage_of, percentage_change, adjust_by_percentage,
    format_scientific, format_number, load_settings, save_settings
)

class SmartToolsTests(unittest.TestCase):
    def test_percentage_of(self):
        self.assertEqual(percentage_of(20, 150), 30)
    def test_percentage_zero(self):
        self.assertEqual(percentage_of(50, 0), 0)
    def test_percentage_change_increase(self):
        self.assertEqual(percentage_change(100, 125), 25)
    def test_percentage_change_decrease(self):
        self.assertEqual(percentage_change(100, 75), -25)
    def test_percentage_change_zero_start(self):
        with self.assertRaises(ValueError):
            percentage_change(0, 10)
    def test_increase(self):
        self.assertEqual(adjust_by_percentage(100, 20), 120)
    def test_decrease(self):
        self.assertEqual(adjust_by_percentage(100, 20, False), 80)
    def test_scientific(self):
        self.assertEqual(format_scientific(1234, 4), "1.234e+03")
    def test_scientific_small(self):
        self.assertEqual(format_scientific(0.0012, 2), "1.2e-03")
    def test_scientific_invalid_digits(self):
        with self.assertRaises(ValueError):
            format_scientific(10, 0)
    def test_format_decimal(self):
        self.assertEqual(format_number(3.14159), "3.14159")
    def test_format_zero_places(self):
        self.assertEqual(format_number(3.6, {"decimal_places": 0, "scientific_notation": False}), "4")
    def test_format_scientific_setting(self):
        result = format_number(1200, {"decimal_places": 3, "scientific_notation": True})
        self.assertEqual(result, "1.200e+03")
    def test_nonfinite_rejected(self):
        with self.assertRaises(ValueError):
            percentage_of(float("inf"), 2)
    def test_settings_save_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "settings.json"
            settings = {"decimal_places": 4, "scientific_notation": True}
            save_settings(settings, path)
            self.assertEqual(load_settings(path), settings)
    def test_invalid_settings_fallback(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "settings.json"
            path.write_text("{broken", encoding="utf-8")
            self.assertEqual(load_settings(path), {"decimal_places": 6, "scientific_notation": False})


    def test_percentage_overflow_rejected(self):
        with self.assertRaises(ValueError):
            percentage_of(1e308, 1e308)

    def test_adjust_overflow_rejected(self):
        with self.assertRaises(ValueError):
            adjust_by_percentage(1e308, 1e308)

    def test_invalid_format_settings_rejected(self):
        with self.assertRaises(ValueError):
            format_number(10, {"decimal_places": 2, "scientific_notation": "yes"})

    def test_boolean_number_rejected(self):
        with self.assertRaises(ValueError):
            percentage_of(True, 10)

if __name__ == "__main__":
    unittest.main()
