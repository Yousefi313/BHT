# The below code is optimized version of count_lines(path) in group_programming5.py

def count_lines(path):
    with open(path, 'r', encoding='utf-8') as file:
        # Read all lines, strip them, and filter out any blank lines
        lines = [line.strip() for line in file if line.strip()]

    # Check if the resulting list is empty (falsy)
    if not lines:
        print("File is empty")
        return f"There are 0 lines in {path}"

    # len() counts the lines instantly without needing a manual loop counter
    lines_count = len(lines)

    return f"There are {lines_count} lines in {path}"


line_nums = count_lines('umlauts.txt')
print(line_nums)