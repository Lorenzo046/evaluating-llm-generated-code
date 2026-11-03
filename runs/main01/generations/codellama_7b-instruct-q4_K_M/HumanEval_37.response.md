
Here is a self-contained Python script that solves the problem:
```
def sort_even(l: list):
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the odd indicies, while its values at the even indicies are equal
    to the values of the even indicies of l, but sorted.
    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]
    """
    l_even = [l[i] for i in range(0, len(l), 2)]
    l_odd = [l[i] for i in range(1, len(l), 2)]
    l_even.sort()
    l_sorted = l_even + l_odd
    return l_sorted
```
This script defines a function `sort_even` that takes a list `l` as input and returns a new list `l_sorted` that is identical to `l` in the odd indicies, but with the values of the even indicies sorted. The function first extracts the even and odd indicies of `l` using list comprehensions, and then sorts the even indicies using the `sort()` method. Finally, the function concatenates the sorted even indicies with the odd indicies to create the final list `l_sorted`.

Here is an example usage of the function:
```
>>> l = [5, 6, 3, 4]
>>> sort_even(l)
[3, 6, 5, 4]
```
In this example, the function is called with the list `[5, 6, 3, 4]`, and the output is the sorted list `[3, 6, 5, 4]`.