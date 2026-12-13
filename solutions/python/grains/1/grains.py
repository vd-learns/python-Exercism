def square(number):
    if not (number >= 1 and number <=64):
        raise ValueError("square must be between 1 and 64")
    return (2 ** (number-1))


def total():
    n = 0
    total_value = 0
    for n in range(64):
        total_value = total_value + (2 ** n)
    return total_value


""" Simplified Solution"""
def square(number):
    if not 1 <= number <= 64:
        raise ValueError("square must be between 1 and 64")

    return 2 ** (number - 1)


def total():
    return 2 ** 64 - 1

