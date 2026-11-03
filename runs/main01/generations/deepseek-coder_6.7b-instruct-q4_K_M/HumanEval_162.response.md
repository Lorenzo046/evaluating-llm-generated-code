Here is a Python script that solves the problem:

```python
import hashlib

def string_to_md5(text):
    """
    Given a string 'text', return its md5 hash equivalent string.
    If 'text' is an empty string, return None.

    >>> string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'
    """
    if text == "":
        return None
    else:
        return hashlib.md5(text.encode()).hexdigest()

# Test the function
print(string_to_md5('Hello world'))
```

This script uses the hashlib library to generate the md5 hash of the input string. If the input string is empty, it returns None.
