"""Простой учебный тест. Проверяем один вызов за раз и показываем первый сбой."""

import sys
import traceback
from copy import deepcopy
from pathlib import Path

# Для каждой функции задаём пары (аргументы, ожидаемое значение).
TASKS = [
    (
        "slices", "Кот уже с вилкой",
        "11 кусков на четверых. Каждому по 2, ещё 3 остаются. Дробные куски не подойдут.",
        [((11, 4), 2), ((12, 4), 3), ((1, 3), 0), ((0, 1), 0)],
    ),
    (
        "leftovers", "Доля кота",
        "Попробуй оператор %, он вернёт остаток от деления.",
        [((11, 4), 3), ((12, 4), 0), ((1, 3), 1)],
    ),
    (
        "clock", "Реклама длиной в жизнь",
        "В минуте 60 секунд. divmod даёт сразу два результата.",
        [((125,), (2, 5)), ((60,), (1, 0)), ((7,), (0, 7)), ((0,), (0, 0))],
    ),
    (
        "nickname", "Кто включил Caps Lock?",
        "Примени strip(), затем lower(). Пустая строка ложна.",
        [(("  АТОМ  ",), "атом"), (("  ",), "гость"), (("Мой Кот",), "мой кот"), (("",), "гость")],
    ),
    (
        "walk", "Кеды или диван",
        "Для двух обязательных условий нужны and и not. Проверь ровно 15.",
        [((25, False), True), ((25, True), False), ((15, False), True), ((14, False), False), ((15, True), False)],
    ),
    (
        "week", "Прогноз без тоски",
        "Начни с пустого списка. Для каждой подходящей температуры вызови append().",
        [(([12, 15, 25],), [15, 25]), (([],), []), (([17, 15, 17, -3],), [17, 15, 17])],
    ),
    (
        "scores", "Кто доел пиццу?",
        "Словарь может вернуть 0 по неизвестному ключу через get(name, 0).",
        [((["я", "кот", "кот"],), {"я": 1, "кот": 2}), (([],), {}), ((["А", "Б", "А"],), {"А": 2, "Б": 1})],
    ),
    (
        "parse_temp", "Жара — это сколько?",
        "Передай текст в int(). Перехвати только ValueError.",
        [((" -5 ",), -5), (("+15",), 15), (("жара",), None), (("",), None), (("2.5",), None), (("0",), 0)],
    ),
    (
        "screenshots", "Мемы без мусора",
        "Из fnmatch импортируй fnmatchcase. Для одной цифры подойдёт [0-9].",
        [((["cat_7.png", "cat_11.png", "Cat_1.png"],), ["cat_7.png"]), ((["cat_0.png", "cat_a.png", "cat_1.PNG", "cat_9.png"],), ["cat_0.png", "cat_9.png"]), (([],), [])],
    ),
    (
        "version", "Кот сел на клавиатуру",
        "Функция ip_address из ipaddress проверяет строку. У объекта есть поле version.",
        [(("192.0.2.7",), 4), (("2001:db8::1",), 6), (("300.0.0.1",), None), (("кот",), None), (("",), None)],
    ),
]


def same(actual, expected):
    # В Python 1 == True и 2.0 == 2, а нам важен и тип ответа.
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(
            same(a, b) for a, b in zip(actual, expected)
        )
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(
            same(actual[k], val) for k, val in expected.items()
        )
    return actual == expected


def explain(error):
    hints = {
        SyntaxError: "Проверь скобки, кавычки и двоеточие.",
        IndentationError: "Проверь отступы. Один уровень — четыре пробела.",
        NameError: "Проверь написание имени и где оно появилось впервые.",
        TypeError: "Сверь типы значений и число аргументов.",
        ValueError: "Такое значение не подходит. Подумай, что делать при ошибке.",
        IndexError: "Проверь длину списка. Первый индекс — ноль.",
        KeyError: "Такого ключа пока нет. Пригодится метод get().",
        ZeroDivisionError: "Проверь, откуда взялся ноль в делителе.",
    }
    frames = traceback.extract_tb(error.__traceback__)
    lines = [f.lineno for f in frames if Path(f.filename).name == "my_code.py"]
    line = getattr(error, "lineno", None) or (lines[-1] if lines else "?")
    print(f"practice/my_code.py, строка {line}. {type(error).__name__} — {error}")
    print(hints.get(type(error), "Посмотри на последнюю изменённую строку."))


def test(module, index):
    name, title, hint, cases = TASKS[index]
    print(f"\n{index + 1}. {title}")
    fn = getattr(module, name, None)
    if not callable(fn):
        print(f"Верни определение функции {name} в practice/my_code.py.")
        return False
    for args, expected in cases:
        call = name + "(" + ", ".join(map(repr, args)) + ")"
        try:
            actual = fn(*deepcopy(args))
        except Exception as error:
            print(call)
            explain(error)
            print(hint)
            return False
        if not same(actual, expected):
            print(f"{call} → жду {expected!r}, получил {actual!r}.")
            if actual == expected and type(actual) is not type(expected):
                print(f"Нужен тип {type(expected).__name__}, получился {type(actual).__name__}.")
            if actual is None and expected is not None:
                print("Функция ничего не вернула. Проверь return.")
            print("Попробуй ещё раз.", hint)
            return False
    print(f"Готово! Пройдено проверок — {len(cases)}.")
    return True


def main():
    if len(sys.argv) > 1:
        number = int(sys.argv[1])
        if not 1 <= number <= len(TASKS):
            print(f"Выбери задачу от 1 до {len(TASKS)}.")
            return 2
        indexes = [number - 1]
    else:
        indexes = range(len(TASKS))
    try:
        import my_code
    except Exception as error:
        explain(error)
        return 1
    for i in indexes:
        if not test(my_code, i):
            print(f"Исправь {TASKS[i][0]} и повтори запуск.")
            return 1
    if len(indexes) == len(TASKS):
        print("\nВсё пройдено! Открывай project/go.py. Кот уже в кедах.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
