def is_armstrong_number(number):
    number_of_digits = len(str(number))
    sum_of_digits = 0
    for i in list(str(number)):
        sum_of_digits = sum_of_digits + (int(i) ** number_of_digits)

    if sum_of_digits == number:
        return True
    else:
        return False


""" Simplified Solution below """
def is_armstrong_number(number):
    digits = str(number)
    power = len(digits)

    return sum(int(digit) ** power for digit in digits) == number
        
