def counter(n):
    return n+1
def binary_search(number_list, target_element):
    low = 0
    high = len(number_list) - 1
    mid_index = 0
    step = 0

    while low <= high:
        mid_index = (low + high) // 2
        mid_value = number_list[mid_index]
        step = counter(step)

        if mid_value == target_element:
            print(f"Steps taken: {step}")
            return mid_index
        elif mid_value < target_element:
            low = mid_index + 1
        else:
            high = mid_index - 1

    print(f"Target not found. Steps taken: {step}")
    return -1

if __name__ == '__main__':
    numbers_list = [x for x in range(101)]
    number_to_find = 66

    index = binary_search(numbers_list, number_to_find)
    print(index)