with open('01_file.py', 'r') as f:
    lines = f.readlines()
    reverse_lines = lines[::-1]
    print(reverse_lines)

with open('01_file_r.py', 'x') as f:
    f.writelines(reverse_lines)