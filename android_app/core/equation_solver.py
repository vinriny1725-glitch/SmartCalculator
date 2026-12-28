import cmath
import math


def _validate_coefficients(*values):
    validated = []

    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Coefficients must be valid finite numbers.")

        try:
            number = float(value)
        except (ValueError, OverflowError):
            raise ValueError("Coefficients must be valid finite numbers.")

        if not math.isfinite(number):
            raise ValueError("Coefficients must be finite numbers.")

        validated.append(number)

    return validated


def _ensure_finite(value):
    if isinstance(value, complex):
        if not math.isfinite(value.real) or not math.isfinite(value.imag):
            raise ValueError("Calculation result is outside the supported range.")
    elif not math.isfinite(value):
        raise ValueError("Calculation result is outside the supported range.")

    return value


def solve_linear(a, b):
    a, b = _validate_coefficients(a, b)

    if a == 0:
        return ("infinite", None) if b == 0 else ("none", None)

    result = _ensure_finite(-b / a)
    return ("one", result)


def solve_quadratic(a, b, c):
    a, b, c = _validate_coefficients(a, b, c)

    if a == 0:
        return solve_linear(b, c)

    discriminant = _ensure_finite(b * b - 4 * a * c)
    root = cmath.sqrt(discriminant)

    denominator = _ensure_finite(2 * a)

    x1 = _ensure_finite((-b + root) / denominator)
    x2 = _ensure_finite((-b - root) / denominator)

    if abs(x1.imag) < 1e-12:
        x1 = x1.real

    if abs(x2.imag) < 1e-12:
        x2 = x2.real

    return ("two", (x1, x2))


def solve_simultaneous(a1, b1, c1, a2, b2, c2):
    a1, b1, c1, a2, b2, c2 = _validate_coefficients(
        a1, b1, c1, a2, b2, c2
    )

    determinant = _ensure_finite(a1 * b2 - a2 * b1)

    if determinant != 0:
        numerator_x = _ensure_finite(c1 * b2 - c2 * b1)
        numerator_y = _ensure_finite(a1 * c2 - a2 * c1)

        x = _ensure_finite(numerator_x / determinant)
        y = _ensure_finite(numerator_y / determinant)

        return ("one", (x, y))

    condition_1 = _ensure_finite(a1 * c2 - a2 * c1)
    condition_2 = _ensure_finite(b1 * c2 - b2 * c1)

    if condition_1 == 0 and condition_2 == 0:
        return ("infinite", None)

    return ("none", None)


def run_equation_solver():
    print("\n=== EQUATION SOLVER ===")
    print("1. Linear equation (ax + b = 0)")
    print("2. Quadratic equation (ax² + bx + c = 0)")
    print("3. Two-variable simultaneous equations")
    print("0. Return")

    choice = input("Choose: ").strip()

    try:
        if choice == "1":
            a = float(input("Enter a: "))
            b = float(input("Enter b: "))
            status, result = solve_linear(a, b)

        elif choice == "2":
            a = float(input("Enter a: "))
            b = float(input("Enter b: "))
            c = float(input("Enter c: "))
            status, result = solve_quadratic(a, b, c)

        elif choice == "3":
            print("Equation 1: a1*x + b1*y = c1")
            a1 = float(input("Enter a1: "))
            b1 = float(input("Enter b1: "))
            c1 = float(input("Enter c1: "))

            print("Equation 2: a2*x + b2*y = c2")
            a2 = float(input("Enter a2: "))
            b2 = float(input("Enter b2: "))
            c2 = float(input("Enter c2: "))

            status, result = solve_simultaneous(
                a1, b1, c1, a2, b2, c2
            )

        elif choice == "0":
            return

        else:
            print("Invalid choice.")
            return

        if status == "one":
            print("Solution:", result)
        elif status == "two":
            print("Roots:", result)
        elif status == "infinite":
            print("Infinitely many solutions.")
        else:
            print("No solution.")

    except (ValueError, OverflowError, ZeroDivisionError) as error:
        print("Error:", error)
