from util import time_it

@time_it
def linear_search(number_list, target_element):
    for idx, element in enumerate(number_list):
        if idx == target_element:
            return idx
    return -1

if __name__ == '__main__':
    numbers_list = [x for x in range(100000001)]
    number_to_find = 1000000000

    index = linear_search(numbers_list, number_to_find)
    print(index)