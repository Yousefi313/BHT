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


def search(array, target):
    """Helper for the tests: search the whole list."""
    return binary_search(array, 0, len(array) - 1, target)


if __name__ == '__main__':
    sorted_numbers = [2, 5, 8, 13, 15, 20, 26, 31, 49]
    print('list:', sorted_numbers)

    print('\n===== Target found =====')
    print('2  ->', search(sorted_numbers, 2))     # 0  (first element)
    print('15 ->', search(sorted_numbers, 15))    # 4  (exact middle)
    print('31 ->', search(sorted_numbers, 31))    # 7  (right half)
    print('5  ->', search(sorted_numbers, 5))     # 1  (left half)
    print('49 ->', search(sorted_numbers, 49))    # 8  (last element)

    print('\n===== Every element is found at its own index =====')
    print(all(search(sorted_numbers, value) == index
              for index, value in enumerate(sorted_numbers)))  # True

    print('\n===== Target not found =====')
    print('1   ->', search(sorted_numbers, 1))    # -1 (smaller than all)
    print('100 ->', search(sorted_numbers, 100))  # -1 (larger than all)
    print('14  ->', search(sorted_numbers, 14))   # -1 (gap in the middle)

    print('\n===== Corner cases =====')
    print('empty list    ->', search([], 5))       # -1
    print('one element   ->', search([7], 7))      # 0
    print('one, missing  ->', search([7], 3))      # -1
    print('two elements  ->', search([3, 9], 9))   # 1
    print('even length   ->', search([1, 3, 5, 7], 1))  # 0
    print('negatives     ->', search([-9, -4, 0, 6], -4))  # 1

    print('\n===== Searching only part of the list (low/high) =====')
    # 31 is at index 7, outside the range 0..4 -> not found
    print(binary_search(sorted_numbers, 0, 4, 31))   # -1
    # 31 inside the range 5..8 -> found
    print(binary_search(sorted_numbers, 5, 8, 31))   # 7