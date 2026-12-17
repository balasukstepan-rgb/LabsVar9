# Виконати практичні завдання ЛР20. https://drive.google.com/file/d/1fFgBd4Qod5strttfz0RGs74GN4FS7aFS/view?usp=drive_link

# ===================== ЗАВДАННЯ 1. Клас Iterator =====================
class Iterator:
    """Ітератор для колекції, що агрегує (містить) список елементів."""

    def __init__(self, items):
        self._items = items      # список, який обходимо
        self._index = 0          # поточна позиція

    def __iter__(self):
        return self              # ітератор повертає сам себе

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration  
        item = self._items[self._index]
        self._index += 1
        return item


print("=== Завдання 1: Iterator ===")
it = Iterator(["a", "b", "c"])
print(next(it), next(it), next(it))      # ручний обхід через next()
try:
    next(it)
except StopIteration:
    print("StopIteration: елементи закінчились")

for x in Iterator([10, 20, 30]):         # обхід циклом for
    print(x, end=" ")
print()


# ===================== ЗАВДАННЯ 2. Клас Iterable =====================
class Iterable:
    """Колекція зі списком елементів, що підтримує ітераційний протокол."""

    def __init__(self, items):
        self._items = list(items)

    def __iter__(self):
        return Iterator(self._items)     # кожен обхід отримує новий ітератор


print("\n=== Завдання 2: Iterable ===")
col = Iterable([1, 2, 3])
for x in col:
    print(x, end=" ")
print()
print("список:", list(col), "| сума:", sum(col), "| max:", max(col))

# повторний і вкладений обхід працюють незалежно
print("пари:", [(a, b) for a in col for b in col if a < b])


# ===================== ЗАВДАННЯ 3. Генератор факторіалів =====================
def factorials(n):
    """Факторіали натуральних чисел від 1 до n."""
    result = 1
    for k in range(1, n + 1):
        result *= k
        yield result


print("\n=== Завдання 3: факторіали ===")
print(list(factorials(7)))


# ===================== ЗАВДАННЯ 4. Генератор Фібоначчі =====================
def fibonacci(n):
    """Числа Фібоначчі, що не перевищують n."""
    a, b = 0, 1
    while a <= n:
        yield a
        a, b = b, a + b


print("\n=== Завдання 4: числа Фібоначчі ===")
print(list(fibonacci(100)))
for f in fibonacci(20):
    print(f, end=" ")
print()
