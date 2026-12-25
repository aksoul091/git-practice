def calculate_average(numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


marks = [80, 75, 90, 85]

print("Average:", calculate_average(marks))