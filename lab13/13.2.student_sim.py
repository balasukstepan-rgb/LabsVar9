import random
import time


class Student:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.progress = 0
        self.money = 100
        self.alive = True

    def to_study(self):
        print("Time to study")
        self.progress += 0.12
        self.gladness -= 5

    def to_sleep(self):
        print("I will sleep")
        self.gladness += 3

    def to_chill(self):
        print("Rest time")
        self.gladness += 5
        self.progress -= 0.1
        self.money -= 20

    def to_work(self):
        print("Time to work")
        self.money += 50
        self.gladness -= 4

    def is_alive(self):
        if self.progress < -0.5:
            print("Cast out...")
            self.alive = False
        elif self.gladness <= 0:
            print("Depression...")
            self.alive = False
        elif self.money < -50:
            print("Bankrupt...")
            self.alive = False

    def end_of_day(self):
        print(f"Gladness = {self.gladness}")
        print(f"Progress = {round(self.progress, 2)}")
        print(f"Money = {self.money}")

    def choose_action(self):
        if self.gladness < 15:
            if self.money >= 20 and self.progress > 0:
                self.to_chill()
            else:
                self.to_sleep()
        elif self.progress < 0:
            self.to_study()
        elif self.money < 20:
            self.to_work()
        else:
            cube = random.randint(1, 4)
            if cube == 1:
                self.to_study()
            elif cube == 2:
                self.to_sleep()
            elif cube == 3:
                self.to_chill()
            else:
                self.to_work()

    def live(self, day):
        title = "Day " + str(day) + " of " + self.name + " life"
        print(f"{title:=^50}")
        self.choose_action()
        self.money -= 5
        self.end_of_day()
        self.is_alive()


nick = Student(name="Stepan")
for day in range(1, 366):
    if not nick.alive:
        break
    time.sleep(0.2)
    nick.live(day)

if nick.alive:
    print("Stepan survived the whole year!")
