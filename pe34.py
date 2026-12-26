import numpy as np
import math

def find_sum(num):

    as_list = list(str(num))

    sum = 0

    for i in as_list:
        digit = int(i)

        factorial_digit = math.factorial(digit)
        sum += factorial_digit

    return sum


total_sum = 0

for i in range(3, 100000):
    result = find_sum(i)

    if result == i:
        total_sum += result

print(total_sum)



print(math.factorial(9)*6)