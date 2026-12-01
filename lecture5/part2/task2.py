#  Write get_item(lst, i) that catches both IndexError and TypeError in one except,
#  and prints the error message using as err.

def get_item(lst, i):
    name = get_item.__name__
    print(f"Function name = {name}")
    try:
        return lst[i]
    except (TypeError, IndexError) as err:
        print(f"The entered value is incorrect ({type(err).__name__}): {err}")
        return None

my_list = [x for x in range(1,11)]
# print(get_item(["a","b","c","d"], "0"))
print(get_item(my_list,11))

print()