#  Write set_age(age) that raises an exception if age is negative. Which exception type fits best?

def set_age(age):
    """Validate and return a non-negative integer age."""
    # Reject booleans explicitly because `bool` is a subclass of `int` in Python
    # (e.g., True/False would otherwise pass `isinstance(age, int)`).
    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError("Age must be an integer.")

    # Type is valid (`int`), so raise ValueError when the domain value itself is invalid.
    if age < 0:
        raise ValueError("Age cannot be negative.")

    return age

#  isinstance(age, bool) returns only True if the age == True or age == False.
#  It catches only the True of False. For the rest of values it prints False

# print(isinstance(False, bool))
# print(isinstance(25, int))
print(set_age(25))


my_ls = [1,2,3,4,5,6,7,8,9][14] #  It prints from index 1 to 4
print(my_ls)