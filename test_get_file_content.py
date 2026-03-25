from functions.get_file_content import get_file_content
from config import FILE_CHAR_LIMIT

#lorem ipsum test

result = get_file_content("calculator", "lorem.txt")
print(len(result)) #better to print a small number than 20,000 characters.
print(result.endswith(f"truncated at {FILE_CHAR_LIMIT} characters]"))

#broad tests

print('Result for \'main.py\' file:')
print(f'{get_file_content("calculator", "main.py")}')

print('Result for \'pkg/calculator.py\' file:')
print(f'{get_file_content("calculator", "pkg/calculator.py")}')

print('Result for \'/bin/cat\' file:')
print(f'{get_file_content("calculator", "/bin/cat")}') #should return error string (outside "calculator" working directory)

print('Result for \'pkg/does_not_exist.py\' file:')
print(f'{get_file_content("calculator", "pkg/does_not_exist.py")}') #should return error string (file doesn't exist...)