import math


class Vector:
    """Базовий клас: зберігає координати (інкапсуляція - приватний атрибут)."""

    def __init__(self, *coords):
        self._coords = tuple(float(c) for c in coords)

    def __str__(self):
        return "(" + ", ".join(f"{c:g}" for c in self._coords) + ")"

    def __abs__(self):
        return math.sqrt(sum(c * c for c in self._coords))


class Vector3D(Vector):
    """Вектор у просторі (успадковує Vector)."""

    def __init__(self, x=0, y=0, z=0):
        super().__init__(x, y, z)

    # координати лише для читання
    @property
    def x(self):
        return self._coords[0]

    @property
    def y(self):
        return self._coords[1]

    @property
    def z(self):
        return self._coords[2]

    # ---------- арифметика ----------
    def __add__(self, o):
        return Vector3D(self.x + o.x, self.y + o.y, self.z + o.z)

    def __sub__(self, o):
        return Vector3D(self.x - o.x, self.y - o.y, self.z - o.z)

    def __mul__(self, k):
        return Vector3D(self.x * k, self.y * k, self.z * k)

    def __truediv__(self, k):
        if k == 0:
            raise ZeroDivisionError("Ділення вектора на нуль")
        return Vector3D(self.x / k, self.y / k, self.z / k)

    def __neg__(self):
        return Vector3D(-self.x, -self.y, -self.z)

    # вектор незмінний, тому += створює новий об'єкт
    def __iadd__(self, o):
        return self + o

    def __isub__(self, o):
        return self - o

    def __imul__(self, k):
        return self * k

    # ---------- порівняння (за довжиною для < і >) ----------
    def __eq__(self, o):
        return self._coords == o._coords

    def __ne__(self, o):
        return not self == o

    def __lt__(self, o):
        return abs(self) < abs(o)

    def __gt__(self, o):
        return abs(self) > abs(o)

    # ---------- додаткові операції ----------
    def __matmul__(self, o):
        """Скалярний добуток: a @ b."""
        return self.x * o.x + self.y * o.y + self.z * o.z

    def cross(self, o):
        """Векторний добуток."""
        return Vector3D(self.y * o.z - self.z * o.y,
                        self.z * o.x - self.x * o.z,
                        self.x * o.y - self.y * o.x)


# ---------- Демонстрація ----------
a = Vector3D(1, 2, 3)
b = Vector3D(4, -5, 6)
print("a =", a, "; b =", b)

print("a + b =", a + b)
print("a - b =", a - b)
print("-a    =", -a)
print("a * 3 =", a * 3)
print("b / 2 =", b / 2)
print("|a|   =", round(abs(a), 3))

c = Vector3D(1, 1, 1)
c += a
print("c += a ->", c)
c -= b
print("c -= b ->", c)
c *= 2
print("c *= 2 ->", c)

print("a == b:", a == b, "; a != b:", a != b)
print("a < b:", a < b, "; a > b:", a > b)

print("a @ b (скалярний) =", a @ b)
print("a x b (векторний) =", a.cross(b))