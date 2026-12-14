# I modified the code so it checks if the list is empty it creates a list
def add(item, bucket= None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
print(add(1))
print(add(2))
print(add(3))
