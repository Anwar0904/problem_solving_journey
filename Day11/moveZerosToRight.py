numbers = [4, 0, 5, 0, 2]

i = -1
for index, val in enumerate(numbers):
    if val == 0:
        i = index
        break

if i != -1:
    for j in range(i + 1, len(numbers)):
        if numbers[i] == 0 and numbers[j] != 0:
            numbers[i] = numbers[j]
            numbers[j] = 0
            i += 1

print(numbers)
