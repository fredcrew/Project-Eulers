def factors(num):
    sum = 1
    for i in range(2, int((num / 3))):
        if (num % i == 0):
            sum += i

    if (num % 2 == 0):
        sum += num / 2
                
    return sum

ls = {}

pairs_sum = 0

for i in range(9999, 0, -1):
    result = int(factors(i))

    ls[i] = result

    if result in ls.keys():
        if ls[result] == i and (not result == i):
            pairs_sum += (i + result)
            del ls[result]
            print(result, i)
            if i in ls:  
                del ls[i]

print('total', pairs_sum)
