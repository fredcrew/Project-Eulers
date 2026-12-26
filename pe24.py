from itertools import permutations
import numpy as np


ar = np.linspace(0, 9, 10)


perm = list(permutations(ar))


p = perm[999999] 

number = int(''.join(str(int(x)) for x in p))

print(number)
