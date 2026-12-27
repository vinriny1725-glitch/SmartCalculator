
import math
from smart_expression import run_smart_expression
from equation_solver import run_equation_solver
from graph_plotter import run_graph_plotter
from smart_tools import run_smart_tools
from statistics_calculator import run_statistics_calculator
from datetime_calculator import run_datetime_calculator
from financial_calculator import run_financial_calculator
from unit_converter import run_unit_converter
from fractions import Fraction
from pathlib import Path
from datetime import datetime

HISTORY = Path("history.txt")
LAST_ANSWER = None
MEMORY = None

def read_number(prompt):
    global LAST_ANSWER
    raw = input(prompt).strip()
    if raw.casefold() == "ans":
        if LAST_ANSWER is None:
            raise ValueError("There is no previous answer yet.")
        return float(LAST_ANSWER)
    value = float(raw)
    if not math.isfinite(value):
        raise ValueError("Please enter a finite number.")
    return value

def read_integer(prompt):
    value = read_number(prompt)
    if not value.is_integer():
        raise ValueError("Please enter a whole number.")
    return int(value)

def calculate():
    global LAST_ANSWER, MEMORY

    print("\n=== SMART CALCULATOR ===")
    options = [
        "1. Addition", "2. Subtraction", "3. Multiplication",
        "4. Division", "5. Power", "6. Square Root",
        "7. Percentage", "8. Sine", "9. Cosine",
        "10. Tangent", "11. Logarithm (base 10)",
        "12. Factorial", "13. View History",
        "14. Clear History", "15. Inverse Sine",
        "16. Inverse Cosine", "17. Inverse Tangent",
        "18. Natural Logarithm", "19. Exponential (e^x)",
        "20. Absolute Value", "21. Reciprocal",
        "22. Simplify Fraction", "23. GCD", "24. LCM",
        "25. Permutations (nPr)", "26. Combinations (nCr)",
        "27. Modulo", "28. Round", "29. Floor", "30. Ceiling",
        "31. Memory Store (MS)", "32. Memory Recall (MR)",
        "33. Memory Add (M+)", "34. Memory Subtract (M-)",
        "35. Memory Clear (MC)", "36. Show Last Answer (Ans)",
        "37. Unit Converter", "38. Financial Calculator", "39. Date & Time Calculator", "40. Statistics Calculator", "41. Smart Expression Calculator", "42. Equation Solver", "43. Graph Plotter", "44. Smart Tools & Settings",
        "0. Exit"
    ]
    for option in options:
        print(option)

    while True:
        try:
            choice = input("\nChoose: ").strip()

            if choice == "0":
                print("Calculator closed.")
                break

            if choice == "44":
                run_smart_tools()
                continue

            if choice == "43":
                run_graph_plotter()
                continue

            if choice == "42":
                run_equation_solver()
                continue

            if choice == "41":
                run_smart_expression()
                continue

            if choice == "40":
                run_statistics_calculator()
                continue

            if choice == "39":
                run_datetime_calculator()
                continue

            if choice == "38":
                run_financial_calculator()
                continue

            if choice == "37":
                run_unit_converter()
                continue

            if choice == "13":
                if HISTORY.exists() and HISTORY.stat().st_size:
                    print("\n=== CALCULATION HISTORY ===")
                    print(HISTORY.read_text(encoding="utf-8"))
                else:
                    print("No calculation history yet.")
                continue

            if choice == "14":
                confirm = input("Clear all history? Type YES to confirm: ").strip()
                if confirm == "YES":
                    HISTORY.write_text("", encoding="utf-8")
                    print("History cleared.")
                else:
                    print("History preserved.")
                continue

            if choice == "31":
                if LAST_ANSWER is None:
                    raise ValueError("There is no previous answer to store.")
                MEMORY = LAST_ANSWER
                print("Memory stored:", format(MEMORY, ".12g"))
                continue

            if choice == "32":
                if MEMORY is None:
                    print("Memory is empty.")
                else:
                    print("Memory:", format(MEMORY, ".12g"))
                continue

            if choice == "33":
                if LAST_ANSWER is None:
                    raise ValueError("There is no previous answer to add.")
                MEMORY = (MEMORY or 0) + LAST_ANSWER
                if not math.isfinite(MEMORY):
                    MEMORY = None
                    raise ValueError("Memory result is outside the supported range.")
                print("Memory updated:", format(MEMORY, ".12g"))
                continue

            if choice == "34":
                if LAST_ANSWER is None:
                    raise ValueError("There is no previous answer to subtract.")
                MEMORY = (MEMORY or 0) - LAST_ANSWER
                if not math.isfinite(MEMORY):
                    MEMORY = None
                    raise ValueError("Memory result is outside the supported range.")
                print("Memory updated:", format(MEMORY, ".12g"))
                continue

            if choice == "35":
                MEMORY = None
                print("Memory cleared.")
                continue

            if choice == "36":
                if LAST_ANSWER is None:
                    print("There is no previous answer yet.")
                else:
                    print("Last Answer:", format(LAST_ANSWER, ".12g"))
                continue

            if choice == "22":
                numerator = read_integer("Enter numerator: ")
                denominator = read_integer("Enter denominator: ")
                result = Fraction(numerator, denominator)
                expression = f"simplify({numerator}/{denominator})"
                formatted = str(result)

            elif choice in ("23", "24", "25", "26", "27"):
                x = read_integer("Enter first integer: ")
                y = read_integer("Enter second integer: ")

                if choice == "23":
                    result = math.gcd(x, y)
                    expression = f"GCD({x}, {y})"
                elif choice == "24":
                    result = math.lcm(x, y)
                    expression = f"LCM({x}, {y})"
                elif choice == "25":
                    if x < 0 or y < 0 or y > x:
                        raise ValueError("Permutation requires n >= r >= 0.")
                    result = math.perm(x, y)
                    expression = f"{x}P{y}"
                elif choice == "26":
                    if x < 0 or y < 0 or y > x:
                        raise ValueError("Combination requires n >= r >= 0.")
                    result = math.comb(x, y)
                    expression = f"{x}C{y}"
                else:
                    if y == 0:
                        raise ValueError("Modulo divisor cannot be zero.")
                    result = x % y
                    expression = f"{x} % {y}"
                formatted = format(result, ".12g")

            elif choice == "28":
                x = read_number("Enter number: ")
                places = read_integer("Decimal places (-12 to 12): ")
                if not -12 <= places <= 12:
                    raise ValueError("Decimal places must be between -12 and 12.")
                result = round(x, places)
                expression = f"round({x:g}, {places})"
                formatted = format(result, ".12g")

            elif choice in ("29", "30"):
                x = read_number("Enter number: ")
                if choice == "29":
                    result = math.floor(x)
                    expression = f"floor({x:g})"
                else:
                    result = math.ceil(x)
                    expression = f"ceil({x:g})"
                formatted = format(result, ".12g")

            elif choice in ("6", "8", "9", "10", "11", "12",
                            "15", "16", "17", "18", "19", "20", "21"):
                x = read_number("Enter number: ")

                if choice == "6":
                    if x < 0:
                        raise ValueError("Square root requires a non-negative number.")
                    result, expression = math.sqrt(x), f"sqrt({x:g})"
                elif choice == "8":
                    result, expression = math.sin(math.radians(x)), f"sin({x:g} degrees)"
                elif choice == "9":
                    result, expression = math.cos(math.radians(x)), f"cos({x:g} degrees)"
                elif choice == "10":
                    result, expression = math.tan(math.radians(x)), f"tan({x:g} degrees)"
                elif choice == "11":
                    if x <= 0:
                        raise ValueError("Logarithm requires a number greater than zero.")
                    result, expression = math.log10(x), f"log10({x:g})"
                elif choice == "12":
                    if not x.is_integer() or x < 0:
                        raise ValueError("Factorial requires a non-negative integer.")
                    result, expression = math.factorial(int(x)), f"{int(x)}!"
                elif choice == "15":
                    if not -1 <= x <= 1:
                        raise ValueError("Inverse sine requires a value from -1 to 1.")
                    result, expression = math.degrees(math.asin(x)), f"asin({x:g})"
                elif choice == "16":
                    if not -1 <= x <= 1:
                        raise ValueError("Inverse cosine requires a value from -1 to 1.")
                    result, expression = math.degrees(math.acos(x)), f"acos({x:g})"
                elif choice == "17":
                    result, expression = math.degrees(math.atan(x)), f"atan({x:g})"
                elif choice == "18":
                    if x <= 0:
                        raise ValueError("Natural logarithm requires a number greater than zero.")
                    result, expression = math.log(x), f"ln({x:g})"
                elif choice == "19":
                    result, expression = math.exp(x), f"e^{x:g}"
                elif choice == "20":
                    result, expression = abs(x), f"abs({x:g})"
                else:
                    if x == 0:
                        raise ValueError("Cannot calculate the reciprocal of zero.")
                    result, expression = 1 / x, f"1/({x:g})"

                formatted = format(result, ".12g")

            elif choice == "7":
                x = read_number("Enter value: ")
                y = read_number("Enter percentage: ")
                result = x * y / 100
                expression = f"{y:g}% of {x:g}"
                formatted = format(result, ".12g")

            elif choice in ("1", "2", "3", "4", "5"):
                x = read_number("First number: ")
                y = read_number("Second number: ")

                if choice == "1":
                    result, expression = x + y, f"{x:g} + {y:g}"
                elif choice == "2":
                    result, expression = x - y, f"{x:g} - {y:g}"
                elif choice == "3":
                    result, expression = x * y, f"{x:g} × {y:g}"
                elif choice == "4":
                    result, expression = x / y, f"{x:g} ÷ {y:g}"
                else:
                    result, expression = x ** y, f"{x:g} ^ {y:g}"

                if isinstance(result, complex):
                    raise ValueError("This operation does not produce a real number.")
                formatted = format(result, ".12g")

            else:
                print("Invalid choice.")
                continue

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Result is outside the supported numeric range.")

            LAST_ANSWER = float(result)
            timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
            print("Result:", formatted)

            with HISTORY.open("a", encoding="utf-8") as file:
                file.write(f"[{timestamp}] {expression} = {formatted}\n")

        except (ValueError, ZeroDivisionError, OverflowError) as e:
            print("Error:", e)

if __name__ == "__main__":
    calculate()
