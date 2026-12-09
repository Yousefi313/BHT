# binary_search_rec doesn't have while loop
def binary_search_rec(number_list, target_element, left_index, right_index):
    if right_index < left_index:
        return -1

    mid_index = (left_index + right_index) // 2
    mid_number = number_list[mid_index]

    if mid_number == target_element:
        return mid_index

    elif mid_number < target_element:
        left_index = mid_index + 1

    else:
        right_index = mid_index - 1

    return binary_search_rec(number_list, target_element, left_index, right_index)

if __name__ == '__main__':
    numbers_list = [x for x in range(101) if x % 2 == 0]
    number_to_find = 67

    index = binary_search_rec(numbers_list, number_to_find, 0, len(numbers_list))
    print(index)