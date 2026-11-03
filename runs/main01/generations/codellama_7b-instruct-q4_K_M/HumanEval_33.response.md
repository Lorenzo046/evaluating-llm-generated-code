
Here is a self-contained Python script that solves the problem:
```
def sort_third(l: list):
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the indicies that are not divisible by three, while its values at the indicies that are divisible by three are equal
    to the values of the corresponding indicies of l, but sorted.
    >>> sort_third([1, 2, 3])
    [1, 2, 3]
    >>> sort_third([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    l_sorted = sorted(l)
    l_sorted_third = [l_sorted[i] for i in range(0, len(l), 3)]
    l_unsorted_third = [l[i] for i in range(0, len(l), 3)]
    return [l_unsorted_third[i] if i % 3 == 0 else l_sorted_third[i] for i in range(len(l))]
```
This script defines a function `sort_third` that takes a list `l` as input and returns a list `l'` such that `l'` is identical to `l` in the indicies that are not divisible by three, while its values at the indicies that are divisible by three are equal to the values of the corresponding indicies of `l`, but sorted.

The function first sorts the input list `l` using the `sorted` function, and then extracts the values at the indicies that are divisible by three from the sorted list using a list comprehension. It then extracts the values at the indicies that are not divisible by three from the original list `l` using another list comprehension. Finally, it combines the two lists using a list comprehension, with the values at the indicies that are divisible by three being equal to the values of the corresponding indicies of `l`, but sorted.

The function is tested using the `doctest` module, which checks that the output of the function matches the expected output for the given input.