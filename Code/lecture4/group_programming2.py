# Task 2: the keyword version.
# Rewrite Task 1 so that both arguments must be keyword arguments,
# for example repeat_growing(text='ab', n=3).
# Hint: look up what a lone * in the parameter list does: def f(*, text, n).

def repeat_growing(*, text, n):
    last_string = ''
    for i in range(1, n+1):
        last_string = text * i
        print(last_string)
    return f"text: {last_string}, length: {len(last_string)}"

attempt = repeat_growing(text='Hassan', n=5)
print(attempt)