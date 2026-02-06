import random

#write a function that adds 10 random numbers

sum_sum = 0
for i in range(10):
    num = random.randint(1, 100)
    sum_sum += num
print(sum_sum)
