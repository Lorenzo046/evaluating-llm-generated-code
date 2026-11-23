Here is a Python script that solves the problem:

```python
def func(txt):
    if not txt:
        return False
    last_char = txt[-1]
    if last_char.isalpha():
        if len(txt) == 1:
            return True
        elif txt[-2] == ' ':
            return True
    return False

# Test cases
print(func("apple pie"))  # ➞ False
print(func("apple pi e"))  # ➞ True
print(func("apple pi e "))  # ➞ False
print(func(""))  # ➞ False
```

This script works by checking if the last character of the string is an alphabetical character. If it is, it then checks if the string is of length 1 or if the second to last character is a space, indicating that the last character is not part of a word. If both conditions are met, the function returns True; otherwise, it returns False.
