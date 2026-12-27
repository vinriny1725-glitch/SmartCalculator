import unittest
from equation_solver import (
    solve_linear, solve_quadratic, solve_simultaneous
)

class EquationTests(unittest.TestCase):
    def test_linear_positive(self):
        self.assertEqual(solve_linear(2, -8), ("one", 4))
    def test_linear_negative(self):
        self.assertEqual(solve_linear(2, 8), ("one", -4))
    def test_linear_infinite(self):
        self.assertEqual(solve_linear(0, 0), ("infinite", None))
    def test_linear_none(self):
        self.assertEqual(solve_linear(0, 5), ("none", None))
    def test_quadratic_two_roots(self):
        status, roots = solve_quadratic(1, -5, 6)
        self.assertEqual(status, "two")
        self.assertEqual(set(roots), {2, 3})
    def test_quadratic_repeated_root(self):
        status, roots = solve_quadratic(1, -4, 4)
        self.assertEqual(status, "two")
        self.assertEqual(roots, (2, 2))
    def test_quadratic_complex_roots(self):
        status, roots = solve_quadratic(1, 0, 1)
        self.assertEqual(status, "two")
        self.assertAlmostEqual(abs(roots[0].imag), 1)
        self.assertAlmostEqual(abs(roots[1].imag), 1)
    def test_quadratic_linear_case(self):
        self.assertEqual(solve_quadratic(0, 2, -6), ("one", 3))
    def test_quadratic_degenerate_infinite(self):
        self.assertEqual(solve_quadratic(0, 0, 0), ("infinite", None))
    def test_simultaneous(self):
        status, result = solve_simultaneous(1, 1, 5, 1, -1, 1)
        self.assertEqual(status, "one")
        self.assertEqual(result, (3, 2))
    def test_simultaneous_fraction(self):
        status, result = solve_simultaneous(2, 1, 5, 1, -1, 1)
        self.assertEqual(status, "one")
        self.assertAlmostEqual(result[0], 2)
        self.assertAlmostEqual(result[1], 1)
    def test_simultaneous_infinite(self):
        self.assertEqual(
            solve_simultaneous(1, 2, 3, 2, 4, 6),
            ("infinite", None)
        )
    def test_simultaneous_none(self):
        self.assertEqual(
            solve_simultaneous(1, 2, 3, 2, 4, 7),
            ("none", None)
        )
    def test_simultaneous_vertical(self):
        status, result = solve_simultaneous(1, 0, 4, 0, 1, 3)
        self.assertEqual(status, "one")
        self.assertEqual(result, (4, 3))
    def test_simultaneous_swapped(self):
        status, result = solve_simultaneous(0, 1, 3, 1, 0, 4)
        self.assertEqual(status, "one")
        self.assertEqual(result, (4, 3))


    def test_nonfinite_coefficient_rejected(self):
        with self.assertRaises(ValueError):
            solve_linear(float("inf"), 2)

    def test_nan_coefficient_rejected(self):
        with self.assertRaises(ValueError):
            solve_quadratic(1, float("nan"), 1)

    def test_boolean_coefficient_rejected(self):
        with self.assertRaises(ValueError):
            solve_linear(True, 2)

    def test_quadratic_overflow_rejected(self):
        with self.assertRaises(ValueError):
            solve_quadratic(1e308, 1e308, 1e308)

if __name__ == "__main__":
    unittest.main()
