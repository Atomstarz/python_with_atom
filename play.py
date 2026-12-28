"""Тренажёр. Запусти python3 play.py или python3 play.py check."""

import argparse
import os
import subprocess
import sys
from pathlib import Path

from practice.questions import ROUNDS

HERE = Path(__file__).resolve().parent
RUN = "py play.py" if os.name == "nt" else "python3 play.py"


def color(text, code=95):
    legacy_windows = os.name == "nt" and "WT_SESSION" not in os.environ
    if not sys.stdout.isatty() or "NO_COLOR" in os.environ or legacy_windows:
        return text
    return f"\033[1;{code}m{text}\033[0m"


def ask(question):
    title, code, options, correct, hint, why = question
    print(title)
    print(color(code, 96))
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")
    while True:
        reply = input("Твой выбор [1/2/3, ? — подсказка, q — выход] ").strip().lower()
        if reply in {"q", "й", "выход"}:
            return None
        if reply == "?":
            print(hint)
        elif reply in {"1", "2", "3"}:
            break
        else:
            print("Введи номер варианта, например 2.")
    right = int(reply) == correct
    if right:
        print(color("Точно!", 92), why)
    else:
        print(color(f"Получится {options[correct - 1]}.", 93), why)
    return right


def quiz(start):
    for number in range(start, len(ROUNDS) + 1):
        title, questions = ROUNDS[number - 1]
        print(color(f"\nРаунд {number}. {title}"))
        score = 0
        for i, question in enumerate(questions, start=1):
            print(color(f"\n[{i}/{len(questions)}]"))
            result = ask(question)
            if result is None:
                print(f"Чтобы повторить раунд, запусти {RUN} {number}.")
                return
            score += result
        print(color(f"\nУгадано {score} из {len(questions)}."))
        if number == len(ROUNDS):
            break
        reply = input("Enter — ещё раунд, q — хватит на сегодня. ").strip()
        if reply:
            print(f"В следующий раз запусти {RUN} {number + 1}.")
            return
    print("Твой ход. Открой practice/my_code.py и попробуй первую задачу.")
    print(f"Проверить своё решение можно командой {RUN} check 1")


def check(number):
    # Отдельный процесс позволяет остановить случайный бесконечный цикл.
    command = [sys.executable, "-B", str(HERE / "practice" / "checks.py")]
    if number is not None:
        command.append(str(number))
    try:
        return subprocess.run(command, timeout=6, cwd=HERE).returncode
    except subprocess.TimeoutExpired:
        print("Прошло 6 секунд. Проверь условие цикла и убери input() из решения.")
        return 1


def main():
    parser = argparse.ArgumentParser(description="Угадай вывод кода или проверь свои функции.")
    parser.add_argument("mode", nargs="?", default="1", choices=["1", "2", "3", "4", "check"],
                        help="номер раунда или check для проверки practice/my_code.py")
    parser.add_argument("task", nargs="?", type=int, help="номер задачи после check")
    args = parser.parse_args()
    if args.mode == "check":
        return check(args.task)
    if args.task is not None:
        parser.error("Номер задачи можно указать только после check.")
    quiz(int(args.mode))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EOFError, KeyboardInterrupt):
        print("\nДо следующего раунда!")
