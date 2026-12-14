# user_num = 43
#
#
# def fizz_buzz(num):
#     if num % 3 == 0 and num % 5 == 0:
#         print("FizzBuzz")
#     elif num % 3 == 0:
#         print("Fizz")
#     elif num % 5 == 0:
#         print("Buzz")
#     else:
#         print(num)
#
# num_list = list(range(1, 31))
#
# for i in num_list:
#     fizz_buzz(i)


my_list = [4, 8, 15, 16, 23, 42]

start_index = 0

while start_index < len(my_list):
    # 1. Grab the current element
    current_item = my_list[start_index]

    # 2. Increment the index FIRST so we never get trapped by a 'continue' statement
    start_index += 1

    # 3. If it's odd, skip printing and mve to the next iteration
    if not current_item % 2 == 0:
        continue

    # 4. Print the even number
    print(current_item)













