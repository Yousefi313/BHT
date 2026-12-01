# def change(lst):
#     lst.append(1)
#     lst = [99]  # assignment creates another list
#     lst.append(2)  # element 2 is added into the new list
#
# nums = [0]
# change(nums)
# print(nums)


# def add_to_list(lst=None):  # Bad Coding
#     for i in range(10):
#         lst.append(i)
#     print(lst)


# def add_to_list(lst=None):
#     if lst is None:
#         lst = []
#     print([x for x in range(10)])  # Bad habits, because list comprehension creates a new list rather than mutating.

def add_to_list(lst=None):
    if lst is None:
        print("a new list is created inside the method")
        lst = []

    # print("the inserted list is getting modified.")
    for i in range(1,11):
        lst.append(i)
    return lst



# print(add_to_list())
nums = [100, 200]
print(add_to_list(nums))

