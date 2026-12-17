import csv
import os
import glob

# 2) Читаємо painters.csv у змінну painters і виводимо її
with open("painters.csv", "r") as f:
    reader = csv.DictReader(f, skipinitialspace=True)
    painters = list(reader)

print(painters)

# 3) Створюємо imdb.csv зі списку словників
imdb = [
    {
        'title': 'Lord of the Rings: Two towers',
        'year': 2002,
        'rating': 8.7},
    {
        'title': 'Matrix',
        'year': 1999,
        'rating': 8.7},
    {
        'title': 'Interstellar',
        'year': 2014,
        'rating': 8.5},
    {
        'title': 'Back to the Future',
        'year': 1985,
        'rating': 8.5},
    {
        'title': 'Logan: Wolverine',
        'year': 2017,
        'rating': 8.1}
]

with open("imdb.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=['title', 'year', 'rating'])
    writer.writeheader()
    writer.writerows(imdb)

# 4) Повний шлях і список файлів поточного каталогу
print("Повний шлях:", os.getcwd())
print("Список файлів:", os.listdir())

# 5) Розмір файлу в байтах
print("Розмір painters.csv:", os.path.getsize("painters.csv"), "байт")

# 6) Пошук файлів за шаблоном (усі файли з розширенням .csv)
print("Знайдені файли:", glob.glob("*.csv"))
