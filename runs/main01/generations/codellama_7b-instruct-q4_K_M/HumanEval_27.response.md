
Here is a self-contained Python script that solves the problem:
```
def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return string.swapcase()
```
Explanation:

The `swapcase()` method of a string returns a new string with the case of each character flipped. For example, the string `'Hello'` would become `'hELLO'`.

The `-> str` part of the function signature indicates that the function returns a string.

The `>>>` part of the function signature indicates that the function is a doctest, which is a way to write examples of how to use the function in a way that can be tested automatically.

The `flip_case('Hello')` part of the function signature is an example of how to use the function.