from abc import ABC, abstractmethod


# ======================= ІНТЕРФЕЙС =======================
class Diagnosable(ABC):
    """Інтерфейс: об'єкт, який можна діагностувати."""

    @abstractmethod
    def diagnose(self):
        """Діагностує стан об'єкта й повертає звіт у вигляді рядка."""


# ======================= БАЗОВІ КЛАСИ =======================
class Car:
    def __init__(self, brand, mileage, oil_level, tire_pressure):
        self.brand = brand
        self.mileage = mileage              # пробіг, км
        self.oil_level = oil_level          # рівень масла, %
        self.tire_pressure = tire_pressure  # тиск у шинах, bar


class Human:
    def __init__(self, name, age, temperature, pulse):
        self.name = name
        self.age = age
        self.temperature = temperature      # температура тіла, °C
        self.pulse = pulse                  # пульс, уд/хв


class Animal:
    def __init__(self, nickname, species, weight, appetite_ok):
        self.nickname = nickname
        self.species = species
        self.weight = weight                # вага, кг
        self.appetite_ok = appetite_ok      # чи є апетит


# ======================= КОНКРЕТНІ КЛАСИ =======================
# Кожен успадковує базовий клас І реалізує інтерфейс Diagnosable
class DiagnosableCar(Car, Diagnosable):
    def diagnose(self):
        problems = []
        if self.oil_level < 30:
            problems.append("низький рівень масла")
        if not 2.0 <= self.tire_pressure <= 2.8:
            problems.append("тиск у шинах поза нормою")
        if self.mileage > 200_000:
            problems.append("великий пробіг, потрібне ТО")
        status = "; ".join(problems) if problems else "несправностей не виявлено"
        return f"Авто {self.brand}: {status}"


class DiagnosableHuman(Human, Diagnosable):
    def diagnose(self):
        problems = []
        if self.temperature >= 37.5:
            problems.append("підвищена температура")
        elif self.temperature < 35.5:
            problems.append("знижена температура")
        if not 60 <= self.pulse <= 100:
            problems.append("пульс поза нормою")
        status = "; ".join(problems) if problems else "стан у нормі"
        return f"Людина {self.name} ({self.age} р.): {status}"


class DiagnosableAnimal(Animal, Diagnosable):
    def diagnose(self):
        problems = []
        if not self.appetite_ok:
            problems.append("відсутній апетит")
        if self.weight < 1:
            problems.append("критично мала вага")
        status = "; ".join(problems) if problems else "тварина здорова"
        return f"{self.species} {self.nickname}: {status}"


# ======================= ДЕМОНСТРАЦІЯ =======================
def run_diagnostics(objects):
    """Поліморфізм: працює з будь-яким Diagnosable, не знаючи його класу."""
    for obj in objects:
        print(obj.diagnose())


if __name__ == '__main__':
    things = [
        DiagnosableCar("Toyota", 250_000, 20, 2.3),
        DiagnosableCar("Skoda", 80_000, 70, 2.4),
        DiagnosableHuman("Іван", 30, 38.6, 110),
        DiagnosableHuman("Оксана", 25, 36.6, 72),
        DiagnosableAnimal("Мурка", "Кіт", 4.5, False),
        DiagnosableAnimal("Рекс", "Пес", 20, True),
    ]
    run_diagnostics(things)
