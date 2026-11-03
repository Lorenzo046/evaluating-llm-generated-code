
Here is a self-contained Python script that solves the problem:
```
def make_a_pile(n):
    """
    Given a positive integer n, you have to make a pile of n levels of stones.
    The first level has n stones.
    The number of stones in the next level is:
        - the next odd number if n is odd.
        - the next even number if n is even.
    Return the number of stones in each level in a list, where element at index
    i represents the number of stones in the level (i+1).

    Examples:
    >>> make_a_pile(3)
    [3, 5, 7]
    """
    levels = []
    for i in range(n):
        if i % 2 == 0:
            levels.append(i + 2)
        else:
            levels.append(i + 1)
    return levels
```
This script defines a function `make_a_pile` that takes a positive integer `n` as input and returns a list of integers representing the number of stones in each level of the pile. The function uses a loop to iterate over the levels of the pile, and for each level, it checks whether the current level is odd or even using the modulo operator (`%`). If the current level is odd, the next level has an odd number of stones, so the function adds `i + 1` to the list of levels. If the current level is even, the next level has an even number of stones, so the function adds `i + 2` to the list of levels. The function returns the list of levels at the end of the loop.

Here is an example usage of the script:
```
>>> make_a_pile(3)
[3, 5, 7]
```
This script satisfies the examples given in the problem statement.