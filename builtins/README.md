[← На главную](../README.md) · [Операторы](../guide/operators.md) · [Модули](../guide/modules.md) · [Тренажёр](../practice/README.md)

# Как это сделать одной функцией?

Нужно разделить куски пиццы? [divmod](numbers.md#divmod). Пронумеровать участников? [enumerate](loops.md#enumerate). Найти пробел, который решил испортить тебе вечер? [repr](text.md#repr).

Здесь все **73 имени** из [списка встроенных функций и типов Python 3.15](https://docs.python.org/3/library/functions.html). В [Python 3.14](https://docs.python.org/3.14/library/functions.html) их 71. В версии 3.15 появились [frozendict](containers.md#frozendict) и [sentinel](objects.md#sentinel). Обе новинки помечены. Старые версии пройдут по запасной ветке примера.

## Что означают скобки и точка

```python
word = "  кот  "
print(len(word))         # 7
print(word.strip())      # кот
print(len(word.strip())) # 3
```

- `len(word)` — встроенная функция. Доступна сразу.
- `word.strip()` — [метод строки](../guide/methods.md). Вызывается через точку у значения.
- `int("25")` — вызов встроенного типа, он создаёт целое число.
- `11 % 4` — [оператор](../guide/math.md). Работает между двумя значениями.
- `random.choice(...)` — [функция модуля](../guide/modules.md). Сначала понадобится `import random`.

## По задаче

- **[Числа и расчёты](numbers.md)** — как поделить счёт, найти победителя и понять округление.
- **[Строки, символы и байты](text.md)** — как собрать сообщение, увидеть пробелы и превратить текст в байты.
- **[Коллекции и логика](containers.md)** — во что собрать данные и как проверить сразу всех.
- **[Перебор и сортировка](loops.md)** — как пройти список, соединить пары или взять только нужное.
- **[Ввод, файлы и отладка](io.md)** — как спросить, записать, подсмотреть и остановиться на нужной строке.
- **[Объекты и классы](objects.md)** — как узнать тип, обратиться к свойству и добавить поведение.
- **[Код и импорт](code.md)** — как интерпретатор загружает модуль и выполняет выражения.

## По алфавиту

**A**　[`abs`](numbers.md#abs) · [`aiter`](loops.md#aiter) · [`all`](containers.md#all) · [`anext`](loops.md#anext) · [`any`](containers.md#any) · [`ascii`](text.md#ascii)

**B**　[`bin`](text.md#bin) · [`bool`](containers.md#bool) · [`breakpoint`](io.md#breakpoint) · [`bytearray`](text.md#bytearray) · [`bytes`](text.md#bytes)

**C**　[`callable`](objects.md#callable) · [`chr`](text.md#chr) · [`classmethod`](objects.md#classmethod) · [`compile`](code.md#compile) · [`complex`](numbers.md#complex)

**D**　[`delattr`](objects.md#delattr) · [`dict`](containers.md#dict) · [`dir`](io.md#dir) · [`divmod`](numbers.md#divmod)

**E**　[`enumerate`](loops.md#enumerate) · [`eval`](code.md#eval) · [`exec`](code.md#exec)

**F**　[`filter`](loops.md#filter) · [`float`](numbers.md#float) · [`format`](text.md#format) · [`frozendict`](containers.md#frozendict) · [`frozenset`](containers.md#frozenset)

**G**　[`getattr`](objects.md#getattr) · [`globals`](io.md#globals)

**H**　[`hasattr`](objects.md#hasattr) · [`hash`](objects.md#hash) · [`help`](io.md#help) · [`hex`](text.md#hex)

**I**　[`id`](objects.md#id) · [`input`](io.md#input) · [`int`](numbers.md#int) · [`isinstance`](objects.md#isinstance) · [`issubclass`](objects.md#issubclass) · [`iter`](loops.md#iter)

**L**　[`len`](text.md#len) · [`list`](containers.md#list) · [`locals`](io.md#locals)

**M**　[`map`](loops.md#map) · [`max`](numbers.md#max) · [`memoryview`](text.md#memoryview) · [`min`](numbers.md#min)

**N**　[`next`](loops.md#next)

**O**　[`object`](objects.md#object) · [`oct`](text.md#oct) · [`open`](io.md#open) · [`ord`](text.md#ord)

**P**　[`pow`](numbers.md#pow) · [`print`](io.md#print) · [`property`](objects.md#property)

**R**　[`range`](loops.md#range) · [`repr`](text.md#repr) · [`reversed`](loops.md#reversed) · [`round`](numbers.md#round)

**S**　[`set`](containers.md#set) · [`setattr`](objects.md#setattr) · [`sentinel`](objects.md#sentinel) · [`slice`](text.md#slice) · [`sorted`](loops.md#sorted) · [`staticmethod`](objects.md#staticmethod) · [`str`](text.md#str) · [`sum`](numbers.md#sum) · [`super`](objects.md#super)

**T**　[`tuple`](containers.md#tuple) · [`type`](objects.md#type)

**V**　[`vars`](objects.md#vars)

**Z**　[`zip`](loops.md#zip)

**_**　[`__import__`](code.md#__import__)

Ищешь `append`, `split` или `get`? Они живут [на странице методов](../guide/methods.md). Про `if`, `for` и `while` читай в [главе про условия и циклы](../flow.md).
