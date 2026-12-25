def calculate_average(numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


marks = [90, 85, 95, 80, 75]

print("Average:", calculate_average(marks))