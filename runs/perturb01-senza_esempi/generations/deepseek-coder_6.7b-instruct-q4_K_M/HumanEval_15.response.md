Here is a Python script that solves the problem:

```python
def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    """
    return ' '.join(str(i) for i in range(n+1))

# Test the function
print(string_sequence(10))
```

This script defines a function `string_sequence` that takes an integer `n` as input and returns a string containing space-delimited numbers starting from 0 up to `n` inclusive. The function uses a generator expression to create a sequence of numbers from 0 to `n` (inclusive), converts each number to a string using the `str` function, and then joins these strings together with spaces using the `join` method.

The last line of the script tests the function with `n` equal to 10, and prints the resulting string.
