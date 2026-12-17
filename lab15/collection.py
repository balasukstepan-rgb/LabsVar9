# ===== Частина 1. Клас Collection: додавання / зміна елементів і виведення =====

class Collection:
    """Список із захищеними від виняткових ситуацій операціями."""

    def __init__(self):
        self.__items = []              # приватний список елементів

    # ---------- додавання елементів ----------
    def add(self, item):
        """Додає елемент у кінець колекції."""
        try:
            self.__items.append(item)
            return True
        except Exception as e:
            print(f"Помилка додавання: {e}")
            return False

    def insert(self, index, item):
        """Вставляє елемент на позицію index."""
        try:
            self.__items.insert(index, item)
            return True
        except TypeError:
            print(f"Помилка: індекс має бути цілим числом, а не {type(index).__name__}")
            return False

    def extend(self, iterable):
        """Додає до колекції всі елементи послідовності."""
        try:
            self.__items.extend(iterable)
            return True
        except TypeError:
            print(f"Помилка: {type(iterable).__name__} не є послідовністю")
            return False

    # ---------- зміна елемента ----------
    def set_item(self, index, value):
        """Замінює елемент на позиції index новим значенням."""
        try:
            self.__items[index] = value
            return True
        except IndexError:
            print(f"Помилка: індекс {index} поза межами колекції")
        except TypeError:
            print(f"Помилка: індекс має бути цілим числом, а не {type(index).__name__}")
        return False

    # ---------- перетворення в рядок ----------
    def __str__(self):
        if not self.__items:
            return "Колекція порожня"
        return "Колекція: " + ", ".join(str(item) for item in self.__items)


# ---------- Перевірка частини 1 ----------
if __name__ == '__main__':
    c = Collection()
    print(c)

    c.add(10)
    c.add("текст")
    c.add(3.5)
    print(c)

    c.insert(1, 99)
    c.extend([7, 8, 9])
    print(c)

    c.set_item(0, 100)
    print(c)

    # некоректні дії - програма не завершується аварійно
    c.set_item(50, 1)         # індекс поза межами
    c.insert("a", 1)          # індекс не число
    c.extend(5)               # 5 не є послідовністю
    print(c)
