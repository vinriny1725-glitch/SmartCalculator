import math

def _valid(*values):
    if any(isinstance(v, bool) for v in values):
        raise ValueError("Boolean values are not valid numbers.")
    try:
        values = tuple(float(v) for v in values)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter valid numbers.")
    if not all(math.isfinite(v) for v in values):
        raise ValueError("All inputs must be finite numbers.")
    return values

def _result(*values):
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Result exceeds supported range.")
    return values

def _whole(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a whole number.")
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{label} must be a whole number.")
    if not math.isfinite(number) or not number.is_integer():
        raise ValueError(f"{label} must be a whole number.")
    return int(number)

def simple_interest(principal, rate, years):
    p, r, t = _valid(principal, rate, years)
    if p < 0 or r < 0 or t < 0:
        raise ValueError("Values cannot be negative.")
    try:
        interest = p * r * t / 100
        interest, total = _result(interest, p + interest)
    except OverflowError:
        raise ValueError("Result exceeds supported range.")
    return interest, total

def compound_interest(principal, rate, years, compounds=1):
    p, r, t = _valid(principal, rate, years)
    n = _whole(compounds, "Compounds per year")
    if p < 0 or r < 0 or t < 0 or n <= 0:
        raise ValueError("Invalid compound-interest inputs.")
    try:
        amount = p * (1 + r / (100 * n)) ** (n * t)
        interest, amount = _result(amount - p, amount)
    except (OverflowError, ZeroDivisionError):
        raise ValueError("Result exceeds supported range.")
    return interest, amount

def loan_emi(principal, annual_rate, months):
    p, r = _valid(principal, annual_rate)
    n = _whole(months, "Months")
    if p < 0 or r < 0 or n <= 0:
        raise ValueError("Invalid loan inputs.")
    monthly = r / 1200
    if monthly == 0:
        return p / n
    try:
        factor = (1 + monthly) ** n
        result = p * monthly * factor / (factor - 1)
    except (OverflowError, ZeroDivisionError):
        raise ValueError("Result exceeds supported range.")
    return _result(result)[0]

def loan_repayment(principal, annual_rate, months):
    p, _ = _valid(principal, annual_rate)
    n = _whole(months, "Months")
    emi = loan_emi(p, annual_rate, n)
    try:
        total = emi * n
        interest = total - p
    except OverflowError:
        raise ValueError("Result exceeds supported range.")
    return _result(emi, total, interest)

def discount(price, percentage):
    p, d = _valid(price, percentage)
    if p < 0 or not 0 <= d <= 100:
        raise ValueError("Price must be non-negative and discount 0–100%.")
    saved = p * d / 100
    return _result(saved, p - saved)

def profit_loss(cost, selling):
    c, s = _valid(cost, selling)
    if c < 0 or s < 0:
        raise ValueError("Values cannot be negative.")
    difference = s - c
    percentage = 0 if c == 0 else difference / c * 100
    return _result(difference, percentage)

def tax_calculator(amount, percentage):
    a, r = _valid(amount, percentage)
    if a < 0 or r < 0:
        raise ValueError("Values cannot be negative.")
    tax = a * r / 100
    return _result(tax, a + tax)

def percentage_change(old, new):
    a, b = _valid(old, new)
    if a == 0:
        raise ValueError("Original value cannot be zero.")
    return _result((b - a) / abs(a) * 100)[0]
