import os

# 1. Копіюємо дані з першого файлу у другий
with open("text1.txt", "r", encoding="utf-8") as f1:
    data = f1.read()

with open("text2.txt", "w", encoding="utf-8") as f2:
    f2.write(data)

# 2. Зчитуємо дані з другого файлу і виводимо на екран
with open("text2.txt", "r", encoding="utf-8") as f2:
    print(f2.read())

os.remove("text1.txt")
