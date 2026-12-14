# The below generator prints even nums of a list and when it reaches an odd number
# The program stops

def take_evens_until_odd(iterable):
    for item in iterable:
        if item % 2 != 0:
            # Stop generating values entirely when an odd number appears
            break
        # Yield the current even number and pause until the next one is requested
        yield item

# Using the generator
my_list = [4, 8, 15, 16, 23, 42]

for num in take_evens_until_odd(my_list):
    print(num)