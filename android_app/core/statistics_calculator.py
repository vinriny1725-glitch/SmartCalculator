import math
import statistics

def _values(values):
    try:
        result = list(values)
    except TypeError:
        raise ValueError("Enter a collection of numbers.")
    if not result:
        raise ValueError("Enter at least one number.")
    if any(isinstance(v, bool) for v in result):
        raise ValueError("Boolean values are not valid numbers.")
    try:
        result = [float(v) for v in result]
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Enter valid numbers.")
    if not all(math.isfinite(v) for v in result):
        raise ValueError("All values must be finite numbers.")
    return result

def _safe(value):
    if isinstance(value, (int, float)) and not math.isfinite(value):
        raise ValueError("Result exceeds supported range.")
    return value

def parse_values(value):
    if not isinstance(value, str):
        raise ValueError("Enter numbers separated by commas.")
    try:
        parts = value.split(",")
        if not parts or any(not part.strip() for part in parts):
            raise ValueError
        values = [float(part.strip()) for part in parts]
    except (ValueError, OverflowError):
        raise ValueError("Enter valid numbers separated by commas.")
    return _values(values)

def count(values):
    return len(_values(values))

def total(values):
    try:
        return _safe(math.fsum(_values(values)))
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def mean(values):
    try:
        return _safe(statistics.mean(_values(values)))
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def median(values):
    return _safe(statistics.median(_values(values)))

def mode(values):
    return statistics.multimode(_values(values))

def data_range(values):
    items = _values(values)
    return _safe(max(items) - min(items))

def variance(values):
    items = _values(values)
    if len(items) < 2:
        raise ValueError("At least two values are required.")
    try:
        return _safe(statistics.variance(items))
    except OverflowError:
        raise ValueError("Result exceeds supported range.")

def standard_deviation(values):
    items = _values(values)
    if len(items) < 2:
        raise ValueError("At least two values are required.")
    try:
        return _safe(statistics.stdev(items))
    except OverflowError:
        raise ValueError("Result exceeds supported range.")
