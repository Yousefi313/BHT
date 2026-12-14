#  The below code demonstrates the usage of map
qubic_nums = list(map(lambda x, y: x**y, range(5), [3]*5))
print(*qubic_nums)

list1 = [9, 5, 2, 6]
list2 = ['c', 'a', 'd', 'b']
pairs = zip(list1, list2)
sorted_pairs = sorted(pairs)                  # sorts by the first value
list1, list2 = map(list, zip(*sorted_pairs))  # unzip, then convert each tuple → list
# list1 = [2, 5, 6, 9]
# list2 = ['d', 'a', 'b', 'c']
print(list1)
print(list2)