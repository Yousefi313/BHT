# Using *args to print the sum of give numbers
def add_nums(*args):
    total = 0
    for arg in args:
        total += arg
    return total

total_sum = add_nums(1,3,4,5)
# print(f"Total: {total_sum}")

# Returning numbers based on **kwargs
def add_nums2(**kwargs):
    print(f"Type of **kwargs: {type(kwargs)}")
    return kwargs

total_sum2 = add_nums2(a=1, b=3, c=4)
print(total_sum2)


# Printing nums using for loop based on **kwargs
def printing_nums(**kwargs):
    for key, value in kwargs.items():
        print(f"key = {key}, value = {value}")

printing_nums(w= 12, g= 15, h= 23)
