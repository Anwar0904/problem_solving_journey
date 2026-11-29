numbers = [1, 2, 3, 5, 5, 5, 5]
target = 10

seen = {}
indexes = []

for index, current_number in enumerate(numbers):
    required_number = target - current_number

    if required_number in seen:
        indexes.append(seen[required_number])
        indexes.append(index)
        break

    seen[current_number] = index

if indexes:
    print(indexes)
else:
    print("Pair not found")
