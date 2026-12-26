import numpy as np


n = 2000
phi = (1 + np.sqrt(5)) / 2

ar = [0, 1]

digits = 0
n = 1

while digits < 1000:
    new = ar[1] + ar[0]

    digits_new = len(list(str(new)))

    n += 1

    if digits_new > digits:
        digits = digits_new

    ar[0] = ar[1]
    ar[1] = new



print(digits)

print(n)