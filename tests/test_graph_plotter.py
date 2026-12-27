import unittest
from graph_plotter import evaluate_function, plot_graph

class GraphTests(unittest.TestCase):
    def test_linear(self):
        self.assertAlmostEqual(evaluate_function("2*x + 1", 3), 7)
    def test_quadratic(self):
        self.assertAlmostEqual(evaluate_function("x**2", -3), 9)
    def test_sine(self):
        import math
        self.assertAlmostEqual(evaluate_function("sin(x)", math.pi / 2), 1)
    def test_constant_pi(self):
        import math
        self.assertAlmostEqual(evaluate_function("pi*x", 2), 2 * math.pi)
    def test_sqrt(self):
        self.assertEqual(evaluate_function("sqrt(x)", 9), 3)
    def test_unknown_name(self):
        with self.assertRaises(ValueError):
            evaluate_function("y + 2", 1)
    def test_unsafe_code(self):
        with self.assertRaises(ValueError):
            evaluate_function("__import__('os')", 1)
    def test_attribute_access(self):
        with self.assertRaises(ValueError):
            evaluate_function("math.sqrt(x)", 4)
    def test_divide_zero(self):
        with self.assertRaises(ValueError):
            evaluate_function("1/x", 0)
    def test_graph_output(self):
        graph = plot_graph("x", -5, 5, -5, 5)
        self.assertIn("*", graph)
        self.assertIn("+", graph)
    def test_multiple_functions(self):
        graph = plot_graph(["x", "x**2"], -5, 5, -5, 5)
        self.assertIn("o", graph)
    def test_invalid_ranges(self):
        with self.assertRaises(ValueError):
            plot_graph("x", 5, -5, -5, 5)
    def test_empty_functions(self):
        with self.assertRaises(ValueError):
            plot_graph([])
    def test_too_many_functions(self):
        with self.assertRaises(ValueError):
            plot_graph(["x"] * 6)


    def test_nonfinite_x_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_function("x", float("inf"))

    def test_empty_expression_rejected(self):
        with self.assertRaises(ValueError):
            plot_graph(["x", " "])

    def test_boolean_range_rejected(self):
        with self.assertRaises(ValueError):
            plot_graph("x", False, 5, -5, 5)

    def test_invalid_dimensions_rejected(self):
        with self.assertRaises(ValueError):
            plot_graph("x", width=20.5)

if __name__ == "__main__":
    unittest.main()
