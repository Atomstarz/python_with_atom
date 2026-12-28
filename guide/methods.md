[← Типы](../данные.md) · [На главную](../README.md) · [Встроенные функции](../builtins/README.md)

# А после точки что писать?

Убрать пробелы у ника, добавить трек в очередь, найти в словаре цену пиццы. Везде есть объект и действие, которое он умеет выполнять. Метод вызывают так — `объект.метод()`.

## Приводим ник в чувство

```python
raw = "  АТоМ_007  "
clean = raw.strip().lower().replace("_", "-")
print(clean)        # атом-007
print(repr(raw))    # '  АТоМ_007  '
```

Сначала `strip` снял пробелы по краям. Затем `lower` перевёл буквы в нижний регистр. Наконец `replace` заменил подчёркивание дефисом. На каждом шаге получилась новая строка. Исходная сохранилась.

```python
text = "кот, пёс, кот"
words = text.split(", ")
print(words)             # ['кот', 'пёс', 'кот']
print(" + ".join(words)) # кот + пёс + кот
print(text.count("кот")) # 2
print(text.find("рыба")) # -1
```

У `join` разделитель стоит слева от точки. Метод `find` сообщает индекс первого совпадения или `-1`. Если хочешь просто проверить наличие, пиши `"кот" in text`.

<details>
<summary>Ещё несколько полезных методов строк</summary>

```python
print("мяу".upper())                    # МЯУ
print("КоТ".casefold() == "кот")        # True
print("007".isdigit())                  # True
print("report.pdf".endswith(".pdf"))    # True
print("@atom".startswith("@"))          # True
print("коткот".removeprefix("кот"))     # кот
print("кот.png".removesuffix(".png"))   # кот
print("а\nб".splitlines())              # ['а', 'б']
print("7".zfill(3))                     # 007
print("x=5".partition("="))             # ('x', '=', '5')
```

`strip("cat")` удаляет по краям любые символы из набора `c`, `a`, `t`. Для точного префикса нужен `removeprefix`. А `"-7".isdigit()` вернёт `False` из-за минуса, хотя `int("-7")` сработает.

</details>

## В очереди уже пять треков, а песня всё та же

```python
queue = ["интро"]
queue.append("хит")
queue.extend(["ремикс", "финал"])
queue.insert(1, "реклама")
print(queue.pop(0))   # интро
queue.remove("реклама")
print(queue)          # ['хит', 'ремикс', 'финал']
```

`append` кладёт ровно один объект. `extend` перебирает то, что ему передали, и добавляет по элементу. `insert` вставляет перед указанным индексом. `pop` удаляет и возвращает элемент по номеру, без аргумента — последний. `remove` удаляет первое совпадение по значению.

**Ловушка.** Что получится, если передать целый список в `append`?

<details>
<summary>Спойлер для тех, кому нужен плоский список</summary>

```python
a = [1]
b = [1]
a.append([2, 3])
b.extend([2, 3])
print(a)  # [1, [2, 3]]
print(b)  # [1, 2, 3]
```

У `a` два элемента. Второй сам оказался списком.

</details>

```python
scores = [7, 9, 7]
backup = scores.copy()
print(scores.count(7))  # 2
print(scores.index(9))  # 1
scores.sort()
scores.reverse()
print(scores)           # [9, 7, 7]
scores.clear()
print(backup)           # [7, 9, 7]
```

`scores.sort()` меняет список и возвращает `None`. Если написать `scores = scores.sort()`, имя `scores` будет указывать на `None`. Для нового списка есть `sorted(scores)`. У кортежа тоже есть `count` и `index`, изменять его элементы нельзя.

## Считаем, кто съел сколько пиццы

```python
eaten = {}
for name in ["кот", "я", "кот"]:
    eaten[name] = eaten.get(name, 0) + 1

print(eaten)                 # {'кот': 2, 'я': 1}
print(list(eaten.keys()))    # ['кот', 'я']
print(sum(eaten.values()))   # 3

for name, pieces in eaten.items():
    print(name, pieces)      # кот 2, затем я 1
```

Пока ключа нет, `get(name, 0)` подставляет ноль. Сам `get` ничего не записывает. Запись делает `eaten[name] = ...`. Метод `items` даёт пары «ключ, значение».

```python
cart = {"сыр": 2}
cart.setdefault("сыр", 99)
cart.update({"сок": 1})
print(cart.pop("сок"))           # 1
print(cart.pop("помидор", 0))    # 0
print(cart)                      # {'сыр': 2}
```

`setdefault` добавляет значение, только если ключа ещё нет. `update` может перезаписать существующее. Если запасного значения нет, `pop` по отсутствующему ключу вызовет `KeyError`.

## Ищем совпадения в двух списках гостей

```python
mine = {"я", "кот"}
yours = {"ты", "кот"}

print(sorted(mine & yours))  # ['кот'], пересечение
print(sorted(mine | yours))  # ['кот', 'ты', 'я'], объединение
print(sorted(mine - yours))  # ['я'], разность
print(sorted(mine ^ yours))  # ['ты', 'я'], только в одном
```

Множество убирает повторы. Эти четыре операции также можно вызвать через точку — `intersection`, `union`, `difference` и `symmetric_difference`. Для стабильного порядка вывода здесь использован `sorted`.

```python
guests = set()
guests.add("кот")
guests.update(["я", "кот"])
guests.discard("пёс")
print(len(guests))  # 2
```

`discard` спокойно переживёт отсутствие пса. `remove` в этой ситуации вызовет `KeyError`.

**[Тренировка с ником и счётчиком →](../practice/README.md)** · [Что делать с ошибкой](errors.md)
