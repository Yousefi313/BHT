#  Finding the largest number using reduce() function
from functools import reduce

numbers = [7, 32, 19, 5, 66, -123]
# largest_num = reduce(lambda x, y: x if x > y else y, numbers)
# largest_num = reduce(max, numbers)
# largest_num = max(numbers)
largest_num = reduce(lambda x, y: max(x,y), numbers)
print(largest_num)

#  prints all the local variables
# print(locals())