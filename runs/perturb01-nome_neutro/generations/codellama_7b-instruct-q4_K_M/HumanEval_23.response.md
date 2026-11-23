
Here is a self-contained Python script that solves the problem:
```
def func(string: str) -> int:
    """ Return length of given string
    >>> func('')
    0
    >>> func('abc')
    3
    """
    return len(string)
```
Explanation:

* The `func` function takes a string as input and returns its length.
* The function uses the built-in `len` function to calculate the length of the string.
* The function is defined with a type hint for the input string, which is a `str`.
* The function is tested with two examples, an empty string and a non-empty string, to ensure that it works correctly.

Note: The `>>>` symbol is used to indicate a prompt in the documentation string of the function. It is not part of the actual function definition.