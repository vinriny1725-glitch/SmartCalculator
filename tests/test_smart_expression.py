import unittest
from smart_expression import evaluate_expression


class ExpressionTests(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(evaluate_expression("25 * (8 + 2)"), 250)

    def test_power(self):
        self.assertEqual(evaluate_expression("2 ** 5"), 32)

    def test_sqrt(self):
        self.assertEqual(evaluate_expression("sqrt(144)"), 12)

    def test_sine_degrees(self):
        self.assertAlmostEqual(evaluate_expression("sin(30)"), 0.5)

    def test_cosine_degrees(self):
        self.assertAlmostEqual(evaluate_expression("cos(60)"), 0.5)

    def test_log(self):
        self.assertEqual(evaluate_expression("log(100)"), 2)

    def test_natural_log(self):
        self.assertAlmostEqual(evaluate_expression("ln(e)"), 1)

    def test_constants(self):
        self.assertAlmostEqual(
            evaluate_expression("pi * 2"), 2 * 3.141592653589793
        )

    def test_factorial(self):
        self.assertEqual(evaluate_expression("factorial(5)"), 120)

    def test_factorial_float_integer(self):
        self.assertEqual(evaluate_expression("factorial(5.0)"), 120)

    def test_factorial_limit(self):
        self.assertEqual(
            evaluate_expression("factorial(170)"), __import__("math").factorial(170)
        )

    def test_factorial_above_limit(self):
        with self.assertRaisesRegex(ValueError, "limited to 170"):
            evaluate_expression("factorial(171)")

    def test_negative_factorial(self):
        with self.assertRaises(ValueError):
            evaluate_expression("factorial(-1)")

    def test_non_integer_factorial(self):
        with self.assertRaises(ValueError):
            evaluate_expression("factorial(3.5)")

    def test_round(self):
        self.assertEqual(evaluate_expression("round(3.14159, 2)"), 3.14)

    def test_modulo(self):
        self.assertEqual(evaluate_expression("17 % 5"), 2)

    def test_tangent_45_degrees(self):
        self.assertAlmostEqual(evaluate_expression("tan(45)"), 1.0)

    def test_tangent_90_degrees(self):
        with self.assertRaisesRegex(ValueError, "undefined"):
            evaluate_expression("tan(90)")

    def test_tangent_270_degrees(self):
        with self.assertRaisesRegex(ValueError, "undefined"):
            evaluate_expression("tan(270)")

    def test_tangent_180_degrees(self):
        self.assertAlmostEqual(evaluate_expression("tan(180)"), 0.0)

    def test_function_missing_argument(self):
        with self.assertRaises(ValueError):
            evaluate_expression("sqrt()")

    def test_function_extra_argument(self):
        with self.assertRaises(ValueError):
            evaluate_expression("sqrt(9, 16)")

    def test_round_extra_arguments(self):
        with self.assertRaises(ValueError):
            evaluate_expression("round(3.14, 1, 2)")

    def test_divide_zero(self):
        with self.assertRaises(ValueError):
            evaluate_expression("5 / 0")

    def test_invalid_function(self):
        with self.assertRaises(ValueError):
            evaluate_expression("unknown(5)")

    def test_code_blocked(self):
        with self.assertRaises(ValueError):
            evaluate_expression("__import__('os')")

    def test_attribute_blocked(self):
        with self.assertRaises(ValueError):
            evaluate_expression("math.sqrt(9)")

    def test_empty(self):
        with self.assertRaises(ValueError):
            evaluate_expression("")


if __name__ == "__main__":
    unittest.main()
