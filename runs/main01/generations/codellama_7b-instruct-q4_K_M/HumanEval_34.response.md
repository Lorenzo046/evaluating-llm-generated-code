
Here is a self-contained Python script that solves the problem:
```
def unique(l: list):
    """Return sorted unique elements in a list
    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    return sorted(set(l))
```
Explanation:

* The `unique` function takes a list as input and returns a sorted list of unique elements in the input list.
* The function uses the `set` constructor to create a set from the input list. This removes any duplicates from the list.
* The `sorted` function is then used to sort the resulting set.
* The `return` statement is used to return the sorted unique elements in the list.

Testing the function:
```
>>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
[0, 2, 3, 5, 9, 123]
```
As expected, the function returns the sorted unique elements in the input list.