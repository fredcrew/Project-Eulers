ls = [3, 0, 3, 2, 3, 2, 3, 3, 2, 3, 2, 3]

current_total = 0
current_n = -1
current_sundays = 0

for i in range(0, 100):

    if ((i % 4 == 0) and (i != 0)):
        ls[1] = 1
    else:
        ls[1] = 0

    for j in ls:

        # if ((i % 4 == 0) and ((j == 1) or (j == 0)) and (i != 0)):
        #     current_n += 1

        # if (((i - 1) % 4 == 0) and (i != 1)):
        #     print(i)
        #     current_n += 1

        current_total += j

        value = (current_total - current_n) / 7
        integer = value % 1 == 0

        if integer:
            print(current_total)
            current_sundays += 1


in_1900 = 2

print(current_total)

current_sundays -= in_1900
print(current_sundays)