def linear_search_recursion(array, target, i=0):

    if i == len(array):
        return -1
    elif array[i] == target:
        return i
    else:
        return linear_search_recursion(array, target, i+1)


if __name__ == '__main__':
    numbers = [13, 2, 49, 8, 31, 5, 20, 8]  # unsorted, 8 appears twice
    print('list:', numbers)

    print('\n===== Target found =====')
    print('13 ->', linear_search_recursion(numbers, 13))   # 0 (first element)
    print('31 ->', linear_search_recursion(numbers, 31))   # 4 (middle)
    print('20 ->', linear_search_recursion(numbers, 20))   # 6 (second to last)

    print('\n===== Duplicates: the first occurrence is returned =====')
    print('8  ->', linear_search_recursion(numbers, 8))    # 3 (not 7)

    print('\n===== Target not found =====')
    print('99 ->', linear_search_recursion(numbers, 99))   # -1
    print('0  ->', linear_search_recursion(numbers, 0))    # -1

    print('\n===== Corner cases =====')
    print('empty list    ->', linear_search_recursion([], 5))        # -1
    print('one element   ->', linear_search_recursion([7], 7))       # 0
    print('one, missing  ->', linear_search_recursion([7], 3))       # -1
    print('strings       ->', linear_search_recursion(['a', 'b', 'c'], 'c'))  # 2
    print('last element  ->', linear_search_recursion([4, 4, 9], 9))  # 2

    print('\n===== Starting from a later index i =====')
    # skip the first 8 at index 3, so the second one at index 7 is found
    print(linear_search_recursion(numbers, 8, 4))           # 7
    # 13 is only at index 0, so starting at 1 finds nothing
    print(linear_search_recursion(numbers, 13, 1))          # -1