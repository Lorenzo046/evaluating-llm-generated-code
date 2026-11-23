Sure, here is a Python script that solves the problem:

```python
def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    """
    if len(l) < 2:
        return True
    else:
        return all(l[i] <= l[i + 1] for i in range(len(l) - 1)) or all(l[i] >= l[i + 1] for i in range(len(l) - 1))

# Test cases
print(monotonic([1, 2, 3, 4, 5]))  # True
print(monotonic([5, 4, 3, 2, 1]))  # True
print(monotonic([1, 2, 3, 2, 1]))  # False
print(monotonic([1]))  # True
print(monotonic([]))  # True
```

This script defines a function `monotonic` that takes a list `l` as input. If the list is empty or has only one element, it returns `True` because a list with one or no elements is considered monotonically increasing or decreasing. If the list has more than one element, it checks if all elements in the list are either monotonically increasing or decreasing. If so, it returns `True`, otherwise it returns `False`.
