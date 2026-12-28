import json
import math
from pathlib import Path


SETTINGS_FILE = Path(__file__).with_name("smart_settings.json")
DEFAULT_SETTINGS = {
    "decimal_places": 6,
    "scientific_notation": False,
}


def _finite(value):
    if isinstance(value, bool):
        raise ValueError("Enter a valid number.")

    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter a valid number.")

    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")

    return value


def _finite_result(value):
    return _finite(value)


def percentage_of(percent, number):
    percent = _finite(percent)
    number = _finite(number)
    return _finite_result(percent * number / 100)


def percentage_change(old, new):
    old, new = _finite(old), _finite(new)

    if old == 0:
        raise ValueError("Percentage change cannot use a starting value of zero.")

    return _finite_result((new - old) / abs(old) * 100)


def adjust_by_percentage(number, percent, increase=True):
    number, percent = _finite(number), _finite(percent)

    if not isinstance(increase, bool):
        raise ValueError("Increase must be true or false.")

    factor = 1 + percent / 100 if increase else 1 - percent / 100
    return _finite_result(number * factor)


def format_scientific(number, significant_digits=6):
    number = _finite(number)

    if (
        isinstance(significant_digits, bool)
        or not isinstance(significant_digits, int)
        or not 1 <= significant_digits <= 15
    ):
        raise ValueError("Significant digits must be between 1 and 15.")

    return f"{number:.{significant_digits - 1}e}"


def _validate_settings(settings):
    if not isinstance(settings, dict):
        raise ValueError("Invalid number format settings.")

    places = settings.get("decimal_places", 6)
    scientific = settings.get("scientific_notation", False)

    if type(places) is not int or not 0 <= places <= 15:
        raise ValueError("Decimal places must be between 0 and 15.")

    if type(scientific) is not bool:
        raise ValueError("Scientific notation setting must be true or false.")

    return places, scientific


def format_number(number, settings=None):
    number = _finite(number)

    if settings is None:
        settings = DEFAULT_SETTINGS.copy()

    places, scientific = _validate_settings(settings)

    if scientific:
        return format_scientific(number, max(1, places + 1))

    if places == 0:
        return f"{number:.0f}"

    return f"{number:.{places}f}".rstrip("0").rstrip(".")


def load_settings(path=SETTINGS_FILE):
    settings = DEFAULT_SETTINGS.copy()

    try:
        saved = json.loads(Path(path).read_text(encoding="utf-8"))

        if isinstance(saved, dict):
            places = saved.get("decimal_places", 6)
            scientific = saved.get("scientific_notation", False)

            if type(places) is int and 0 <= places <= 15:
                settings["decimal_places"] = places

            if type(scientific) is bool:
                settings["scientific_notation"] = scientific

    except (OSError, ValueError, TypeError):
        pass

    return settings


def save_settings(settings, path=SETTINGS_FILE):
    places, scientific = _validate_settings(settings)

    validated = {
        "decimal_places": places,
        "scientific_notation": scientific,
    }

    Path(path).write_text(
        json.dumps(validated, indent=2),
        encoding="utf-8",
    )


def run_smart_tools():
    settings = load_settings()

    while True:
        print("\n=== SMART TOOLS & SETTINGS ===")
        print("1. Percentage of a number")
        print("2. Percentage change")
        print("3. Increase/decrease by percentage")
        print("4. Scientific notation formatter")
        print("5. Set decimal precision")
        print("6. Toggle scientific notation display")
        print("7. View settings")
        print("0. Return")

        choice = input("Choose: ").strip()

        try:
            if choice == "0":
                return

            elif choice == "1":
                p = float(input("Percentage: "))
                n = float(input("Number: "))
                print("Result:", format_number(percentage_of(p, n), settings))

            elif choice == "2":
                old = float(input("Starting value: "))
                new = float(input("New value: "))
                print("Change:", format_number(percentage_change(old, new), settings), "%")

            elif choice == "3":
                n = float(input("Number: "))
                p = float(input("Percentage: "))
                direction = input("Increase or decrease (I/D): ").strip().lower()

                if direction not in ("i", "d"):
                    raise ValueError("Choose I or D.")

                result = adjust_by_percentage(n, p, direction == "i")
                print("Result:", format_number(result, settings))

            elif choice == "4":
                n = float(input("Number: "))
                digits = int(input("Significant digits (1-15): "))
                print("Result:", format_scientific(n, digits))

            elif choice == "5":
                places = int(input("Decimal places (0-15): "))

                if not 0 <= places <= 15:
                    raise ValueError("Choose between 0 and 15.")

                settings["decimal_places"] = places
                save_settings(settings)
                print("Precision saved.")

            elif choice == "6":
                settings["scientific_notation"] = not settings["scientific_notation"]
                save_settings(settings)
                print("Scientific notation:", settings["scientific_notation"])

            elif choice == "7":
                print("Settings:", settings)

            else:
                print("Invalid choice.")

        except (ValueError, OverflowError, OSError) as error:
            print("Error:", error)
