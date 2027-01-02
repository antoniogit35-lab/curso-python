def is_year_leap(year):
    if year % 4 != 0:
        return False
    elif year % 100 != 0:
        return True
    elif year % 400 != 0:
        return False
    else:
        return True


def days_in_month(year, month):
    if year < 1 or month < 1 or month > 12:
        return None

    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if month == 2 and is_year_leap(year):
        return 29

    return month_days[month - 1]


def day_of_year(year, month, day):
    month_length = days_in_month(year, month)

    if month_length == None:
        return None

    if day < 1 or day > month_length:
        return None

    total_days = day

    for previous_month in range(1, month):
        total_days = total_days + days_in_month(year, previous_month)

    return total_days


# Pruebas: el comentario indica el resultado esperado.
print(day_of_year(2000, 12, 31))  # 366
print(day_of_year(2023, 12, 31))  # 365
print(day_of_year(2024, 1, 1))    # 1
print(day_of_year(2024, 3, 1))    # 61
print(day_of_year(2023, 3, 1))    # 60
print(day_of_year(2024, 2, 29))   # 60
print(day_of_year(2023, 2, 29))   # None
print(day_of_year(2024, 4, 31))   # None
print(day_of_year(2024, 13, 1))   # None
print(day_of_year(2024, 1, 0))    # None
print(day_of_year(0, 1, 1))       # None