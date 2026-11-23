
Here is a self-contained Python script that solves the problem:
```
def incr_list(l: list):
    """Return list with elements incremented by 1.
    """
    return [x + 1 for x in l]
```
Explanation:

* The function `incr_list` takes a list `l` as input.
* The function uses a list comprehension to iterate over the elements of `l` and increment each element by 1.
* The resulting list is returned by the function.

For example, if we call the function with the input list `[1, 2, 3]`, the function will return the list `[2, 3, 4]`.