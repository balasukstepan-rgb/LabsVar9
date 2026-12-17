# Напишіть клас LowerUp , який має як мінімум два методи: перший -
 # отримати рядок з вводу консолі, другий - друкувати рядок у верхньому регістрі.
class LowerUp:
    def __init__(self):
        self.text = ""

    def get_string(self):
        self.text = input("Введіть рядок: ")

    def print_string(self):
        print(self.text.upper())


obj = LowerUp()
obj.get_string()
obj.print_string()
