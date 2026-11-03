Here is a Python script that solves the problem:

```python
def unique(l: list):
    """Return sorted unique elements in a list
    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    return sorted(set(l))

# Test the function
print(unique([5, 3, 5, 2, 3, 3, 9, 0, 123]))
```

This script defines a function `unique` that takes a list `l` as input and returns a new list that contains the unique elements of `l`, sorted in ascending order. The function uses the built-in `set` data type in Python, which automatically removes duplicates from a list. The `sorted` function is then used to sort the elements of the set in ascending order.

The last line of the script tests the `unique` function with the list `[5, 3, 5, 2, 3, 3, 9, 0, 123]` and prints the result.
