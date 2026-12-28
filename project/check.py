"""Проверка правила прогулки. Запусти этот файл рядом с go.py."""

from go import can_walk


def check():
    # Градусы, дождь, можно ли гулять.
    cases = [
        (14, False, False),
        (15, False, True),
        (25, False, True),
        (14, True, False),
        (15, True, False),
        (25, True, False),
    ]

    passed = 0
    for temp, raining, expected in cases:
        result = can_walk(temp, raining)
        weather = "дождь" if raining else "сухо"
        if result is expected:
            passed += 1
            print(f"ОК   {temp} °C, {weather}")
        else:
            print(f"Упс  {temp} °C, {weather}. Жду {expected}, получил {result!r}.")

    print(f"Пройдено {passed} из {len(cases)} проверок.")
    return passed == len(cases)


if __name__ == "__main__":
    if not check():
        raise SystemExit(1)
