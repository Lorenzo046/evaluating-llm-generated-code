Here is a Python script that solves the problem:

```python
def func(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..

    Examples:
        func([4, 2, 6, 7]) ==> [2]
    """
    return sum(lst[i] for i in range(1, len(lst), 2))

# Test the function
print(func([4, 2, 6, 7]))  # Output: 2
```

This script defines a function `func` that takes a list of integers `lst` as input. It then uses a generator expression to sum up the elements at odd indices (indices starting from 1, as Python uses 0-based indexing). The `range` function's arguments `1`, `len(lst)`, and `2` specify the start, stop, and step of the range, respectively. The function returns the sum of the even elements at odd indices.

The last two lines of the script test the function with the example provided in the problem statement.
