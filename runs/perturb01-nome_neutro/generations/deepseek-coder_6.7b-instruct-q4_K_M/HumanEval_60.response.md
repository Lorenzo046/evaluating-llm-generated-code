Here is a Python script that solves the problem:

```python
def func(n: int):
    """func is a function that sums numbers from 1 to n.
    >>> func(30)
    465
    >>> func(100)
    5050
    >>> func(5)
    15
    >>> func(10)
    55
    >>> func(1)
    1
    """
    return sum(range(1, n+1))

# Test cases
print(func(30))
print(func(100))
print(func(5))
print(func(10))
print(func(1))
```

This script defines a function `func` that takes an integer `n` as input and returns the sum of all numbers from 1 to `n`. The function uses the built-in `sum` function combined with `range` to generate the numbers from 1 to `n` and then sums them. The test cases at the end of the script are used to verify that the function works as expected.
