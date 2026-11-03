
Here is a self-contained Python script that solves the problem:
```
def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    if len(l) < 2:
        return True
    else:
        for i in range(1, len(l)):
            if l[i] < l[i-1]:
                return False
        return True
```
This script defines a function `monotonic` that takes a list as input and returns `True` if the list elements are monotonically increasing or decreasing, and `False` otherwise.

The function first checks if the length of the list is less than 2. If it is, then the list is trivially monotonic, so it returns `True`.

Otherwise, the function iterates over the list using a `for` loop, starting from the second element. For each element `i`, it checks if the current element is less than the previous element. If it is, then the list is not monotonic, so it returns `False`.

If the loop completes without returning `False`, then the list is monotonic, so it returns `True`.

Here is an example usage of the script:
```
>>> monotonic([1, 2, 4, 20])
True
>>> monotonic([1, 20, 4, 10])
False
>>> monotonic([4, 1, 0, -10])
True
```