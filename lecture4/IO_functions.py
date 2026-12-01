with open('log_data.txt', encoding='utf-8') as file:
    lines = [x.rstrip() for x in file]    # iterating a file gives you lines

for line in lines:
    print(lines)