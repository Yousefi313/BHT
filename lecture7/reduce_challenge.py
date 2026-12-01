#  Print the sum of prime numbers from 100 to 400
from functools import reduce

# 0 is the starting value for sum, for multiplication use 1
# total = reduce(lambda , ,0)

total = sum(i for i in range(100, 401) if i % 2 == 0)
print(total)

print([(x,y) for x in range(4) for y in range(4)])

print([(x, y) for x in range(2) for y in range(3)])
