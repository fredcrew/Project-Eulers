import numpy as np
from itertools import combinations_with_replacement


def find_divisors_sum(num):

    divisors = []

    for i in range(1, int(np.sqrt(num)) + 1):
        if (num % i == 0):
            divisors.append(i)

            t = int(num / i)

            if not t == num and not t in divisors:
             divisors.append(int(num / i))

    return np.sum(divisors)

abundant_numbers = []

for i in range(1, 28124):

   sum_divisors = find_divisors_sum(i)

   if (sum_divisors > i):
      abundant_numbers.append(i)


sums_abuns = []

for c in combinations_with_replacement(abundant_numbers, 2):
   s = sum(c)    
   sums_abuns.append(s)

sums_abuns = list(set(sums_abuns))


#what it is
y = np.arange(1, 28124, 1)

result = [x for x in y if x not in sums_abuns]
print(sum(result))