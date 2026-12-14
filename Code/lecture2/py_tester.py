# ac_temp = 34
#
# while ac_temp < 22:
#     print("Lowering")
# ac_temp  -= 1.6

# num = 20
# while num != 10:
#     print(num)
#     num -= 1

raw_condition = None

# condition = True if raw_condition.title() == 'True' else False
#
# print(f"{condition}: {type(condition)}")
#
# print(str(None))
# print(type(str(None)))


# Safely check if it's a string and matches 'true' case-insensitively
condition = True if isinstance(raw_condition, str) and raw_condition.lower() == 'true' else False

print(f"{condition}: {type(condition)}")
# Output: False: <class 'bool'>