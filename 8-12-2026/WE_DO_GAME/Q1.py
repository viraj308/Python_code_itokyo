for i in range(41):
    for j in range(153):
        if i == 0 or i == 40:
            print("-", end="")
        elif j == 0 or j == 90 or j == 110 or j == 125 or j == 152:
            print("|", end="")
        else:
            print(" ", end="")
