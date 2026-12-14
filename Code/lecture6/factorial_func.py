#  In below code we use factorial
# def factorial(n):
#     if n <= 1:
#         return 1
#     print(n)
#     return n * factorial(n-1)
#
# print(factorial(35))

def factorial(n):
    if n < 0:
        raise ValueError("Negative numbers are not allowed")
    elif n <= 1:
        return 1
    return n * factorial(n-1)

print(factorial(6))