
Here is a self-contained Python script that solves the problem:
```
def triples_sum_to_zero(l: list):
    """
    triples_sum_to_zero takes a list of integers as an input.
    it returns True if there are three distinct elements in the list that
    sum to zero, and False otherwise.

    >>> triples_sum_to_zero([1, 3, 5, 0])
    False
    >>> triples_sum_to_zero([1, 3, -2, 1])
    True
    >>> triples_sum_to_zero([1, 2, 3, 7])
    False
    >>> triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    True
    >>> triples_sum_to_zero([1])
    False
    """

    # check if the list has three elements
    if len(l) != 3:
        return False

    # check if the elements are distinct
    if len(set(l)) != 3:
        return False

    # check if the sum of the elements is zero
    if sum(l) != 0:
        return False

    return True
```
This script defines a function `triples_sum_to_zero` that takes a list of integers as an input. It returns `True` if there are three distinct elements in the list that sum to zero, and `False` otherwise.

The function first checks if the list has three elements using the `len` function. If the list does not have three elements, it returns `False`.

Next, the function checks if the elements in the list are distinct using the `set` function. If the list does not have three distinct elements, it returns `False`.

Finally, the function checks if the sum of the elements in the list is zero using the `sum` function. If the sum is not zero, it returns `False`.

If all the above conditions are met, the function returns `True`.

Note that this script assumes that the input list is a list of integers. If the input list is a list of strings, you may need to modify the script to convert the strings to integers before checking for distinctness and summing.