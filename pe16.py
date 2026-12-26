number = 2**1000

length = len(str(number))

str_num = str(number)


result = sum(int(str_num[i]) for i in range(0, length))

print(result)