import numpy as np

def isPrime(num):
    for i in range(2, int(np.sqrt(num)) + 1):
        if (num % i == 0):
            return False
    return True

current_sum = 2

for num in range(3, 2000000, 2):
    if isPrime(num):
        current_sum += num

print(current_sum)

