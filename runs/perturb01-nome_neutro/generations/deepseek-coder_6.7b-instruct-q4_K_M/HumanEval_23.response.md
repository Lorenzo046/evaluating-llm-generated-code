Here is a Python script that solves the problem:

```python
def func(string: str) -> int:
    """ Return length of given string
    >>> func('')
    0
    >>> func('abc')
    3
    """
    return len(string)

# Test cases
print(func(''))  # Expected output: 0
print(func('abc'))  # Expected output: 3
```

This script defines a function `func` that takes a string as input and returns its length. The function is then tested with two test cases: an empty string and the string 'abc'. The expected outputs for these test cases are 0 and 3, respectively.
