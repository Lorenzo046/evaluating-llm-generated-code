Here is a Python script that solves the problem:

```python
def func(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> func(0)
    '0'
    >>> func(5)
    '0 1 2 3 4 5'
    """
    return ' '.join(str(i) for i in range(n+1))

# Test cases
print(func(0))  # Output: '0'
print(func(5))  # Output: '0 1 2 3 4 5'
```

This script defines a function `func` that takes an integer `n` as input and returns a string of space-separated numbers from 0 to `n` inclusive. The function uses a generator expression to create a sequence of numbers from 0 to `n` (inclusive), converts each number to a string using the `str` function, and then joins these strings together with spaces using the `join` method.

The test cases at the end of the script demonstrate that the function works as expected.
