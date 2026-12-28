import math


def _valid(*values):
    try:
        if any(isinstance(v, bool) for v in values):
            raise ValueError
        numbers = tuple(float(v) for v in values)
    except (ValueError, TypeError, OverflowError):
        raise ValueError("All inputs must be valid numbers.")

    if not all(math.isfinite(v) for v in numbers):
        raise ValueError("All inputs must be finite numbers.")

    return numbers


def _finite(*values):
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Result exceeds supported range.")
    return values


def _positive_integer(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a positive integer.")

    try:
        number = float(value)
        if not math.isfinite(number) or not number.is_integer():
            raise ValueError
        result = int(number)
    except (ValueError, TypeError, OverflowError):
        raise ValueError(f"{label} must be a positive integer.")

    if result <= 0:
        raise ValueError(f"{label} must be a positive integer.")

    return result


def simple_interest(principal, rate, years):
    p, r, t = _valid(principal, rate, years)

    if p < 0 or r < 0 or t < 0:
        raise ValueError("Values cannot be negative.")

    interest = p * r * t / 100
    total = p + interest
    _finite(interest, total)

    return interest, total


def compound_interest(principal, rate, years, compounds=1):
    p, r, t = _valid(principal, rate, years)
    n = _positive_integer(compounds, "Compounds per year")

    if p < 0 or r < 0 or t < 0:
        raise ValueError("Values cannot be negative.")

    try:
        exponent = n * t
        _finite(exponent)
        base = 1 + r / (100 * n)
        factor = base ** exponent
        amount = p * factor
        interest = amount - p
    except (OverflowError, ZeroDivisionError):
        raise ValueError("Result exceeds supported range.")

    _finite(base, factor, amount, interest)
    return interest, amount


def loan_emi(principal, annual_rate, months):
    p, r = _valid(principal, annual_rate)
    n = _positive_integer(months, "Months")

    if p < 0 or r < 0:
        raise ValueError("Values cannot be negative.")

    monthly = r / 1200

    if monthly == 0:
        result = p / n
        _finite(result)
        return result

    try:
        factor = (1 + monthly) ** n
        result = p * monthly * factor / (factor - 1)
    except (OverflowError, ZeroDivisionError):
        raise ValueError("Result exceeds supported range.")

    _finite(factor, result)
    return result


def loan_repayment(principal, annual_rate, months):
    p, _ = _valid(principal, annual_rate)
    n = _positive_integer(months, "Months")

    emi = loan_emi(principal, annual_rate, n)
    total = emi * n
    interest = total - p

    _finite(total, interest)
    return emi, total, interest


def discount(price, percentage):
    p, d = _valid(price, percentage)

    if p < 0 or not 0 <= d <= 100:
        raise ValueError("Price must be non-negative and discount 0–100%.")

    saved = p * d / 100
    final = p - saved
    _finite(saved, final)

    return saved, final


def profit_loss(cost, selling):
    c, s = _valid(cost, selling)

    if c < 0 or s < 0:
        raise ValueError("Values cannot be negative.")

    difference = s - c
    percentage = 0 if c == 0 else difference / c * 100

    _finite(difference, percentage)
    return difference, percentage


def tax_calculator(amount, percentage):
    a, r = _valid(amount, percentage)

    if a < 0 or r < 0:
        raise ValueError("Values cannot be negative.")

    tax = a * r / 100
    total = a + tax
    _finite(tax, total)

    return tax, total


def percentage_change(old, new):
    a, b = _valid(old, new)

    if a == 0:
        raise ValueError("Original value cannot be zero.")

    result = (b - a) / abs(a) * 100
    _finite(result)

    return result


def run_financial_calculator():
    operations = {
        "1": ("Simple Interest", 3),
        "2": ("Compound Interest", 4),
        "3": ("Loan EMI", 3),
        "4": ("Loan Repayment", 3),
        "5": ("Discount", 2),
        "6": ("Profit and Loss", 2),
        "7": ("Tax Calculator", 2),
        "8": ("Percentage Change", 2),
    }

    print("\n=== FINANCIAL CALCULATOR ===")
    for key, (name, _) in operations.items():
        print(f"{key}. {name}")
    print("0. Return")

    choice = input("Choose: ").strip()

    if choice == "0":
        return

    if choice not in operations:
        print("Invalid choice.")
        return

    prompts = {
        "1": ["Principal: ", "Annual rate (%): ", "Years: "],
        "2": ["Principal: ", "Annual rate (%): ", "Years: ", "Compounds per year: "],
        "3": ["Loan amount: ", "Annual rate (%): ", "Months: "],
        "4": ["Loan amount: ", "Annual rate (%): ", "Months: "],
        "5": ["Original price: ", "Discount (%): "],
        "6": ["Cost price: ", "Selling price: "],
        "7": ["Amount: ", "Tax rate (%): "],
        "8": ["Old value: ", "New value: "],
    }

    try:
        values = [float(input(prompt)) for prompt in prompts[choice]]

        if choice == "1":
            interest, total = simple_interest(*values)
            print(f"Interest: {interest:.12g} | Total: {total:.12g}")

        elif choice == "2":
            interest, total = compound_interest(*values)
            print(f"Interest: {interest:.12g} | Total: {total:.12g}")

        elif choice == "3":
            print("Monthly EMI:", format(loan_emi(*values), ".12g"))

        elif choice == "4":
            emi, total, interest = loan_repayment(*values)
            print(f"EMI: {emi:.12g} | Total: {total:.12g} | Interest: {interest:.12g}")

        elif choice == "5":
            saved, final = discount(*values)
            print(f"Discount: {saved:.12g} | Final price: {final:.12g}")

        elif choice == "6":
            difference, percentage = profit_loss(*values)
            label = "Profit" if difference > 0 else "Loss" if difference < 0 else "Break-even"
            print(f"{label}: {abs(difference):.12g} | Change: {percentage:.12g}%")

        elif choice == "7":
            tax, total = tax_calculator(*values)
            print(f"Tax: {tax:.12g} | Total: {total:.12g}")

        else:
            print("Percentage change:", format(percentage_change(*values), ".12g") + "%")

    except (ValueError, OverflowError) as error:
        print("Error:", error)
