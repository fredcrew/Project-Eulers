import numpy as np


def is_prime(num):

    for i in range(2, int(np.sqrt(num) + 1)):

        if (num % i == 0):
            return False

    return True


def test_numer(num):
    number_list_forward = list(str(num))
    number_list_backward = list(str(num))
    number_list_backward[0] = str(num)

    for i in range(1, len(number_list_forward)):
        number_list_forward[i] = number_list_forward[i-1] + number_list_forward[i]

    for i in range(1, len(number_list_backward) - 1):
            number_list_backward[i] = number_list_backward[i-1][1:] 

    number_list_forward = [int(x) for x in number_list_forward]
    number_list_backward = [int(x) for x in number_list_backward]

    result1 = is_prime(num)

    if (result1 == False):
        return 0

    for i in number_list_forward:
         if i == 1:
              return 0
         result2 = is_prime(i)
         if (result2 == False):
              return 0

    for j in number_list_backward:
         if j == 1:
              return 0
         result3 = is_prime(j)
         if (result3 == False):
              return 0

    return num


total_found = 0
sum = 0
current = 11

while total_found < 11:
     result = test_numer(current)
     if (not result == 0):
          sum += result
          total_found += 1

     current += 2


print('Current number:', current)
print('total found:', total_found)  
print('sum:', sum)
