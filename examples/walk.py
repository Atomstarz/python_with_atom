"""Решаем, идти ли гулять. Температуру вводи целым числом."""


def plan(temp):
    if temp >= 15:
        return "Идём гулять"
    return "Сидим дома"


def main():
    try:
        temp = int(input("Сколько градусов? "))
    except ValueError:
        print("Введи целое число, например 15.")
    else:
        print(plan(temp))


if __name__ == "__main__":
    main()
