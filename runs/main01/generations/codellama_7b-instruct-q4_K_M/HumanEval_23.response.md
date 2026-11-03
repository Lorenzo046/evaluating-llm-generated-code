
Here is a self-contained Python script that solves the problem:
```
def strlen(string: str) -> int:
    """ Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    return len(string)
```
Explanation:

* The `strlen` function takes a string as input and returns its length as an integer.
* The function uses the built-in `len` function to calculate the length of the string.
* The function is defined with a type hint for the input string, which is a `str`.
* The function is tested with two examples, the empty string and the string `'abc'`, to ensure that it works correctly.

Note: The `>>>` prompts are used to indicate that the function is being tested, and the output is shown below the prompt.