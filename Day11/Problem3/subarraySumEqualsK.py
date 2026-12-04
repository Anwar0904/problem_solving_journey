numbers = [1, 1, 1]
k = 2

# Test 1
# numbers = [2, 1, 1]
# k = 2
# Expected: 2

# Test 2
# numbers = [1, -1, 0]
# k = 0
# Expected: 3

# Test 3
# numbers = [1, 2, 3]
# k = 7
# Expected: 0

# Expected output: 2
result = 0
count = 0
current_sum = 0

for start in range(len(numbers)):
    current_sum = numbers[start]
    if current_sum == k:
        result += 1
    for end in range(start + 1, len(numbers)):
        current_sum += numbers[end]

        if current_sum == k:
            result += 1


print(result)
