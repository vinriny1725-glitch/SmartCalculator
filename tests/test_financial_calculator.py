import unittest
from financial_calculator import *

class FinancialTests(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(simple_interest(1000, 5, 2), (100, 1100))
    def test_compound(self):
        self.assertAlmostEqual(compound_interest(1000, 10, 1, 1)[1], 1100)
    def test_emi_zero_rate(self):
        self.assertAlmostEqual(loan_emi(1200, 0, 12), 100)
    def test_emi(self):
        self.assertGreater(loan_emi(100000, 5, 120), 0)
    def test_repayment(self):
        self.assertAlmostEqual(loan_repayment(1200, 0, 12)[1], 1200)
    def test_discount(self):
        self.assertEqual(discount(200, 10), (20, 180))
    def test_profit(self):
        self.assertEqual(profit_loss(100, 125), (25, 25))
    def test_loss(self):
        self.assertEqual(profit_loss(100, 80), (-20, -20))
    def test_tax(self):
        self.assertEqual(tax_calculator(100, 6), (6, 106))
    def test_percentage_change(self):
        self.assertEqual(percentage_change(100, 125), 25)
    def test_zero_original(self):
        with self.assertRaises(ValueError):
            percentage_change(0, 10)
    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            discount(100, 120)
    def test_negative_principal(self):
        with self.assertRaises(ValueError):
            simple_interest(-100, 5, 2)
    def test_invalid_months(self):
        with self.assertRaises(ValueError):
            loan_emi(1000, 5, 0)
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            tax_calculator(float("inf"), 5)


    def test_simple_interest_overflow(self):
        with self.assertRaises(ValueError):
            simple_interest(1e308, 1e308, 1e308)

    def test_tax_overflow(self):
        with self.assertRaises(ValueError):
            tax_calculator(1e308, 1e308)

    def test_repayment_overflow(self):
        with self.assertRaises(ValueError):
            loan_repayment(1e308, 1e308, 1200)

    def test_boolean_rejected(self):
        with self.assertRaises(ValueError):
            simple_interest(True, 5, 2)

if __name__ == "__main__":
    unittest.main()
