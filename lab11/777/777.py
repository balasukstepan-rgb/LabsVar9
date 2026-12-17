import random


def write_random_numbers(filename, n):
    """Записує у файл рядок із n випадкових цілих чисел від 1 до 1000."""
    numbers = []
    for _ in range(n):
        numbers.append(str(random.randint(1, 1000)))

    with open(filename, "w") as f:
        f.write(" ".join(numbers))


filename = input()
n = int(input())
write_random_numbers(filename, n)
