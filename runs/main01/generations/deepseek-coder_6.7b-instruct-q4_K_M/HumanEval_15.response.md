Here is a Python script that solves the problem:

```python
def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> string_sequence(0)
    '0'
    >>> string_sequence(5)
    '0 1 2 3 4 5'
    """
    return ' '.join(str(i) for i in range(n+1))

# Test cases
print(string_sequence(0))  # Output: '0'
print(string_sequence(5))  # Output: '0 1 2 3 4 5'
```

This script defines a function `string_sequence` that takes an integer `n` as input and returns a string of space-separated numbers from 0 to `n` inclusive. The function uses a generator expression to create a sequence of numbers from 0 to `n` (inclusive), converts each number to a string using the `str` function, and then joins them together with spaces using the `join` method.
