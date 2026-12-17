with open("input.txt", "r") as f:
    for line in f:
        words = line.split()
        if len(words) > 1:
            words[0], words[-1] = words[-1], words[0]
        print(" ".join(words))
