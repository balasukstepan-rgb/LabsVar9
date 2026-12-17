from abc import ABC, abstractmethod


# ======================= ЕЛЕМЕНТИ (тварини) =======================
class Pet(ABC):
    """Абстрактний елемент: тварина, яку можуть відвідувати відвідувачі."""

    def __init__(self, name):
        self.name = name
        self.health = 70      # здоров'я 0..100
        self.hunger = 50      # голод 0..100 (0 - ситий)
        self.mood = 50        # настрій 0..100

    @abstractmethod
    def accept(self, visitor):
        """Приймає відвідувача (точка входу шаблону Visitor)."""

    def __str__(self):
        return (f"{type(self).__name__} {self.name}: здоров'я={self.health}, "
                f"голод={self.hunger}, настрій={self.mood}")


class Cat(Pet):
    def accept(self, visitor):
        visitor.visit_cat(self)


class Dog(Pet):
    def __init__(self, name):
        super().__init__(name)
        self.trained = False  # чи дресирований

    def accept(self, visitor):
        visitor.visit_dog(self)


class Parrot(Pet):
    def accept(self, visitor):
        visitor.visit_parrot(self)


# ======================= ВІДВІДУВАЧІ =======================
class Visitor(ABC):
    """Абстрактний відвідувач: для кожного виду тварини - свій метод."""

    @abstractmethod
    def visit_cat(self, cat): ...

    @abstractmethod
    def visit_dog(self, dog): ...

    @abstractmethod
    def visit_parrot(self, parrot): ...


class Veterinarian(Visitor):
    """Ветеринар: лікує тварин."""

    def _heal(self, pet):
        pet.health = 100
        pet.mood = max(0, pet.mood - 10)   # лікування - стрес
        print(f"Ветеринар вилікував {pet.name}. Здоров'я: {pet.health}")

    def visit_cat(self, cat):
        self._heal(cat)

    def visit_dog(self, dog):
        self._heal(dog)

    def visit_parrot(self, parrot):
        self._heal(parrot)


class Scoundrel(Visitor):
    """Негідник: ображає тварин. Кожна реагує по-своєму."""

    def visit_cat(self, cat):
        cat.mood = 0
        print(f"Негідник образив кота {cat.name}. Кіт шипить і дряпається!")

    def visit_dog(self, dog):
        dog.mood = 0
        print(f"Негідник образив пса {dog.name}. Пес гарчить і гавкає!")

    def visit_parrot(self, parrot):
        parrot.mood = 0
        print(f"Негідник образив папугу {parrot.name}. Папуга кричить: «Дурень!»")


class DogTrainer(Visitor):
    """Дресирувальник собак: працює лише з собаками."""

    def visit_cat(self, cat):
        print(f"Дресирувальник собак не працює з котами ({cat.name} зверхньо ігнорує його).")

    def visit_dog(self, dog):
        dog.trained = True
        dog.mood = min(100, dog.mood + 10)
        print(f"Дресирувальник навчив пса {dog.name} команд «Сидіти» і «Голос».")

    def visit_parrot(self, parrot):
        print(f"Дресирувальник собак не працює з папугами ({parrot.name} лише дивиться).")


class Master(Visitor):
    """Господар: годує тварин."""

    def _feed(self, pet, food):
        pet.hunger = 0
        pet.mood = min(100, pet.mood + 20)
        print(f"Господар нагодував {pet.name} ({food}).")

    def visit_cat(self, cat):
        self._feed(cat, "риба")

    def visit_dog(self, dog):
        self._feed(dog, "м'ясо")

    def visit_parrot(self, parrot):
        self._feed(parrot, "зерно")


class Child(Visitor):
    """Дитина: грається з тваринами."""

    def _play(self, pet, game):
        pet.mood = min(100, pet.mood + 30)
        pet.hunger = min(100, pet.hunger + 10)
        print(f"Дитина грається з {pet.name}: {game}.")

    def visit_cat(self, cat):
        self._play(cat, "дражнить паперовим бантиком")

    def visit_dog(self, dog):
        self._play(dog, "кидає м'ячик")

    def visit_parrot(self, parrot):
        self._play(parrot, "вчить повторювати слова")


# ======================= ДЕМОНСТРАЦІЯ =======================
if __name__ == '__main__':
    pets = [Cat("Мурка"), Dog("Рекс"), Parrot("Кеша")]
    visitors = [Master(), Child(), DogTrainer(), Veterinarian(), Scoundrel()]

    print("--- Початковий стан ---")
    for p in pets:
        print(p)

    for v in visitors:
        print(f"\n--- Відвідує {type(v).__name__} ---")
        for p in pets:
            p.accept(v)

    print("\n--- Підсумковий стан ---")
    for p in pets:
        print(p)
    print("Рекс дресирований:", pets[1].trained)
