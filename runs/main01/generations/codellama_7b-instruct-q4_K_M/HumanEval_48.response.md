
Here is a self-contained Python script that solves the problem:
```
def is_palindrome(text: str):
    """
    Checks if given string is a palindrome
    >>> is_palindrome('')
    True
    >>> is_palindrome('aba')
    True
    >>> is_palindrome('aaaaa')
    True
    >>> is_palindrome('zbcd')
    False
    """
    return text == text[::-1]
```
This script defines a function `is_palindrome` that takes a string as input and returns `True` if the string is a palindrome, and `False` otherwise. The function uses the slicing notation `text[::-1]` to get the reverse of the string, and then checks if the original string is equal to the reversed string using the `==` operator.

The script also includes some doctests to demonstrate the functionality of the function.