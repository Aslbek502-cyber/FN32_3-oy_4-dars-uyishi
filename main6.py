def get_negative_numbers(numbers):
    negative_numbers = []

    for num in numbers:
        if num < 0:
            negative_numbers.append(num)
    return negative_numbers

numbers = [10, -5, 3, -8, 0, -2]
print(get_negative_numbers(numbers))