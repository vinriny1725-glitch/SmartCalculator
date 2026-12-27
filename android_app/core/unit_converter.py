import math

UNITS = {
    "length": {"mm": .001, "cm": .01, "m": 1, "km": 1000,
               "in": .0254, "ft": .3048, "yd": .9144, "mi": 1609.344},
    "weight": {"mg": .000001, "g": .001, "kg": 1, "tonne": 1000,
               "oz": .028349523125, "lb": .45359237},
    "area": {"mm2": .000001, "cm2": .0001, "m2": 1,
             "km2": 1000000, "ha": 10000, "acre": 4046.8564224,
             "ft2": .09290304},
    "volume": {"ml": .001, "l": 1, "m3": 1000,
               "tsp": .00492892159375, "tbsp": .01478676478125,
               "cup": .2365882365, "gal": 3.785411784},
    "speed": {"m/s": 1, "km/h": 1/3.6, "mph": .44704,
              "ft/s": .3048, "knot": .5144444444},
    "time": {"ms": .001, "s": 1, "min": 60, "h": 3600,
             "day": 86400, "week": 604800},
    "data": {"bit": .125, "B": 1, "KB": 1000, "MB": 1000000,
             "GB": 1000000000, "TB": 1000000000000,
             "KiB": 1024, "MiB": 1048576, "GiB": 1073741824,
             "TiB": 1099511627776},
    "pressure": {"Pa": 1, "kPa": 1000, "MPa": 1000000,
                 "bar": 100000, "mbar": 100,
                 "atm": 101325, "psi": 6894.757293168,
                 "mmHg": 133.322387415},
    "energy": {"J": 1, "kJ": 1000, "cal": 4.184,
               "kcal": 4184, "Wh": 3600,
               "kWh": 3600000, "eV": 1.602176634e-19},
    "power": {"W": 1, "kW": 1000, "MW": 1000000,
              "hp": 745.6998715822702},
    "angle": {"degree": 0.017453292519943295,
              "radian": 1,
              "gradian": 0.015707963267948967,
              "arcminute": 0.0002908882086657216,
              "arcsecond": 0.00000484813681109536,
              "turn": 6.283185307179586}
}

CATEGORIES = ["length", "weight", "temperature", "area",
              "volume", "speed", "time", "data",
              "pressure", "energy", "power", "angle"]

def convert(value, category, from_unit, to_unit):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("Please enter a finite number.")

    category = category.strip().casefold()
    if category == "temperature":
        a, b = from_unit.casefold(), to_unit.casefold()
        if a not in ("c", "f", "k") or b not in ("c", "f", "k"):
            raise ValueError("Temperature units: C, F, K.")
        c = {"c": value, "f": (value - 32) * 5/9,
             "k": value - 273.15}[a]
        if c < -273.15 - 1e-10:
            raise ValueError("Temperature cannot be below absolute zero.")
        result = {"c": c, "f": c * 9/5 + 32, "k": c + 273.15}[b]
    else:
        if category not in UNITS:
            raise ValueError("Unknown conversion category.")
        units = UNITS[category]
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
        result = convert(float(raw), category, from_unit, to_unit)
        print("Conversion:", format(result, ".12g"), to_unit)
    except (ValueError, OverflowError) as error:
        print("Error:", error)
