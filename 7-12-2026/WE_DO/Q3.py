numbers = [8, -2, 5, 0, 12]

count = 0
total = 0

for num in numbers:

    if num < 0:
        continue

    if num == 0:
        break

    count += 1
    total += num

print("Accepted:", count)
print("Total:", total)