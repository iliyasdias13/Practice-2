numbers = [3, 7, -1, 5]
i = 0

while i < len(numbers):
    if numbers[i] < 0:
        break
    print(numbers[i])
    i += 1
