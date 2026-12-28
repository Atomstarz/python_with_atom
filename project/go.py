"""Узнаём погоду и выбираем, куда идти."""

import random

PLACES = ["парк", "скейт-парк", "кафе"]


def can_walk(temp, raining):
    """Можно гулять в сухую погоду при +15 и теплее."""
    return temp >= 15 and not raining


def ask_temp():
    while True:
        try:
            return int(input("Сколько градусов? "))
        except ValueError:
            print("Введи целое число, например 15.")


def ask_rain():
    while True:
        answer = input("Идёт дождь? (да/нет) ").strip().lower()
        if answer in ("да", "нет"):
            return answer == "да"
        print("Напиши «да» или «нет».")


def main():
    temp = ask_temp()
    raining = ask_rain()

    if not can_walk(temp, raining):
        print("Сидим дома. Кот доволен.")
    elif PLACES:
        print(f"Идём гулять! Сегодня наш выбор — {random.choice(PLACES)}.")
    else:
        print("Идём гулять! Добавь места в список PLACES.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nЛадно, решим позже.")
