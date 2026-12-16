def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    else:
        i = 1
        sum = 0
        while i < number:
            if number % i ==0:
                sum += i
            i +=1
        if sum < number:
            return "deficient"
        return "perfect" if sum ==number else "abundant"
            