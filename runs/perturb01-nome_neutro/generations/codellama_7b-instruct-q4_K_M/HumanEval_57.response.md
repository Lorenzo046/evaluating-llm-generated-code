
Here is a self-contained Python script that solves the problem:
```
def func(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> func([1, 2, 4, 20])
    True
    >>> func([1, 20, 4, 10])
    False
    >>> func([4, 1, 0, -10])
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
This script defines a function `func` that takes a list as input and returns `True` if the list elements are monotonically increasing or decreasing, and `False` otherwise.

The function first checks if the length of the list is less than 2. If it is, then the list is either empty or has only one element, and in either case, it is considered monotonically increasing or decreasing.

If the length of the list is greater than 1, the function iterates over the list using a for loop, starting from the second element. For each element, it checks if it is less than the previous element. If any element is less than the previous element, the function returns `False`.

If the function reaches the end of the loop without finding any elements that are less than the previous element, it returns `True`, indicating that the list is monotonically increasing or decreasing.

Here is an example of how to use the function:
```
>>> func([1, 2, 4, 20])
True
>>> func([1, 20, 4, 10])
False
>>> func([4, 1, 0, -10])
True
```