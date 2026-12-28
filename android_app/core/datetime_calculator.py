import calendar
from datetime import date, timedelta


def parse_date(value):
    try:
        if not isinstance(value, str):
            raise ValueError
        result = date.fromisoformat(value.strip())
        if result.isoformat() != value.strip():
            raise ValueError
        return result
    except (ValueError, TypeError):
        raise ValueError("Enter a valid date in YYYY-MM-DD format.")


def date_difference(first, second):
    return abs((parse_date(second) - parse_date(first)).days)


def _validate_days(days):
    if isinstance(days, bool):
        raise ValueError("Number of days must be an integer.")
    try:
        number = int(days)
        if isinstance(days, float) and not days.is_integer():
            raise ValueError
        if isinstance(days, str) and str(number) != days.strip():
            raise ValueError
        return number
    except (ValueError, TypeError, OverflowError):
        raise ValueError("Number of days must be an integer.")


def add_days(value, days):
    try:
        return parse_date(value) + timedelta(days=_validate_days(days))
    except OverflowError:
        raise ValueError("Date result is outside the supported range.")


def subtract_days(value, days):
    try:
        return parse_date(value) - timedelta(days=_validate_days(days))
    except OverflowError:
        raise ValueError("Date result is outside the supported range.")


def calculate_age(birth, on_date=None):
    born = parse_date(birth)
    today = parse_date(on_date) if on_date else date.today()

    if born > today:
        raise ValueError("Birth date cannot be in the future.")

    birthday_month = born.month
    birthday_day = born.day

    if born.month == 2 and born.day == 29 and not calendar.isleap(today.year):
        birthday_day = 28

    years = today.year - born.year

    if (today.month, today.day) < (birthday_month, birthday_day):
        years -= 1

    return years


def days_in_month(year, month):
    return calendar.monthrange(int(year), int(month))[1]


def days_in_year(year):
    return 366 if calendar.isleap(int(year)) else 365


def is_leap_year(year):
    return calendar.isleap(int(year))


def weekday(value):
    return parse_date(value).strftime("%A")


def run_datetime_calculator():
    options = [
        "Date Difference", "Add Days", "Subtract Days",
        "Age Calculator", "Days in Month", "Days in Year",
        "Leap-Year Checker", "Weekday Finder"
    ]

    print("\n=== DATE & TIME CALCULATOR ===")
    for i, item in enumerate(options, 1):
        print(f"{i}. {item}")
    print("0. Return")

    choice = input("Choose: ").strip()
    if choice == "0":
        return

    try:
        if choice == "1":
            a = input("First date (YYYY-MM-DD): ")
            b = input("Second date (YYYY-MM-DD): ")
            print("Difference:", date_difference(a, b), "days")
        elif choice in ("2", "3"):
            a = input("Date (YYYY-MM-DD): ")
            n = input("Number of days: ")
            result = add_days(a, n) if choice == "2" else subtract_days(a, n)
            print("Result:", result.isoformat())
        elif choice == "4":
            a = input("Birth date (YYYY-MM-DD): ")
            print("Age:", calculate_age(a), "years")
        elif choice == "5":
            y = int(input("Year: "))
            m = int(input("Month (1-12): "))
            print("Days:", days_in_month(y, m))
        elif choice == "6":
            print("Days:", days_in_year(int(input("Year: "))))
        elif choice == "7":
            print("Leap year:", "Yes" if is_leap_year(int(input("Year: "))) else "No")
        elif choice == "8":
            print("Weekday:", weekday(input("Date (YYYY-MM-DD): ")))
        else:
            print("Invalid choice.")
    except (ValueError, OverflowError) as error:
        print("Error:", error)
