[← На главную](../README.md) · [Функции без импорта](../builtins/README.md) · [Практика](../practice/README.md)

# А это точно уже установлено?

Да. Здесь только модули из стандартной библиотеки Python. Выбирай задачу. Каждый пример запускается отдельно. Файлы с примерами назови, например, `try_it.py`. Если назвать свой файл `random.py`, он может закрыть настоящий модуль с тем же именем.

## Выбрать место без сорока сообщений в чате

```python
import random

places = ["парк", "кафе", "скейт-парк"]
print(random.choice(places))
print(random.sample(places, 2))
```

`import random` подключает модуль. `choice` возвращает один элемент непустой последовательности. `sample` выбирает несколько позиций без повторения. Решил взять четыре позиции из трёх? Получишь `ValueError`.

## Найти кошачьи мемы по имени файла

Есть папка, где рядом лежат пять мемов и диплом. Пока потренируемся на списке имён. Модуль `fnmatch` сам на диск не заглядывает.

```python
from fnmatch import fnmatchcase

files = ["cat_1.png", "cat_11.png", "cat_a.png", "Cat_2.PNG", "доклад.pdf"]
for name in files:
    if fnmatchcase(name, "cat_[0-9].png"):
        print(name)  # cat_1.png
```

`from ... import ...` даёт конкретное имя, поэтому функцию можно вызвать без приставки модуля. `fnmatchcase` строго учитывает регистр. Обычная `fnmatch` учитывает правила системы, поэтому результаты на Windows и Linux могут различаться.

| Маска | Что пропустит |
| :--- | :--- |
| `*.png` | Любое начало, включая пустое, и точное окончание `.png`. |
| `cat_?.png` | Ровно один символ на месте вопроса, в том числе букву. |
| `cat_[0-9].png` | Ровно одну цифру от 0 до 9. |
| `cat_[!0-9].png` | Ровно один символ вне указанного диапазона. |

**Твой ход.** Замени `[0-9]` на `?`. Какое ещё имя появится?

<details>
<summary>Показать второго кота</summary>

`cat_a.png`. Буква подходит под `?`. В имени `cat_11.png` после подчёркивания целых два символа.

</details>

## Узнать версию IP-адреса

Строка `192.0.2.7` выглядит как адрес. А `300.0.0.1`? Разделителей столько же. Доверим разбор модулю `ipaddress`. Он работает с текстом и числами на твоём компьютере, без подключения к адресам.

```python
from ipaddress import ip_address

for text in ["192.0.2.7", "2001:db8::1", "300.0.0.1"]:
    try:
        addr = ip_address(text)
    except ValueError:
        print("Опечатка в адресе")
    else:
        print(f"IPv{addr.version}")
```

```text
IPv4
IPv6
Опечатка в адресе
```

У IPv4 четыре числа от 0 до 255. В третьем примере мешает 300. Для IPv6 используются шестнадцатеричные группы. Запись `::` позволяет сократить подряд идущие нулевые группы.

```python
from ipaddress import ip_address, ip_network

net = ip_network("192.0.2.0/24")
print(net.num_addresses)              # 256
print(ip_address("192.0.2.7") in net) # True
print(ip_address("198.51.100.1") in net) # False
```

В IPv4 всего 32 бита. Здесь `/24` фиксирует 24 бита префикса, остаётся 8. Получается `2 ** 8` адресов. Это размер всего диапазона. В примерах используются адреса для документации.

## Вычислить, кто портит статистику

```python
from statistics import mean, median
from collections import Counter

minutes = [5, 5, 6, 8, 96]
print(mean(minutes))                 # 24
print(median(minutes))               # 6
print(Counter(minutes).most_common(1))  # [(5, 2)]
```

Пятеро обещали прийти «через пять минут». Один пришёл через полтора часа и сдвинул среднее до 24. Медиана берёт середину упорядоченных значений, для чётного количества — среднее двух центральных. `Counter` посчитал, что пятёрка встретилась два раза.

## Проверить сдачу до копейки

```python
import math
from decimal import Decimal, ROUND_HALF_UP

print(0.1 + 0.2 == 0.3)                 # False
print(math.isclose(0.1 + 0.2, 0.3))      # True
price = Decimal("99.90")
sale = price * Decimal("0.85")
print(sale.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))  # 84.92
```

Многие десятичные дроби имеют лишь приближённую двоичную запись. `math.isclose` проверяет близость с допуском. Для десятичной цены передай в `Decimal` строку. В этом примере мы договорились половину копейки округлять от нуля.

```python
import math

print(math.ceil(11 / 4))   # 3 коробки, если в каждой до четырёх кусков
print(math.floor(-2.3))    # -3
print(math.isqrt(26))      # 5, целая часть квадратного корня
print(math.gcd(12, 18))    # 6, наибольший общий делитель
```

## Собрать сохранение для игры

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

player = {"ник": "Атом", "очки": 42}
with TemporaryDirectory() as folder:
    save = Path(folder) / "game.json"
    text = json.dumps(player, ensure_ascii=False, indent=2)
    save.write_text(text, encoding="utf-8")
    restored = json.loads(save.read_text(encoding="utf-8"))
    print(restored["ник"], restored["очки"])  # Атом 42
```

`Path` строит путь. Знак `/` здесь соединяет части пути. `dumps` превращает словарь в текст JSON, `loads` читает текст обратно. Временная папка автоматически исчезает после `with`. Так можно тренироваться, не затрагивая свои сохранения.

## Понять, когда доставят пиццу

```python
from datetime import datetime, timedelta

ordered = datetime(2026, 12, 31, 23, 50)
arrives = ordered + timedelta(minutes=25)
print(arrives.strftime("%d.%m.%Y %H:%M"))  # 01.01.2027 00:15
```

`datetime` хранит дату и время, `timedelta` — длительность. Переход на следующий год Python посчитал сам. В шаблоне `%m` значит месяц, а `%M` — минуты.

## Составить пары на турнир

```python
from itertools import combinations

for a, b in combinations(["я", "кот", "брат"], 2):
    print(a, "против", b)
```

Каждая пара встретится один раз. Обратный матч с теми же двумя игроками не добавится.

## Вытащить номера заказов из чата

```python
import re

line = "Стол 2. Заказы #17 и #203 готовы."
print(re.findall(r"#([0-9]+)", line))  # ['17', '203']
```

Шаблон ищет решётку и одну или несколько цифр. Скобки оставляют в результате только цифры. Номер стола не попал в выдачу, потому что перед ним нет решётки.

**[Попробовать задания 9 и 10 →](../practice/README.md)** · [Каталог стандартной библиотеки](https://docs.python.org/3/library/) · [fnmatch](https://docs.python.org/3/library/fnmatch.html) · [ipaddress](https://docs.python.org/3/library/ipaddress.html)
