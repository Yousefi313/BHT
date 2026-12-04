#  In this code, we implement linear search using recursion

# linear_search without recursion
# def linear_search(array, target):
#     for i, element in enumerate(array):
#         if element == target:
#             return i
#     return -1



def linear_search_recursion(array, target, i=0):

    if i == len(array):
        return -1
    elif array[i] == target:
        return i
    else:
        return linear_search_recursion(array, target, i+1)


sorted_numbers = [2, 5, 8, 13, 15, 20, 26, 31, 49]
print(linear_search_recursion(sorted_numbers, 31))

# elif target not in array: # Python searches it for you. It's not using the algorithm
#     return "not found"
