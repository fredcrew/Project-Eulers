 
index = {0: 4,
         1: 3,
         2: 3,
         3: 5,
         4: 4,
         5: 4,
         6: 3,
         7: 5,
         8: 5,
         9: 4,
         10: 3,
         11: 6,
         12: 6,
         13: 8,
         14: 8,
         15: 7,
         16: 7,
         17: 9,
         18: 8,
         19: 8,
         20: 6,
         30: 6,
         40: 5,
         50: 5,
         60: 5,
         70: 7,
         80: 6,
         90: 6}

total = 0

for i in range(1, 100):
    string = str(i)

    #two digits
    if (len(string) == 2) and (int(string[0]) > 1):
        total += index[int(string[0] + '0')]
        if int(string[1]) != 0:
            total += index[int(string[1])]
    elif (len(string) == 2) and (int(string[0]) == 1):
            total += index[int(string)]

    if (len(string) == 1):
        total += index[int(string)]

hundred_and = 10
one_thousand = 11

#sum 1 to 9:
to_nine_sum = 0
for i in range(1, 10):
    to_nine_sum += index[i]


total = (total * 10) + (7 * 9 * 100) + (3 * 99 * 9) + one_thousand + (to_nine_sum * 100)

print(total)