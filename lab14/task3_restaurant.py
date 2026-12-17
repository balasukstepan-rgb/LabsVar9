class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"Ресторан: {self.restaurant_name}, кухня: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Ресторан {self.restaurant_name} відкритий!")

    def set_number_served(self, number):
        self.number_served = number

    def increment_number_served(self, number):
        self.number_served += number


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type='морозиво'):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []

    def show_flavors(self):
        print(f"Сорти морозива в «{self.restaurant_name}»:")
        for flavor in self.flavors:
            print(f"- {flavor}")


if __name__ == '__main__':
    restaurant = Restaurant('Пузата хата', 'українська')
    print(restaurant.restaurant_name)
    print(restaurant.cuisine_type)
    restaurant.describe_restaurant()
    restaurant.open_restaurant()

    r1 = Restaurant('Пузата хата', 'українська')
    r2 = Restaurant('Napoli', 'італійська')
    r3 = Restaurant('Sakura', 'японська')
    for r in (r1, r2, r3):
        r.describe_restaurant()

    print("Обслужено:", restaurant.number_served)
    restaurant.number_served = 5
    print("Обслужено:", restaurant.number_served)

    restaurant.set_number_served(20)
    print("Обслужено:", restaurant.number_served)

    restaurant.increment_number_served(35)
    print("Обслужено:", restaurant.number_served)

    stand = IceCreamStand('Морозивко')
    stand.flavors = ['ванільне', 'шоколадне', 'полуничне']
    stand.show_flavors()
