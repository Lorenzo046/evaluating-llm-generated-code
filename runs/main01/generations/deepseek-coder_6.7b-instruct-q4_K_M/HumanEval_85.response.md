Here is a Python script that solves the problem:

```python
def add(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..

    Examples:
        add([4, 2, 6, 7]) ==> returns 2
    """
    return sum(lst[i] for i in range(1, len(lst), 2) if lst[i] % 2 == 0)

# Test the function
print(add([4, 2, 6, 7]))  # Output: 2
```

This script defines a function `add` that takes a list of integers `lst` as input. It then uses a generator expression to iterate over the elements of `lst` at odd indices (using `range(1, len(lst), 2)`), checks if each element is even (using `if lst[i] % 2 == 0`), and adds them to a running total. The `sum` function then returns this total.

The test at the end of the script demonstrates how to use this function with the example provided in the problem statement.
