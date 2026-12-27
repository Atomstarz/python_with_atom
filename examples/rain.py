"""Дополнительное задание. Дождь отменяет прогулку даже в +25."""


def plan(temp, raining):
    if temp >= 15 and not raining:
        return "Идём гулять"
    return "Сидим дома"


if __name__ == "__main__":
    print(plan(25, True))   # Сидим дома
    print(plan(15, False))  # Идём гулять
    print(plan(14, False))  # Сидим дома
