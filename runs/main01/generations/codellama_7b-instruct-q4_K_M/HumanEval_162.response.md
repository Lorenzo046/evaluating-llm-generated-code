
Here is a self-contained Python script that solves the problem:
```
import hashlib

def string_to_md5(text):
    """
    Given a string 'text', return its md5 hash equivalent string.
    If 'text' is an empty string, return None.
    """
    if text == '':
        return None
    else:
        return hashlib.md5(text.encode('utf-8')).hexdigest()
```
Explanation:

The `hashlib` module provides a function called `md5` that takes a string as input and returns its MD5 hash equivalent as a hexadecimal string. The `hexdigest` method is used to get the hexadecimal representation of the hash.

The `encode` method is used to convert the string to a byte string, which is required as input for the `md5` function.

The `if` statement is used to check if the input string is an empty string, and if so, return `None`. Otherwise, return the MD5 hash equivalent of the input string.