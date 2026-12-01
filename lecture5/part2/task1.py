#  Write read_int(text) that returns int(text).
#  If that fails, print a message and return None. Use try / except / else / finally.

def read_int(text):
    try:
        value = int(text)
        return value
    except (ValueError, TypeError):
        print("Something went wrong...")
        result = None
    else:
        result = value
    finally:
        print("Finishing attempting to read integer.")
    return result
