# Task 5: file I/O. Read umlauts.txt (it’s in the course project files) with 'WITH' and UTF-8.
# Write a new file animals_upper.txt with one line per animal in UPPERCASE,
# skipping empty lines. Write a function count_lines(path) that returns the number of non-empty lines.
# Hint: if line.strip(): filters out empty lines. When you write, don’t forget the '\n'.
file_name = 'umlauts.txt'
try:
    with open(file_name, encoding='utf-8') as file:
        lines = [x.rstrip() for x in file]
        print(lines)
except FileNotFoundError:
    print(f"Oops! The file '{file_name}' could not be found. Please check the name and try again.")
except PermissionError:
    print("You don't have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

file_name2 = 'animals_upper.txt'

try:
    with open(file_name2, 'w', encoding='utf-8') as file:
        file.write("Cat\n".upper())
        file.write("Dog\n".upper())
        file.write("Bear\n".upper())
        file.write("Amy\n".upper())
except FileNotFoundError:
    print(f"Oops! The file '{file_name}' could not be found. Please check the name and try again.")
except PermissionError:
    print("You don't have permission to write into this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")


# skipping empty lines. Write a function count_lines(path) that returns the number of non-empty lines.
# Hint: if line.strip(): filters out empty lines. When you write, don’t forget the '\n'.

def count_lines(path):
    with open(path, 'r', encoding='utf-8') as file:
        # read(1) reads a single character. If it returns an empty string '', the file is empty.
        content = file.read(1)
        lines_count = 0
        if not content:
            print("File is empty")
        else:
            # Removing empty lines
            lines = [x.rstrip() for x in file if x.strip()]
            for i in lines:
                lines_count += 1

    return f"There are {lines_count} lines in the {path}"

line_nums = count_lines('umlauts.txt')
print(line_nums)









