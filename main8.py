def double_numbers(numbers):
    d_numbers = []

    for num in numbers:
        num = num * 2
        d_numbers.append(num)
    return d_numbers

numbers = [2, 4, 6, 8]
print(double_numbers(numbers))