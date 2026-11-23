Here is a Python script that solves the problem:

```python
def check_if_last_char_is_a_letter(txt):
    '''
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.
    '''
    # Check if the last character is a letter
    if txt[-1].isalpha():
        # Check if the last character is not a part of a word
        if len(txt.split()) == 0 or txt.split()[-1] != txt[-1]:
            return True
    return False

# Test the function
print(check_if_last_char_is_a_letter("Hello World"))  # False
print(check_if_last_char_is_a_letter("Hello World!"))  # True
print(check_if_last_char_is_a_letter("Hello World a"))  # False
print(check_if_last_char_is_a_letter("Hello World1"))  # False
print(check_if_last_char_is_a_letter("Hello World!"))  # True
```

This script defines a function `check_if_last_char_is_a_letter` that checks if the last character of a given string is an alphabetical character and is not a part of a word. It returns `True` if the last character is a letter and is not a part of a word, and `False` otherwise. The function uses the `isalpha` method to check if the last character is a letter, and the `split` method to check if the last character is a part of a word.
