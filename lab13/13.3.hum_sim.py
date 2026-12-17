import random


class Home:
    def __init__(self, address, comfort):
        self.address = address
        self.comfort = comfort  # скільки енергії відновлюється вдома

    def rest(self, human):
        print(f"{human.name} відпочиває вдома ({self.address})")
        human.energy += self.comfort
        human.mood += 5


class Auto:
    def __init__(self, brand, fuel=30):
        self.brand = brand
        self.fuel = fuel 
        self.passengers = []

    def add_passengers(self, *humans):
        for human in humans:
            self.passengers.append(human)

    def print_passengers_names(self):
        if self.passengers != []:
            print(f"Пасажири {self.brand}:")
            for passenger in self.passengers:
                print(" -", passenger.name)
        else:
            print(f"В {self.brand} немає пасажирів")

    def drive(self, km):
        need = km * 0.08  # 8 л на 100 км
        if self.fuel >= need:
            self.fuel -= need
            return True
        return False


class Work:
    def __init__(self, title, salary, distance):
        self.title = title
        self.salary = salary 
        self.distance = distance 

    def pay(self, human):
        human.money += self.salary
        human.energy -= 30


class Human:
    def __init__(self, name, home, auto, job):
        self.name = name
        self.home = home
        self.auto = auto
        self.job = job
        self.money = 500
        self.energy = 75
        self.mood = 55
        self.alive = True

    def __str__(self):
        return (f"{self.name}: гроші={self.money}, енергія={self.energy}, "
                f"настрій={self.mood}, пальне={round(self.auto.fuel, 1)}")

    def buy_fuel(self):
        liters = 20
        price = liters * 75  
        if self.money >= price:
            self.money -= price
            self.auto.fuel += liters
            print(f"{self.name} заправив {self.auto.brand} на {liters} л")
        else:
            print(f"{self.name} не вистачає грошей на пальне")

    def go_to_work(self):
        trip = self.job.distance * 2
        if self.auto.drive(trip):
            print(f"{self.name} їде на роботу ({self.job.title}) на {self.auto.brand}")
            self.job.pay(self)
            print(f"{self.name} заробив {self.job.salary} грн")
        else:
            print(f"{self.name} не доїде на роботу: немає пального")
            self.mood -= 10

    def chill(self):
        print(f"{self.name} йде відпочити з друзями")
        self.money -= 500
        self.mood += 15
        self.energy -= 15

    def live_day(self, day):
        title = f"День {day} життя {self.name}"
        print(f"{title:=^50}")
        self.money -= 300  
        self.mood -= 3
        if self.auto.fuel < self.job.distance * 2 * 0.08:
            self.buy_fuel()
        if self.energy < 30:
            self.home.rest(self)
        elif self.money < 1500:
            self.go_to_work()
        else:
            cube = random.randint(1, 3)
            if cube == 1:
                self.go_to_work()
            elif cube == 2:
                self.chill()
            else:
                self.home.rest(self)
        self.energy = min(self.energy + 5, 100)
        self.mood = min(self.mood, 100)
        print(self)
        if self.energy <= 0 or self.mood <= 0 or self.money < -1000:
            print("Життя пішло не за планом...")
            self.alive = False


home = Home("вул. Шевченка, 5", comfort=20)
auto = Auto("Audi")
job = Work("програміст", salary=1000, distance=15)
oleg = Human("Олег", home, auto, job)
irina = Human("Ірина", home, auto, job)

auto.add_passengers(oleg, irina)
auto.print_passengers_names()
print("*" * 30)

for day in range(1, 31):
    if not oleg.alive:
        break
    oleg.live_day(day)
