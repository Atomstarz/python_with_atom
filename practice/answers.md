[← К заданиям](README.md) · [На главную](../README.md)

# Если залип

Открой только нужный ответ. Попробуй объяснить каждую строчку вслух, закрой подсказку и набери решение сам. Готовые функции вставляй вместо одноимённых в [my_code.py](my_code.py).

<details>
<summary><b>1. Кот уже с вилкой</b></summary>

Раздай целые куски поровну. Верни число кусков на одного. Число друзей больше нуля.

```python
def slices(pieces, friends):
    return pieces // friends
```

Оператор `//` даёт число полных порций. Даже при делении нацело `/` вернул бы `float`.

</details>

<details>
<summary><b>2. Доля кота</b></summary>

Коту достанется остаток. Верни, сколько целых кусков осталось. Число друзей больше нуля.

```python
def leftovers(pieces, friends):
    return pieces % friends
```

Из 11 вычитаем 8 розданных кусков. Для такой задачи уже есть `%`.

</details>

<details>
<summary><b>3. Реклама длиной в жизнь</b></summary>

Верни пару из целых минут и оставшихся секунд. Число секунд неотрицательное.

```python
def clock(seconds):
    return divmod(seconds, 60)
```

Пара `(2, 5)` — кортеж. В нём сначала частное от деления на 60 вниз, затем остаток.

</details>

<details>
<summary><b>4. Кто включил Caps Lock?</b></summary>

Убери пробелы по краям, переведи в нижний регистр. Если ничего не осталось, верни строку «гость».

```python
def nickname(text):
    name = text.strip().lower()
    return name or "гость"
```

`or` отдаёт первое истинное значение, а если его нет — последнее. Пробел между словами остаётся.

</details>

<details>
<summary><b>5. Кеды или диван</b></summary>

Верни True, если хотя бы +15 и нет дождя. В остальных случаях верни False.

```python
def walk(temp, raining):
    return temp >= 15 and not raining
```

Выражение уже даёт логический результат. Дополнительный `if` здесь необязателен.

</details>

<details>
<summary><b>6. Прогноз без тоски</b></summary>

Верни новый список температур от 15 включительно в исходном порядке. Сохрани повторы.

```python
def week(temps):
    good = []
    for temp in temps:
        if temp >= 15:
            good.append(temp)
    return good
```

`return` стоит после цикла. Иначе после первого же дня функция ушла бы на выходные.

</details>

<details>
<summary><b>7. Кто доел пиццу?</b></summary>

В списке имён одно появление означает один кусок. Верни словарь с числом кусков у каждого.

```python
def scores(names):
    total = {}
    for name in names:
        total[name] = total.get(name, 0) + 1
    return total
```

При первом появлении имени начинаем с нуля. Дальше берём уже сохранённое число.

</details>

<details>
<summary><b>8. Жара — это сколько?</b></summary>

Преобразуй строку в целое число. Если она не подходит, верни None.

```python
def parse_temp(text):
    try:
        return int(text)
    except ValueError:
        return None
```

`int` понимает знак и окружающие пробелы. Ноль — корректная температура. Для неверного ввода мы выбрали `None`.

</details>

<details>
<summary><b>9. Мемы без мусора</b></summary>

Оставь имена вида cat_7.png с одной цифрой от 0 до 9. Учитывай регистр и исходный порядок.

```python
def screenshots(names):
    from fnmatch import fnmatchcase

    return [name for name in names if fnmatchcase(name, "cat_[0-9].png")]
```

`?` принял бы и букву. Диапазон `[0-9]` требует ровно одну цифру.

</details>

<details>
<summary><b>10. Кот сел на клавиатуру</b></summary>

Верни 4 для IPv4, 6 для IPv6 и None для некорректной строки. Никуда подключаться не нужно.

```python
def version(text):
    from ipaddress import ip_address

    try:
        return ip_address(text).version
    except ValueError:
        return None
```

Проверка количества точек не ловит число 300 в одном байте. Парсер знает правила записи адресов обеих версий.

</details>

[К заданиям](README.md) · [Справочник](../builtins/README.md)
