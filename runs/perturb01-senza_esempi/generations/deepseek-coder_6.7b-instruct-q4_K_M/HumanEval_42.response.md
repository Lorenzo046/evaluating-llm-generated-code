Here is a Python script that solves the problem:

```python
def incr_list(l: list):
    """Return list with elements incremented by 1.
    """
    return [i+1 for i in l]

# Test the function
print(incr_list([1, 2, 3, 4, 5]))  # Output: [2, 3, 4, 5, 6]
```

This script defines a function `incr_list` that takes a list `l` as input and returns a new list where each element is incremented by 1. The function uses a list comprehension to achieve this. The test at the end of the script demonstrates how to use the function.
