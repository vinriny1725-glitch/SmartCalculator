import calendar
from datetime import date, timedelta

def parse_date(value):
    if not isinstance(value, str):
        raise ValueError("Enter a valid date in YYYY-MM-DD format.")
    try:
        result = date.fromisoformat(value.strip())
        if result.isoformat() != value.strip():
            raise ValueError
        return result
    except (ValueError, TypeError):
        raise ValueError("Enter a valid date in YYYY-MM-DD format.")

def _whole(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a whole number.")
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{label} must be a whole number.")
    if not number.is_integer():
        raise ValueError(f"{label} must be a whole number.")
    return int(number)

def date_difference(first, second):
    return abs((parse_date(second) - parse_date(first)).days)

def add_days(value, days):
    try:
        return parse_date(value) + timedelta(days=_whole(days, "Days"))
    except OverflowError:
        raise ValueError("Date is outside the supported calendar range.")

def subtract_days(value, days):
    try:
        return parse_date(value) - timedelta(days=_whole(days, "Days"))
    except OverflowError:
        raise ValueError("Date is outside the supported calendar range.")

def calculate_age(birth, on_date=None):
    born = parse_date(birth)
    today = parse_date(on_date) if on_date is not None else date.today()
    if born > today:
        raise ValueError("Birth date cannot be in the future.")
    years = today.year - born.year
    # A February 29 birthday is treated as February 28 in non-leap years.
    anniversary_day = born.day
    if born.month == 2 and born.day == 29 and not calendar.isleap(today.year):
        anniversary_day = 28
    if (today.month, today.day) < (born.month, anniversary_day):
        years -= 1
    return years

def days_in_month(year, month):
    y = _whole(year, "Year")
    m = _whole(month, "Month")
    if not 1 <= y <= 9999 or not 1 <= m <= 12:
        raise ValueError("Enter a valid year and month.")
    return calendar.monthrange(y, m)[1]

def days_in_year(year):
    y = _whole(year, "Year")
    if not 1 <= y <= 9999:
        raise ValueError("Year must be between 1 and 9999.")
    return 366 if calendar.isleap(y) else 365

def is_leap_year(year):
    y = _whole(year, "Year")
    if not 1 <= y <= 9999:
        raise ValueError("Year must be between 1 and 9999.")
    return calendar.isleap(y)

def weekday(value):
    return parse_date(value).strftime("%A")
