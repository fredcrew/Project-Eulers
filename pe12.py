import numpy as np
def factors(num):

    count = 0

    for i in range(2, int(np.sqrt(num) + 1)):
        if (num % i == 0):
            count += 1
            if i != num // i:
                count += 1


    return count


largest = 0
triangular_num = 0
prior_number = 1

while (largest <= 500):
    number = triangular_num + prior_number

    facs = factors(number)

    if (facs > largest):
        largest = facs


    triangular_num = number
    prior_number += 1


print(largest)
print(triangular_num)