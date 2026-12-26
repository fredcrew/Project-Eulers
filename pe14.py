largest_count = 0
largest_count_number = 0

cache = {1: 0}

for i in range(1, 1000000):

    n = i
    count = 0

    while n not in cache:

        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

        count += 1


    steps = count + cache[n]
    cache[i] = steps 

    if steps > largest_count:
        largest_count = steps
        largest_count_number = i


print(largest_count)
print(largest_count_number)