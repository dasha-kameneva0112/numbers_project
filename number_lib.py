print("number_lib")

def sum_digits(number):
    summ = 0
    for digit in str(number):
        summ += int(digit)
    return summ

def max_digit(number):
    max_d = 0
    for digit in str(number):
        max_d = max(max_d, digit)
    return max_d


aaaaaaaaaaaaaaaaaaaaaaa