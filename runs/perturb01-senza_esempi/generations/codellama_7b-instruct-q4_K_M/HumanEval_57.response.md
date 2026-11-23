
Here is a self-contained Python script that solves the problem:
```
def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    """
    if len(l) < 2:
        return True
    for i in range(1, len(l)):
        if l[i] < l[i-1]:
            return False
    return True
```
Explanation:

The function `monotonic` takes a list `l` as input and returns `True` if the elements of the list are monotonically increasing or decreasing.

The function first checks if the length of the list is less than or equal to 1. If it is, then the list is trivially monotonic, so the function returns `True`.

Otherwise, the function iterates over the list using a for loop, starting from the second element. For each element `i` in the list, the function checks if `l[i]` is less than `l[i-1]`. If this is the case, then the list is not monotonic, so the function returns `False`.

If the loop completes without returning `False`, then the list is monotonic, so the function returns `True`.

Note that this function assumes that the list is a sequence of numbers. If the list contains other types of elements, such as strings or dictionaries, then the function may not work correctly.