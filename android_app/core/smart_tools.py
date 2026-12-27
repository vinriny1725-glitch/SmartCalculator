import json
import math
from pathlib import Path

SETTINGS_FILE = Path(__file__).with_name("smart_settings.json")
DEFAULT_SETTINGS = {"decimal_places": 6, "scientific_notation": False}

def _finite(value):
    if isinstance(value, bool):
        raise ValueError("Enter a finite number.")
    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter a finite number.")
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    return value

def _result(value):
    if not math.isfinite(value):
        raise ValueError("Result exceeds supported range.")
    return value

def percentage_of(percent, number):
    try:
        return _result(_finite(percent) * _finite(number) / 100)
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def percentage_change(old, new):
    old, new = _finite(old), _finite(new)
    if old == 0:
        raise ValueError("Percentage change cannot use a starting value of zero.")
    try:
        return _result((new - old) / abs(old) * 100)
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def adjust_by_percentage(number, percent, increase=True):
    if type(increase) is not bool:
        raise ValueError("Increase must be true or false.")
    number, percent = _finite(number), _finite(percent)
    try:
        factor = 1 + percent / 100 if increase else 1 - percent / 100
        return _result(number * factor)
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def format_scientific(number, significant_digits=6):
    number = _finite(number)
    if type(significant_digits) is not int or not 1 <= significant_digits <= 15:
        raise ValueError("Significant digits must be between 1 and 15.")
    return f"{number:.{significant_digits-1}e}"

def format_number(number, settings=None):
    number = _finite(number)
    settings = DEFAULT_SETTINGS.copy() if settings is None else settings
    if not isinstance(settings, dict):
        raise ValueError("Invalid number-format settings.")
    places = settings.get("decimal_places", 6)
    scientific = settings.get("scientific_notation", False)
    if type(places) is not int or not 0 <= places <= 15:
        raise ValueError("Decimal places must be between 0 and 15.")
    if type(scientific) is not bool:
        raise ValueError("Scientific notation setting must be true or false.")
    if scientific:
        return format_scientific(number, max(1, places + 1))
    return f"{number:.{places}f}".rstrip("0").rstrip(".") if places else f"{number:.0f}"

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
    if not isinstance(settings, dict):
        raise ValueError("Settings must be a dictionary.")
    places = settings.get("decimal_places")
    scientific = settings.get("scientific_notation")
    if type(places) is not int or not 0 <= places <= 15:
        raise ValueError("Decimal places must be between 0 and 15.")
    if type(scientific) is not bool:
        raise ValueError("Scientific notation setting must be true or false.")
    Path(path).write_text(json.dumps({
        "decimal_places": places,
        "scientific_notation": scientific
    }, indent=2), encoding="utf-8")
