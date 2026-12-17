total = 0

with open("numbers.txt", "r") as f:
    for line in f:
        if line.strip():
            total += int(line)

print("Сума:", total)

with open("sum_numbers.txt", "w") as f:
    f.write(str(total))
