import time
#  The below code is recursion function


def recursion(n):
    if n <= 1:
        return n
    return recursion(n-1) + recursion(n-2)

start = time.perf_counter()
result = recursion(35)
end = time.perf_counter()

elapsed = end - start
print(f"fib(35) = {result}")
print(f"Elapsed time: {elapsed:.4f} seconds")