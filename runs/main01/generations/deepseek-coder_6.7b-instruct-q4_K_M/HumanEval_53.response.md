Here is a self-contained Python script that solves the problem:

```python
def add(x: int, y: int):
    """Add two numbers x and y
    >>> add(2, 3)
    5
    >>> add(5, 7)
    12
    """
    return x + y

# Test cases
print(add(2, 3))  # Expected output: 5
print(add(5, 7))  # Expected output: 12
```

This script defines a function `add` that takes two arguments `x` and `y`, both of which are integers. The function returns the sum of `x` and `y`. The docstring contains two test cases for the function.
