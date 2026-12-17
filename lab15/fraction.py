from math import gcd


class Fraction:
    """Дріб a/b: a - чисельник, b - знаменник."""

    def __init__(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Знаменник не може дорівнювати нулю")
        if b < 0:                      # знак завжди зберігаємо в чисельнику
            a, b = -a, -b
        g = gcd(a, b)                  # скорочуємо дріб
        self.a = a // g
        self.b = b // g

    def __str__(self):
        return f"{self.a}/{self.b}"

    # a/b + c/d = (a*d + c*b) / (b*d)
    def __add__(self, other):
        return Fraction(self.a * other.b + other.a * self.b, self.b * other.b)

    # a/b - c/d = (a*d - c*b) / (b*d)
    def __sub__(self, other):
        return Fraction(self.a * other.b - other.a * self.b, self.b * other.b)

    # a/b * c/d = (a*c) / (b*d)
    def __mul__(self, other):
        return Fraction(self.a * other.a, self.b * other.b)

    # a/b : c/d = (a*d) / (b*c)
    def __truediv__(self, other):
        if other.a == 0:
            raise ZeroDivisionError("Ділення на нульовий дріб")
        return Fraction(self.a * other.b, self.b * other.a)


# ---------- Демонстрація ----------
x = Fraction(1, 2)
y = Fraction(3, 4)

print("x =", x)
print("y =", y)
print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("Fraction(6, 8) =", Fraction(6, 8))    # скорочується до 3/4
print("Fraction(2, -4) =", Fraction(2, -4))  # -1/2
