import time

def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {str((end-start)*1000)} milli seconds")
        return result      # pass the function's result back to the caller
    return wrapper         # replace the original function with the wrapper