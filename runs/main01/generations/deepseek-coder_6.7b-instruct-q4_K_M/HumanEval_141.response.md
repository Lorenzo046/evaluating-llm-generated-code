Here is a Python script that solves the problem:

```python
import re

def file_name_check(file_name):
    # Check if there are more than three digits in the file's name
    if len(re.findall(r'\d', file_name)) > 3:
        return 'No'
    # Check if the file's name contains exactly one dot
    if file_name.count('.') != 1:
        return 'No'
    # Check if the substring before the dot is not empty and starts with a letter
    if not re.match(r'^[a-zA-Z]\D*', file_name.split('.')[0]):
        return 'No'
    # Check if the substring after the dot is one of these: ['txt', 'exe', 'dll']
    if file_name.split('.')[1] not in ['txt', 'exe', 'dll']:
        return 'No'
    return 'Yes'

# Test cases
print(file_name_check("example.txt"))  # => 'Yes'
print(file_name_check("1example.dll"))  # => 'No'
print(file_name_check("ex.ample.txt"))  # => 'No'
print(file_name_check("ex123.dll"))  # => 'Yes'
```

This script uses regular expressions to check the conditions of the file's name. The `re.findall` function is used to find all the digits in the file's name, and the `len` function is used to count the number of digits. The `file_name.count('.')` function is used to count the number of dots in the file's name. The `re.match` function is used to check if the substring before the dot starts with a letter. The `file_name.split('.')[1]` function is used to get the substring after the dot.
