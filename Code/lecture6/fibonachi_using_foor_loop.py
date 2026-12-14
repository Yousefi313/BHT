#  In below example, we use Fibonacci using for loop
# fibonacci_nums = [0, 1]
# for i in range(2, 35):
#     fibonacci_nums.append(fibonacci_nums[i-2] + fibonacci_nums[i-1])
#
# print(fibonacci_nums)

#  Memoization (top-down): keep the recursion, but save each
#  result in a cache (e.g. a dict) so it's computed only once:
memo = {}
def fib(n):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n-1) + fib(n-2)
    return memo[n]

print(fib(37))
print(memo)