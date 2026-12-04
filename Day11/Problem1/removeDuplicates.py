numbers = [1, 1, 1, 2, 3, 3, 4]
result = []
if numbers:
    result = [numbers[0]]
left = 0

for right in range(1, len(numbers)):
    if numbers[right] != numbers[left]:
        result.append(numbers[right])
        left = right

print(result)
