words = input().split()

with open("languages.txt", "w") as f:
    for word in words:
        f.write(word + "\n")

with open("languages.txt", "r") as f:
    for line in f:
        print(line.strip())
