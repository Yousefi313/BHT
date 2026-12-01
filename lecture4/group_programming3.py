# Task 3: min_max_avg(*numbers).
# Accept any number of numbers and return min, max and average as a tuple.
# If no numbers are given, return None.
# Hint: numbers is a tuple. Check len(numbers) == 0 first.

def min_max_avg(*numbers):
    if len(numbers) == 0:
        return None
    min_num = min(numbers)
    max_num = max(numbers)
    average_num = sum(numbers) / len(numbers)
    return f"min_num: {min_num}, max_num: {max_num}, average_num: {average_num}"

result = min_max_avg(1,2,3,4,5,6,7,8)
print(result)
