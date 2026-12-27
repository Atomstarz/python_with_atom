"""Сколько лет исполнится в указанном году? Сравни print и return."""


def show_age(year_born, year_current):
    """Печатает разницу лет. Явного return здесь нет."""
    print(year_current - year_born)


def age(year_born, year_current):
    """Возвращает возраст, который исполнится в этом году."""
    return year_current - year_born


if __name__ == "__main__":
    result = show_age(2000, 2026)  # Выведет 26.
    print(result)                  # None

    years = age(2000, 2026)
    print(years)      # 26
    print(years + 1)  # 27
