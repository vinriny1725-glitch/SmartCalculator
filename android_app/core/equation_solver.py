import cmath
import math

def _valid(*values):
    if any(isinstance(v, bool) for v in values):
        raise ValueError("Boolean values are not valid coefficients.")
    try:
        result = tuple(float(v) for v in values)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter valid numeric coefficients.")
    if not all(math.isfinite(v) for v in result):
        raise ValueError("Coefficients must be finite numbers.")
    return result

def _check_result(*values):
    for value in values:
        if isinstance(value, complex):
            if not math.isfinite(value.real) or not math.isfinite(value.imag):
                raise ValueError("Solution exceeds supported range.")
        elif not math.isfinite(value):
            raise ValueError("Solution exceeds supported range.")
    return values

def solve_linear(a, b):
    a, b = _valid(a, b)
    if a == 0:
        return ("infinite", None) if b == 0 else ("none", None)
    try:
        return "one", _check_result(-b / a)[0]
    except OverflowError:
        raise ValueError("Solution exceeds supported range.")

def solve_quadratic(a, b, c):
    a, b, c = _valid(a, b, c)
    if a == 0:
        return solve_linear(b, c)
    try:
        discriminant = b * b - 4 * a * c
        if not math.isfinite(discriminant):
            raise ValueError("Solution exceeds supported range.")
        root = cmath.sqrt(discriminant)
        x1 = (-b + root) / (2 * a)
        x2 = (-b - root) / (2 * a)
        if abs(x1.imag) < 1e-12:
            x1 = x1.real
        if abs(x2.imag) < 1e-12:
            x2 = x2.real
        _check_result(x1, x2)
        return "two", (x1, x2)
    except OverflowError:
        raise ValueError("Solution exceeds supported range.")

def solve_simultaneous(a1, b1, c1, a2, b2, c2):
    a1, b1, c1, a2, b2, c2 = _valid(a1, b1, c1, a2, b2, c2)
    try:
        determinant = a1 * b2 - a2 * b1
        if not math.isfinite(determinant):
            raise ValueError("Solution exceeds supported range.")
        if determinant != 0:
            x = (c1 * b2 - c2 * b1) / determinant
            y = (a1 * c2 - a2 * c1) / determinant
            _check_result(x, y)
            return "one", (x, y)
        if a1 * c2 - a2 * c1 == 0 and b1 * c2 - b2 * c1 == 0:
            return "infinite", None
        return "none", None
    except OverflowError:
        raise ValueError("Solution exceeds supported range.")
