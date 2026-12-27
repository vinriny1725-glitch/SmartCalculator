import unittest
from datetime_calculator import *

class DateTests(unittest.TestCase):
    def test_difference(self):
        self.assertEqual(date_difference("2026-01-01", "2026-01-11"), 10)
    def test_add(self):
        self.assertEqual(add_days("2026-01-01", 5).isoformat(), "2026-01-06")
    def test_subtract(self):
        self.assertEqual(subtract_days("2026-01-10", 5).isoformat(), "2026-01-05")
    def test_age(self):
        self.assertEqual(calculate_age("2000-01-01", "2026-01-01"), 26)
    def test_age_before_birthday(self):
        self.assertEqual(calculate_age("2000-12-31", "2026-01-01"), 25)
    def test_future_birth(self):
        with self.assertRaises(ValueError):
            calculate_age("2030-01-01", "2026-01-01")
    def test_month(self):
        self.assertEqual(days_in_month(2024, 2), 29)
    def test_year(self):
        self.assertEqual(days_in_year(2025), 365)
    def test_leap(self):
        self.assertTrue(is_leap_year(2024))
    def test_non_leap(self):
        self.assertFalse(is_leap_year(2025))
    def test_weekday(self):
        self.assertEqual(weekday("2026-01-01"), "Thursday")
    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            parse_date("2026-02-30")


    def test_invalid_iso_format(self):
        with self.assertRaises(ValueError):
            parse_date("2026-1-01")

    def test_fractional_days_rejected(self):
        with self.assertRaises(ValueError):
            add_days("2026-01-01", 1.5)

    def test_date_overflow_rejected(self):
        with self.assertRaises(ValueError):
            add_days("9999-12-31", 1)

    def test_invalid_month_rejected(self):
        with self.assertRaises(ValueError):
            days_in_month(2026, 13)

    def test_leap_day_age_rule(self):
        self.assertEqual(calculate_age("2000-02-29", "2025-02-28"), 25)

if __name__ == "__main__":
    unittest.main()
