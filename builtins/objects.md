[← Справочник](README.md) · [На главную](../README.md) · [Практика](../practice/README.md)

# Объекты и классы

Как узнать тип, обратиться к свойству и добавить поведение.

[`type`](#type) · [`isinstance`](#isinstance) · [`issubclass`](#issubclass) · [`callable`](#callable) · [`id`](#id) · [`hash`](#hash) · [`object`](#object) · [`sentinel`](#sentinel) · [`getattr`](#getattr) · [`hasattr`](#hasattr) · [`setattr`](#setattr) · [`delattr`](#delattr) · [`vars`](#vars) · [`property`](#property) · [`classmethod`](#classmethod) · [`staticmethod`](#staticmethod) · [`super`](#super)

### `type()`

Узнай точный тип объекта. Иногда это самый быстрый способ понять, почему две пятёрки превратились в 55.

```python
print(type(5))     # <class 'int'>
print(type("5"))   # <class 'str'>
print(type(True))  # <class 'bool'>
```

Тип описывает, как ведут себя объекты. `class Cat:` создаёт свой тип, а `Cat()` создаёт его экземпляр — конкретного кота. У `type` есть и форма для создания класса из имени, базовых классов и словаря атрибутов. Обычно проще написать `class`.

### `isinstance()`

Проверь, относится ли объект к типу или его подклассу. Кортеж типов позволяет принять несколько вариантов.

```python
print(isinstance(3.5, (int, float)))  # True
print(isinstance("3", int))           # False
print(isinstance(True, int))          # True
```

`bool` наследуется от `int`. Если допустим только сам тип `int`, можно проверить `type(value) is int`.

### `issubclass()`

Узнай, наследуется ли один класс от другого. Передавай классы.

```python
class Animal:
    pass


class Cat(Animal):
    pass


print(issubclass(Cat, Animal))     # True
print(isinstance(Cat(), Animal))   # True
```

`Cat` — класс. `Cat()` — объект этого класса. `pass` позволяет оставить тело пустым.

### `callable()`

Можно ли попытаться вызвать объект со скобками?

```python
print(callable(len))      # True
print(callable("мяу"))    # False
print(callable(str))      # True
```

Результат `True` не проверяет аргументы. Для `len()` всё равно потребуется объект с длиной.

### `id()`

Узнай числовой идентификатор объекта. Сравним идентификаторы двух списков, пока оба существуют.

```python
a = [1]
b = a
c = a.copy()
print(id(a) == id(b))  # True
print(id(a) == id(c))  # False
```

После удаления объекта его номер может использоваться повторно. Для обычной проверки «это тот же объект?» удобнее `a is b`.

### `hash()`

Получи хеш — число, которое словари и множества используют при поиске. Ключи словаря должны быть хешируемыми.

```python
point = (2, 3)
print(hash(point) == hash((2, 3)))  # True
print({point: "дом"}[(2, 3)])      # дом
```

Список нельзя хешировать. Совпадение хешей разных значений возможно. Хеш строки может меняться от запуска к запуску.

### `object()`

Создай отдельный объект, который ни с чем случайно не перепутаешь. Удобно отличать «ключа нет» от «значение пустое».

```python
missing = object()
profile = {"name": None}
print(profile.get("name", missing) is missing)  # False
print(profile.get("age", missing) is missing)   # True
```

Сохрани один маркер и сравнивай с ним через `is`. Каждый вызов `object()` создаёт новый объект. Сам `object` — общий базовый класс.

### `sentinel()`

**С Python 3.15.** Создай именованный маркер. Его удобно узнавать при печати и отличать от обычного `None`.

```python
import builtins

if hasattr(builtins, "sentinel"):
    MISSING = sentinel("MISSING")
    print(MISSING)  # MISSING
else:
    MISSING = object()

print({}.get("score", MISSING) is MISSING)  # True
```

Два вызова с одинаковым именем дадут разные объекты. Для проверки храни один.

### `getattr()`

Прочитай атрибут, если его имя лежит в строке. Атрибут — значение или метод, доступный через точку.

```python
class Cat:
    name = "Пончик"


cat = Cat()
key = "name"
print(getattr(cat, key))         # Пончик
print(getattr(cat, "age", 0))    # 0
```

Если имя известно заранее, проще `cat.name`. Без запасного значения обращение к отсутствующему атрибуту вызовет `AttributeError`.

### `hasattr()`

Проверь, доступен ли атрибут с таким именем.

```python
print(hasattr("кот", "upper"))   # True
print(hasattr(42, "upper"))      # False
```

Проверка пытается прочитать атрибут. Если это вычисляемое свойство, его код может выполниться.

### `setattr()`

Запиши атрибут по имени. Например, настройка пришла в виде строки.

```python
class Player:
    pass


p = Player()
setattr(p, "score", 10)
print(p.score)  # 10
```

Здесь тот же результат дало бы `p.score = 10`. Не все объекты допускают добавление своих полей.

### `delattr()`

Удали атрибут по имени. Похоже на `del p.bonus`.

```python
class Player:
    pass


p = Player()
p.bonus = 5
delattr(p, "bonus")
print(hasattr(p, "bonus"))  # False
```

Повторное удаление отсутствующего поля вызовет `AttributeError`.

### `vars()`

Посмотри словарь собственных атрибутов объекта. Для этого у него должен быть `__dict__`.

```python
class Player:
    pass


p = Player()
p.score = 10
print(vars(p))  # {'score': 10}
```

У обычного списка такого словаря нет. Вызов без аргументов работает как `locals()`.

### `property()`

Вычисляй значение при обращении через точку. `@property` над методом делает из него свойство. Здесь `self` — конкретный таймер.

```python
class Timer:
    def __init__(self, seconds):
        self.seconds = seconds

    @property
    def minutes(self):
        return self.seconds // 60


timer = Timer(125)
print(timer.minutes)  # 2
timer.seconds = 61
print(timer.minutes)  # 1
```

При создании таймера вызывается `__init__`. У `timer.minutes` нет скобок, хотя внутри каждый раз происходит вычисление. Декоратор `@property` равносилен записи `minutes = property(minutes)` внутри класса после определения метода.

### `classmethod()`

Сделай метод, который получит сам класс первым аргументом. Так удобно создать второй способ собрать объект.

```python
class Timer:
    def __init__(self, seconds):
        self.seconds = seconds

    @classmethod
    def from_minutes(cls, minutes):
        return cls(minutes * 60)


tea = Timer.from_minutes(3)
print(tea.seconds)  # 180
```

`cls` здесь указывает на `Timer`. При вызове через дочерний класс в `cls` попадёт этот дочерний класс.

### `staticmethod()`

Помести функцию рядом с классом, если ей не нужны ни экземпляр, ни сам класс.

```python
class Timer:
    @staticmethod
    def valid(seconds):
        return seconds >= 0


print(Timer.valid(-5))  # False
```

Автоматических аргументов `self` или `cls` здесь нет. Если функция никак не связана с классом, её можно объявить отдельно.

### `super()`

Продолжи поиск метода по порядку наследования. В этом простом случае берём приветствие родительского класса и добавляем своё.

```python
class Animal:
    def hello(self):
        return "Привет"


class Cat(Animal):
    def hello(self):
        return super().hello() + ", мяу!"


print(Cat().hello())  # Привет, мяу!
```

Вызов `self.hello()` внутри этого же метода снова вызвал бы его самого.

---

[К списку функций](README.md) · [Код и импорт →](code.md) · [Документация Python](https://docs.python.org/3/library/functions.html)
