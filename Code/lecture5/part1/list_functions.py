#  Let's create a list containing 1 to 50
num_list = [x for x in range(1, 51)]

#  Accessing the list
print(f"list before modification: {num_list}")

#  Muting the list without creating a new list
num_list[:] = [s for s in num_list if s % 7 == 0]

#  Accessing the modified num_list
print(f"list after modification: {num_list}")