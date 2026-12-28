import math
import statistics


def _validated_values(values):
    try:
        result = []
        for value in values:
            if isinstance(value, bool):
                raise ValueError("Boolean values are not allowed.")
            number = float(value)
            if not math.isfinite(number):
                raise ValueError("All values must be finite numbers.")
            result.append(number)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter valid finite numbers only.")
    if not result:
        raise ValueError("Enter at least one number.")
    return result


def _finite_result(result):
    if isinstance(result, list):
        if not all(math.isfinite(x) for x in result):
            raise ValueError("The result is outside the supported numeric range.")
    elif not math.isfinite(result):
        raise ValueError("The result is outside the supported numeric range.")
    return result


def parse_values(value):
    if not isinstance(value, str):
        raise ValueError("Enter numbers separated by commas.")

    parts = value.split(",")
    if not parts or any(not part.strip() for part in parts):
        raise ValueError("Empty entries are not allowed.")

    try:
        values = [float(part.strip()) for part in parts]
    except (ValueError, OverflowError):
        raise ValueError("Enter numbers separated by commas.")

    return _validated_values(values)


def count(values):
    return len(_validated_values(values))


def total(values):
    values = _validated_values(values)
    return _finite_result(sum(values))


def mean(values):
    values = _validated_values(values)
    return _finite_result(statistics.mean(values))


def median(values):
    values = _validated_values(values)
    return _finite_result(statistics.median(values))


def mode(values):
    values = _validated_values(values)
    return _finite_result(statistics.multimode(values))


def data_range(values):
    values = _validated_values(values)
    return _finite_result(max(values) - min(values))


def variance(values):
    values = _validated_values(values)
    if len(values) < 2:
        raise ValueError("At least two values are required.")
    return _finite_result(statistics.variance(values))


def standard_deviation(values):
    values = _validated_values(values)
    if len(values) < 2:
        raise ValueError("At least two values are required.")
    return _finite_result(statistics.stdev(values))


def run_statistics_calculator():
    options = [
        "Count", "Sum", "Mean", "Median",
        "Mode", "Range", "Sample Variance",
        "Sample Standard Deviation"
    ]

    print("\n=== STATISTICS CALCULATOR ===")
    for i, item in enumerate(options, 1):
        print(f"{i}. {item}")
    print("0. Return")

    choice = input("Choose: ").strip()
    if choice == "0":
        return
    if choice not in tuple(str(i) for i in range(1, 9)):
        print("Invalid choice.")
        return

    try:
        values = parse_values(
            input("Enter numbers separated by commas: ")
        )
        functions = {
            "1": count,
            "2": total,
            "3": mean,
            "4": median,
            "5": mode,
            "6": data_range,
            "7": variance,
            "8": standard_deviation
        }
        print("Result:", functions[choice](values))
    except (ValueError, OverflowError) as error:
        print("Error:", error)
