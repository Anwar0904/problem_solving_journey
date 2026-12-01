numbers = [1, 3, 5, 7, 9, 11]
target = 1

# Expected: 0
left = 0
right = len(numbers) - 1
result = -1

while left <= right:
    middle = (left + right) // 2
    if target == numbers[middle]:
        result = middle
        break
    elif target < numbers[middle]:
        right = middle - 1
    elif target > numbers[middle]:
        left = middle + 1

if result != -1:
    print("Element found at index: ", result)
else:
    print("Element not found")
