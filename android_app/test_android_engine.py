import tempfile
import unittest
from pathlib import Path
from engine import CalculatorEngine

class AndroidEngineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.engine = CalculatorEngine(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_basic(self):
        self.assertEqual(self.engine.calculate_basic(1, 2, 3), 5)


    def test_fraction(self):
        result = self.engine.calculate_basic(22, 2, 4)
        self.assertEqual(str(result), "1/2")
        self.assertAlmostEqual(self.engine.last_answer, 0.5)
        self.assertEqual(self.engine.get_history()[0]["result"], "1/2")

    def test_expression(self):
        self.assertEqual(self.engine.evaluate("sqrt(81)"), 9)

    def test_scientific_tangent_45(self):
        self.assertAlmostEqual(self.engine.calculate_basic(10, 45), 1.0)

    def test_scientific_tangent_90_rejected(self):
        with self.assertRaisesRegex(ValueError, "undefined"):
            self.engine.calculate_basic(10, 90)

    def test_scientific_tangent_270_rejected(self):
        with self.assertRaisesRegex(ValueError, "undefined"):
            self.engine.calculate_basic(10, 270)

    def test_scientific_factorial(self):
        self.assertEqual(self.engine.calculate_basic(12, 5), 120)

    def test_scientific_factorial_limit(self):
        with self.assertRaisesRegex(ValueError, "limited to 170"):
            self.engine.calculate_basic(12, 171)

    def test_unit_conversion(self):
        self.assertAlmostEqual(self.engine.convert(1, "length", "km", "m"), 1000)

    def test_finance(self):
        interest, total = self.engine.finance("simple_interest", 1000, 10, 2)
        self.assertEqual((interest, total), (200, 1200))

    def test_equation(self):
        self.assertEqual(self.engine.solve_equation("solve_linear", 2, -8), ("one", 4))

    def test_date(self):
        self.assertEqual(self.engine.date_calculation("date_difference", "2026-01-01", "2026-01-11"), 10)

    def test_statistics(self):
        self.assertEqual(self.engine.statistics("mean", [2, 4, 6]), 4)

    def test_memory_and_persistence(self):
        self.engine.calculate_basic(1, 10, 5)
        self.engine.memory_action("store")
        second = CalculatorEngine(self.temp.name)
        self.assertEqual(second.memory_action("recall"), 15)
        self.assertEqual(second.last_answer, 15)

    def test_settings(self):
        self.engine.set_settings(decimal_places=4, scientific_notation=True)
        second = CalculatorEngine(self.temp.name)
        self.assertEqual(second.settings["decimal_places"], 4)
        self.assertTrue(second.settings["scientific_notation"])

    def test_history(self):
        self.engine.calculate_basic(1, 1, 2)
        self.assertEqual(len(self.engine.get_history()), 1)
        self.engine.clear_history()
        self.assertEqual(len(self.engine.get_history()), 0)


    def test_power_overflow_rejected(self):
        with self.assertRaisesRegex(ValueError, "supported numeric range"):
            self.engine.calculate_basic(5, 1e308, 2)

    def test_multiplication_infinity_rejected(self):
        with self.assertRaisesRegex(ValueError, "supported numeric range"):
            self.engine.calculate_basic(3, 1e308, 1e308)

    def test_invalid_numeric_input_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid numeric inputs"):
            self.engine.calculate_basic(1, "not-a-number", 2)

    def test_boolean_input_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid numeric inputs"):
            self.engine.calculate_basic(1, True, 2)

    def test_percentage_overflow_rejected(self):
        with self.assertRaisesRegex(ValueError, "supported numeric range"):
            self.engine.calculate_basic(7, 1e308, 1e308)

    def test_huge_integer_result_rejected(self):
        with self.assertRaisesRegex(ValueError, "supported numeric range"):
            self.engine._record("large integer", 10 ** 1000)

    def test_memory_overflow_rejected_without_changing_memory(self):
        self.engine.memory = 1e308
        self.engine.last_answer = 1e308
        with self.assertRaisesRegex(ValueError, "supported range"):
            self.engine.memory_action("add")
        self.assertEqual(self.engine.memory, 1e308)

    def test_memory_subtraction_overflow_rejected(self):
        self.engine.memory = -1e308
        self.engine.last_answer = 1e308
        with self.assertRaisesRegex(ValueError, "supported range"):
            self.engine.memory_action("subtract")
        self.assertEqual(self.engine.memory, -1e308)


if __name__ == "__main__":
    unittest.main()
