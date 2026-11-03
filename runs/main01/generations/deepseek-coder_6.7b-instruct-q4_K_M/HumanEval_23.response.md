Here is a Python script that solves the problem:

```python
def strlen(string: str) -> int:
    """ Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    return len(string)

# Test cases
print(strlen(''))  # Expected output: 0
print(strlen('abc'))  # Expected output: 3
```

This script defines a function `strlen` that takes a string as input and returns its length. The function uses the built-in `len` function to calculate the length of the string. The function is then tested with two test cases: an empty string and the string 'abc'.
