# Task 1: the lecture’s group programming exercise.
# Write repeat_growing(text, n). It prints text once, then twice, …, up to n times.
# It returns the last printed string and its length.
# Hint: use range(1, n+1) and text * i. Return two values separated by a comma.

def repeat_growing(text, n):
    last_string = ""
    for i in range(1, n+1):
        last_string = text * i
        print(text * i)
    return f"text: {last_string}, length: {len(last_string)}"

attempt = repeat_growing("Hi", 4)
print(attempt)