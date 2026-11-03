Here is a Python script that solves the problem:

```python
def check_if_last_char_is_a_letter(txt):
    if not txt:
        return False
    last_char = txt[-1]
    if last_char.isalpha():
        if len(txt) == 1 or txt[-2] == ' ':
            return True
    return False

# Test cases
print(check_if_last_char_is_a_letter("apple pie"))  # ➞ False
print(check_if_last_char_is_a_letter("apple pi e"))  # ➞ True
print(check_if_last_char_is_a_letter("apple pi e  "))  # ➞ False
print(check_if_last_char_is_a_letter(""))  # ➞ False
```

This script defines a function `check_if_last_char_is_a_letter` that checks if the last character of a given string is an alphabetical character and is not a part of a word. It does this by checking if the last character is an alphabetical character (using the `isalpha` method), and if it is, it checks if the last character is the only character in the string or if the second to last character is a space, indicating that it is not part of a word. If both conditions are met, the function returns `True`; otherwise, it returns `False`. The function also handles the case where the input string is empty by returning `False`.
