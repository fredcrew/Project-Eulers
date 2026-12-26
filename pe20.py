import math

value = math.factorial(100)

value = str(value)

ls = list(value)

ls = [int(val) for val in ls]

sm = sum(ls)

print(sm)