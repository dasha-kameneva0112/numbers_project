print("number_lib")

def sum_digits(number):
    summ = 0
    for digit in str(number):
        summ += int(digit)
    return summ
