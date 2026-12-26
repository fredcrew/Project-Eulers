import numpy as np


values = np.arange(2, 101, 1)

#a^b

final_array = []

for a in values:
    for b in values:

        result = int(a)**int(b)
        if result not in final_array:
            final_array.append(result)



print(len(final_array))
