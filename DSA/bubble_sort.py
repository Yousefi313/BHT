# Getting 10 unique random numbers
from random import randint
import random

# numbers = set()
# while len(numbers) < 10:
#     numbers.add(randint(1, 100))
# numbers = list(numbers)
#
# # Sorting the list
# numbers = sorted(numbers)
#
# print(numbers)

def bubble_sort(elements):
    size = len(elements)

    for i in range(size-1):
        swapped = False
        for j in range(size-i-1):
            if elements[j] > elements[j+1]:
                elements[j], elements[j + 1] = elements[j+1], elements[j]
                swapped = True
        if not swapped:
            break

if __name__ == '__main__':
    # Better way
    # numbers = sorted(random.sample(range(1, 100), 10))
    numbers = random.sample(range(1, 100), 5)
    print(f"Before sorting: {numbers}")
    bubble_sort(numbers)
    print(f"After sorting: {numbers}")
