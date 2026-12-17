import random


class Cat:
    def __init__(self, name='Filemon', favorite_toys=None, not_favorite_toys=None):
        self.__name = name
        # list(...) робить копію, щоб зовнішній список не мав доступу до внутрішнього стану
        self.__favorite_toys = list(favorite_toys) if favorite_toys is not None else ['mouse']
        self.__not_favorite_toys = list(not_favorite_toys) if not_favorite_toys is not None else ['dog']
        self.__make_consistent()

    # ---------- приватний допоміжний метод ----------
    def __make_consistent(self):
        """Іграшка не може одночасно бути і в улюблених, і в нелюбимих."""
        self.__favorite_toys = [t for t in self.__favorite_toys
                                if t not in self.__not_favorite_toys]

    # ---------- доступ до даних (тільки читання) ----------
    @property
    def name(self):
        return self.__name

    @property
    def favorite_toys(self):
        return list(self.__favorite_toys)       # повертаємо копію

    @property
    def not_favorite_toys(self):
        return list(self.__not_favorite_toys)   # повертаємо копію

    # ---------- перевірки стану ----------
    def likes(self, toy):
        return toy in self.__favorite_toys

    def dislikes(self, toy):
        return toy in self.__not_favorite_toys

    # ---------- поведінка ----------
    def say_hello(self):
        print('Няв-няв-няв!')

    def introduce_yourself(self):
        print(f"Мене звати {self.__name}.")

    def show_favorite_toys(self):
        print(f"Я маю {len(self.__favorite_toys)} улюблених іграшок. І ось вони: "
              f"{', '.join(self.__favorite_toys)}")

    def dislike_toys(self):
        print(f"Я маю {len(self.__not_favorite_toys)} іграшок, які я не люблю. Ось вони: "
              f"{', '.join(self.__not_favorite_toys)}")

    def like_toys(self, toy):
        if toy not in self.__favorite_toys:
            self.__favorite_toys.append(toy)
        if toy in self.__not_favorite_toys:
            self.__not_favorite_toys.remove(toy)

    def describe_toy(self, toy):
        print(f"Я бачу іграшку: {toy}")

    def take_offense(self, toy):
        if toy not in self.__not_favorite_toys:
            self.__not_favorite_toys.append(toy)
        if toy in self.__favorite_toys:
            self.__favorite_toys.remove(toy)


def load_toys(filename='toys.txt'):
    with open(filename) as f:
        return [line.strip() for line in f if line.strip()]


def simulate(cat, boxes, iterations=100):
    for _ in range(iterations):
        toy = random.choice(boxes)
        cat.describe_toy(toy)
        if cat.dislikes(toy):
            print('  Ця іграшка мені не подобається, іду далі.')
            continue
        choice = random.choice(['ignore', 'like', 'offense'])
        if choice == 'ignore':
            print('  Проходжу повз.')
        elif choice == 'like':
            print('  Ого, вона мені подобається!')
            cat.like_toys(toy)
        else:
            if cat.likes(toy):
                print('  Раніше подобалась, але тепер більше ні.')
            else:
                print('  Фу, не подобається!')
            cat.take_offense(toy)


if __name__ == '__main__':
    cat = Cat()
    cat.say_hello()
    cat.introduce_yourself()
    boxes = load_toys()
    simulate(cat, boxes, 100)
    print('\n--- Підсумок ---')
    cat.show_favorite_toys()
    cat.dislike_toys()