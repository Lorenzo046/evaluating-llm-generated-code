```
import hashlib

def string_to_md5(text):
    if text == '':
        return None
    else:
        return hashlib.md5(text.encode()).hexdigest()
```
Explanation:

The `hashlib` module provides a function called `md5` that takes a string as input and returns its MD5 hash equivalent as a hexadecimal string. The `hexdigest()` method is used to convert the hash to a hexadecimal string.

In the function `string_to_md5`, we first check if the input string is an empty string. If it is, we return `None` instead of computing the MD5 hash. Otherwise, we compute the MD5 hash of the input string using the `md5` function and return the resulting hexadecimal string using the `hexdigest()` method.

The function is tested using the `doctest` module, which checks that the output of the function matches the expected output for a given input. In this case, the input is a string 'Hello world', and the expected output is the MD5 hash of that string, which is '3e25960a79dbc69b674cd4ec67a72c62'.