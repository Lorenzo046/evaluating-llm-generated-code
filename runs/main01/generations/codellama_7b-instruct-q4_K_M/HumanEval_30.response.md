
Here is a self-contained Python script that solves the problem:
```
def get_positive(l: list):
    """Return only positive numbers in the list.
    >>> get_positive([-1, 2, -4, 5, 6])
    [2, 5, 6]
    >>> get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    [5, 3, 2, 3, 9, 123, 1]
    """
    return [x for x in l if x > 0]
```
This script defines a function `get_positive` that takes a list of numbers as input and returns a new list containing only the positive numbers from the input list. The function uses a list comprehension to iterate over the input list and filter out the negative numbers.