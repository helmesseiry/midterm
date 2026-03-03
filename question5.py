def days_since_birthday(birthday):
    """
    Takes birthday in format DD-MM-YYYY
    Returns number of days excluding birth year and current year
    using 365.25 days per year
    """

    parts = birthday.split("-")

    day = int(parts[0])
    month = int(parts[1])
    birth_year = int(parts[2])

    current_year = 2026

    # ---- VALIDATIONS ----

    if month < 1 or month > 12: #only 12 months in year
        return None

    if day < 1 or day > 31: #only 31 days in months
        return None

    if birth_year <= 1800 or birth_year >= current_year: #impossible to be born before 1800 or after 2026
        return None

    # ---- CALCULATION ----

    full_years = current_year - birth_year - 1
    total_days = full_years * 365.25 # 365.25 to account for leap years

    return int(total_days)