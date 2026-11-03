Here is a Python script that solves the problem:

```python
def below_threshold(l: list, t: int):
    """Return True if all numbers in the list l are below threshold t.
    >>> below_threshold([1, 2, 4, 10], 100)
    True
    >>> below_threshold([1, 20, 4, 10], 5)
    False
    """
    for i in l:
        if i >= t:
            return False
    return True

# Test cases
print(below_threshold([1, 2, 4, 10], 100))  # Expected output: True
print(below_threshold([1, 20, 4, 10], 5))   # Expected output: False
```

This script defines a function `below_threshold` that takes a list `l` and a threshold `t`. It iterates over each element in the list and checks if it is greater than or equal to the threshold. If it finds an element that is not below the threshold, it immediately returns `False`. If it doesn't find any such element, it returns `True`.
