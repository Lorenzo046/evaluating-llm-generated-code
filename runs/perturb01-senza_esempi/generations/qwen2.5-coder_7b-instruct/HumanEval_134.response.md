```
python
import re

def check_if_last_char_is_a_letter(txt):
    '''
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.
    '''
    # Regular expression to check if the last character is a standalone letter
    return bool(re.search(r'\b[a-zA-Z]$', txt))

# Test the function
print(check_if_last_char_is_a_letter("hello world a"))  # Expected output: True
print(check_if_last_char_is_a_letter("hello world"))    # Expected output: False
print(check_if_last_char_is_a_letter("hello world!"))   # Expected output: False
print(check_if_last_char_is_a_letter("hello world a ")) # Expected output: False
```