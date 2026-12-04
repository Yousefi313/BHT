#  In this code, we implement binary search using recursion

# def binary_search(array, target):
#     low, high = 0, len(array) - 1
#
#     while low <= high:
#         middle = (low + high) // 2  # floor division
#
#         if target < array[middle]:
#             high = middle - 1
#         elif array[middle] < target:
#             low = middle + 1
#         else:
#             return middle
#
#     return -1


def binary_search(array, low, high, target):
    """
    The method returns the index position of target, it returns -1 if it didn't the target in the list.

    :param array: a list of numbers
    :param low: 0
    :param high: len(lst)-1
    :param target: 31
    :return: the index position of target
    """
    if low <= high:
        middle = (low + high) // 2  # floor division

        if target < array[middle]:
            return binary_search(array,low ,middle-1, target)
        elif array[middle] < target:
            return binary_search(array, middle+1, high, target)
        else:
            return middle
    return -1


sorted_numbers = [2, 5, 8, 13, 15, 20, 26, 31, 49]
answer = binary_search(sorted_numbers, 0, len(sorted_numbers)-1, 2)
print(answer)