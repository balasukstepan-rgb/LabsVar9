class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        return f"{self.year} {self.make} {self.model}".title()


class Battery:
    def __init__(self, battery_size=70):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"Потужність акумулятора: {self.battery_size} кВт·год.")

    def get_range(self):
        if self.battery_size == 70:
            range_ = 240
        elif self.battery_size == 85:
            range_ = 270
        elif self.battery_size == 100:
            range_ = 315
        else:
            range_ = 0
        print(f"Запас ходу: приблизно {range_} миль.")

    def upgrade_battery(self):
        if self.battery_size != 100:
            self.battery_size = 100


class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()


if __name__ == '__main__':
    battery = Battery()
    battery.get_range()
    battery.upgrade_battery()
    battery.get_range()
