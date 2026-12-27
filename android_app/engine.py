import json
import math
from fractions import Fraction
from pathlib import Path

from core import (
    datetime_calculator as dates,
    equation_solver as equations,
    financial_calculator as finance,
    graph_plotter as graphs,
    smart_expression as expressions,
    smart_tools as tools,
    statistics_calculator as stats,
    unit_converter as units,
)


class CalculatorEngine:
    def __init__(self, data_dir=None):
        self.data_dir = Path(data_dir) if data_dir else Path(__file__).parent / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.history_file = self.data_dir / "history.json"
        self.settings_file = self.data_dir / "settings.json"
        self.memory_file = self.data_dir / "memory.json"
        self.last_answer = None
        self.memory = None
        self.settings = {"decimal_places": 6, "scientific_notation": False}
        self._load_state()

    def _load_state(self):
        try:
            data = json.loads(self.history_file.read_text(encoding="utf-8"))
            self.history = data if isinstance(data, list) else []
        except (OSError, ValueError):
            self.history = []

        try:
            saved = json.loads(self.settings_file.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                p = saved.get("decimal_places", 6)
                s = saved.get("scientific_notation", False)
                if type(p) is int and 0 <= p <= 15 and type(s) is bool:
                    self.settings = {"decimal_places": p, "scientific_notation": s}
        except (OSError, ValueError):
            pass

        try:
            saved = json.loads(self.memory_file.read_text(encoding="utf-8"))
            value = saved.get("memory")
            if value is not None and math.isfinite(float(value)):
                self.memory = float(value)
            value = saved.get("last_answer")
            if value is not None and math.isfinite(float(value)):
                self.last_answer = float(value)
        except (OSError, ValueError, TypeError, AttributeError):
            pass

    def _save_state(self):
        self.history_file.write_text(json.dumps(self.history, indent=2), encoding="utf-8")
        self.settings_file.write_text(json.dumps(self.settings, indent=2), encoding="utf-8")
        self.memory_file.write_text(json.dumps({
            "memory": self.memory, "last_answer": self.last_answer
        }, indent=2), encoding="utf-8")

    def _record(self, expression, result):
        if isinstance(result, (complex, bool)):
            raise ValueError("Result must be a real number.")

        if not isinstance(result, (int, float, Fraction)):
            raise ValueError("Invalid numeric result.")

        try:
            numeric_result = float(result)
        except (TypeError, ValueError, OverflowError):
            raise ValueError("Result is outside the supported numeric range.")

        if not math.isfinite(numeric_result):
            raise ValueError("Result is outside the supported numeric range.")

        self.last_answer = numeric_result
        entry = {"expression": str(expression), "result": str(result)}
        self.history.append(entry)
        self._save_state()
        return result

    def calculate_basic(self, choice, *values):
        try:
            c = int(choice)
            if any(isinstance(x, bool) for x in values):
                raise ValueError("Boolean values are not valid calculator inputs.")
            v = [float(x) for x in values]
        except (TypeError, ValueError, OverflowError):
            raise ValueError("Enter valid numeric inputs.")

        if not all(math.isfinite(x) for x in v):
            raise ValueError("Inputs must be finite numbers.")

        if c in (1, 2, 3, 4, 5):
            if len(v) != 2:
                raise ValueError("This operation requires two numbers.")
            x, y = v
            operations = {
                1: (lambda: x + y, "+"),
                2: (lambda: x - y, "-"),
                3: (lambda: x * y, "*"),
                4: (lambda: x / y, "/"),
                5: (lambda: x ** y, "^"),
            }
            fn, symbol = operations[c]
            try:
                result = fn()
            except OverflowError:
                raise ValueError("Result is outside the supported numeric range.")
            return self._record(f"{x} {symbol} {y}", result)

        if c == 7:
            if len(v) != 2:
                raise ValueError("Percentage requires two numbers.")
            x, y = v
            try:
                result = x * y / 100
            except OverflowError:
                raise ValueError("Result is outside the supported numeric range.")
            return self._record(f"{y}% of {x}", result)

        if c == 22:
            if len(v) != 2 or not all(x.is_integer() for x in v):
                raise ValueError("Enter two whole numbers.")
            result = Fraction(int(v[0]), int(v[1]))
            return self._record("Simplify fraction", result)

        if c in (23, 24, 25, 26, 27):
            if len(v) != 2 or not all(x.is_integer() for x in v):
                raise ValueError("Enter two whole numbers.")
            x, y = map(int, v)
            if c == 23: result = math.gcd(x, y)
            elif c == 24: result = math.lcm(x, y)
            elif c == 25:
                if x < 0 or y < 0 or y > x: raise ValueError("Require n >= r >= 0.")
                result = math.perm(x, y)
            elif c == 26:
                if x < 0 or y < 0 or y > x: raise ValueError("Require n >= r >= 0.")
                result = math.comb(x, y)
            else:
                if y == 0: raise ValueError("Modulo divisor cannot be zero.")
                result = x % y
            return self._record(f"Operation {c}: {x}, {y}", result)

        if c == 28:
            if len(v) != 2 or not v[1].is_integer() or not -12 <= v[1] <= 12:
                raise ValueError("Provide a number and decimal places from -12 to 12.")
            return self._record("Round", round(v[0], int(v[1])))

        if c in (29, 30):
            if len(v) != 1: raise ValueError("This operation requires one number.")
            result = math.floor(v[0]) if c == 29 else math.ceil(v[0])
            return self._record("Floor" if c == 29 else "Ceiling", result)

        if c in (6, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19, 20, 21):
            if len(v) != 1: raise ValueError("This operation requires one number.")
            x = v[0]
            if c == 6:
                if x < 0: raise ValueError("Square root requires a non-negative number.")
                result = math.sqrt(x)
            elif c == 8: result = math.sin(math.radians(x))
            elif c == 9: result = math.cos(math.radians(x))
            elif c == 10:
                remainder = math.remainder(x, 180.0)
                if math.isclose(abs(remainder), 90.0, rel_tol=0.0, abs_tol=1e-12):
                    raise ValueError("Tangent is undefined at this angle.")
                result = math.tan(math.radians(x))
            elif c == 11:
                if x <= 0: raise ValueError("Logarithm requires a positive number.")
                result = math.log10(x)
            elif c == 12:
                if x < 0 or not x.is_integer():
                    raise ValueError("Factorial requires a non-negative integer.")
                if x > 170:
                    raise ValueError("Factorial is limited to 170.")
                result = math.factorial(int(x))
            elif c in (15, 16):
                if not -1 <= x <= 1: raise ValueError("Inverse trigonometry requires a value from -1 to 1.")
                result = math.degrees(math.asin(x) if c == 15 else math.acos(x))
            elif c == 17: result = math.degrees(math.atan(x))
            elif c == 18:
                if x <= 0: raise ValueError("Natural logarithm requires a positive number.")
                result = math.log(x)
            elif c == 19: result = math.exp(x)
            elif c == 20: result = abs(x)
            else:
                if x == 0: raise ValueError("Cannot calculate reciprocal of zero.")
                result = 1 / x
            return self._record(f"Operation {c}: {x}", result)

        raise ValueError("Unknown calculator operation.")

    def evaluate(self, expression):
        return self._record(expression, expressions.evaluate_expression(expression))

    def convert(self, value, category, from_unit, to_unit):
        return units.convert(value, category, from_unit, to_unit)

    def finance(self, operation, *args):
        allowed = {
            "simple_interest", "compound_interest", "loan_emi",
            "loan_repayment", "discount", "profit_loss",
            "tax_calculator", "percentage_change"
        }
        if operation not in allowed:
            raise ValueError("Unknown financial operation.")
        return getattr(finance, operation)(*args)

    def solve_equation(self, operation, *args):
        allowed = {"solve_linear", "solve_quadratic", "solve_simultaneous"}
        if operation not in allowed:
            raise ValueError("Unknown equation operation.")
        return getattr(equations, operation)(*args)

    def date_calculation(self, operation, *args):
        allowed = {
            "date_difference", "add_days", "subtract_days", "calculate_age",
            "days_in_month", "days_in_year", "is_leap_year", "weekday"
        }
        if operation not in allowed:
            raise ValueError("Unknown date operation.")
        return getattr(dates, operation)(*args)

    def statistics(self, operation, values):
        allowed = {"count", "total", "mean", "median", "mode",
                   "data_range", "variance", "standard_deviation"}
        if operation not in allowed:
            raise ValueError("Unknown statistics operation.")
        return getattr(stats, operation)(values)

    def graph(self, expressions_list, **ranges):
        return graphs.plot_graph(expressions_list, **ranges)

    def smart_percentage(self, operation, *args, **kwargs):
        allowed = {"percentage_of", "percentage_change", "adjust_by_percentage"}
        if operation not in allowed:
            raise ValueError("Unknown smart tool.")
        return getattr(tools, operation)(*args, **kwargs)

    def set_settings(self, decimal_places=None, scientific_notation=None):
        updated = self.settings.copy()
        if decimal_places is not None:
            if type(decimal_places) is not int or not 0 <= decimal_places <= 15:
                raise ValueError("Decimal places must be from 0 to 15.")
            updated["decimal_places"] = decimal_places
        if scientific_notation is not None:
            if type(scientific_notation) is not bool:
                raise ValueError("Scientific notation must be true or false.")
            updated["scientific_notation"] = scientific_notation
        self.settings = updated
        self._save_state()
        return self.settings.copy()

    def format_result(self, value):
        return tools.format_number(value, self.settings)

    def memory_action(self, action):
        if action == "store":
            if self.last_answer is None:
                raise ValueError("No previous answer.")
            self.memory = self.last_answer

        elif action == "recall":
            if self.memory is None:
                raise ValueError("Memory is empty.")
            return self.memory

        elif action in ("add", "subtract"):
            if self.last_answer is None:
                raise ValueError("No previous answer.")

            current = self.memory or 0
            try:
                candidate = (
                    current + self.last_answer
                    if action == "add"
                    else current - self.last_answer
                )
            except OverflowError:
                raise ValueError("Memory result is outside the supported range.")

            if not math.isfinite(candidate):
                raise ValueError("Memory result is outside the supported range.")

            self.memory = candidate

        elif action == "clear":
            self.memory = None

        else:
            raise ValueError("Unknown memory action.")

        self._save_state()
        return self.memory

    def get_history(self):
        return list(reversed(self.history))

    def clear_history(self):
        self.history.clear()
        self._save_state()
