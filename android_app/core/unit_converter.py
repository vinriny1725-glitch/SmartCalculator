import math


UNITS = {
    "length": {
        "mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
        "in": 0.0254, "ft": 0.3048, "yd": 0.9144,
        "mi": 1609.344,
    },
    "weight": {
        "mg": 0.000001, "g": 0.001, "kg": 1, "tonne": 1000,
        "oz": 0.028349523125, "lb": 0.45359237,
    },
    "area": {
        "mm2": 0.000001, "cm2": 0.0001, "m2": 1,
        "km2": 1000000, "ha": 10000,
        "acre": 4046.8564224, "ft2": 0.09290304,
    },
    "volume": {
        "ml": 0.001, "l": 1, "m3": 1000,
        "tsp": 0.00492892159375, "tbsp": 0.01478676478125,
        "cup": 0.2365882365, "gal": 3.785411784,
    },
    "speed": {
        "m/s": 1, "km/h": 1 / 3.6, "mph": 0.44704,
        "ft/s": 0.3048, "knot": 0.5144444444,
    },
    "time": {
        "ms": 0.001, "s": 1, "min": 60, "h": 3600,
        "day": 86400, "week": 604800,
    },
    "data": {
        "bit": 0.125, "B": 1, "KB": 1000, "MB": 1000000,
        "GB": 1000000000, "TB": 1000000000000,
        "KiB": 1024, "MiB": 1048576,
        "GiB": 1073741824, "TiB": 1099511627776,
    },
    "pressure": {
        "Pa": 1, "kPa": 1000, "MPa": 1000000,
        "bar": 100000, "atm": 101325,
        "psi": 6894.757293168,
    },
    "energy": {
        "J": 1, "kJ": 1000, "MJ": 1000000,
        "Wh": 3600, "kWh": 3600000,
        "cal": 4.184, "kcal": 4184,
    },
    "power": {
        "W": 1, "kW": 1000, "MW": 1000000,
        "hp": 745.699871582,
    },
    "angle": {
        "radian": 1, "degree": math.pi / 180,
        "revolution": 2 * math.pi,
    },
}


CATEGORIES = [
    "length", "weight", "temperature", "area", "volume",
    "speed", "time", "data", "pressure", "energy",
    "power", "angle",
]


def convert(value, category, from_unit, to_unit):
    if isinstance(value, bool):
        raise ValueError("Please enter a valid number.")

    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Please enter a valid number.")

    if not math.isfinite(value):
        raise ValueError("Please enter a finite number.")

    if not isinstance(category, str):
        raise ValueError("Unknown conversion category.")

    category = category.strip().casefold()

    if category == "temperature":
        if not isinstance(from_unit, str) or not isinstance(to_unit, str):
            raise ValueError("Temperature units: C, F, K.")

        a = from_unit.strip().casefold()
        b = to_unit.strip().casefold()

        if a not in ("c", "f", "k") or b not in ("c", "f", "k"):
            raise ValueError("Temperature units: C, F, K.")

        if a == "c":
            kelvin = value + 273.15
        elif a == "f":
            kelvin = (value - 32) * 5 / 9 + 273.15
        else:
            kelvin = value

        if kelvin < -1e-10:
            raise ValueError("Temperature cannot be below absolute zero.")

        if abs(kelvin) < 1e-10:
            kelvin = 0.0

        celsius = kelvin - 273.15

        if b == "c":
            result = celsius
        elif b == "f":
            result = celsius * 9 / 5 + 32
        else:
            result = kelvin

    else:
        if category not in UNITS:
            raise ValueError("Unknown conversion category.")

        if not isinstance(from_unit, str) or not isinstance(to_unit, str):
            raise ValueError("Unknown unit. Check the unit list.")

        units = UNITS[category]
        from_unit = from_unit.strip()
        to_unit = to_unit.strip()

        if from_unit not in units or to_unit not in units:
            raise ValueError("Unknown unit. Check the unit list.")

        result = value * units[from_unit] / units[to_unit]

    if not math.isfinite(result):
        raise ValueError("Conversion result is outside the supported range.")

    return result


def run_unit_converter():
    print("\n=== UNIT CONVERTER ===")

    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category.title()}")

    print("0. Return to calculator")

    choice = input("Choose category: ").strip()

    if choice == "0":
        return

    if not choice.isdigit() or not 1 <= int(choice) <= len(CATEGORIES):
        print("Invalid category.")
        return

    category = CATEGORIES[int(choice) - 1]

    if category == "temperature":
        print("Units: C, F, K")
    else:
        print("Available units:", ", ".join(UNITS[category]))

    from_unit = input("From unit: ").strip()
    to_unit = input("To unit: ").strip()
    raw = input("Enter value: ").strip()

    try:
        result = convert(raw, category, from_unit, to_unit)
        print("Conversion:", format(result, ".12g"), to_unit)
    except (ValueError, OverflowError) as error:
        print("Error:", error)
