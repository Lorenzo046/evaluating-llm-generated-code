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

# Testing the function
print(check_if_last_char_is_a_letter("apple pie"))  # ➞ False
print(check_if_last_char_is_a_letter("apple pi e"))  # ➞ True
print(check_if_last_char_is_a_letter("apple pi e "))  # ➞ False
print(check_if_last_char_is_a_letter(""))  # ➞ False
```

This script defines a function `check_if_last_char_is_a_letter` that takes a string `txt` as input. It first checks if the string is empty, and if so, returns `False`. Then it gets the last character of the string and checks if it is an alphabetical character. If it is, it checks if it is the last character of the string or if the character before it is a space, indicating that it is not part of a word. If these conditions are met, the function returns `True`; otherwise, it returns `False`.
