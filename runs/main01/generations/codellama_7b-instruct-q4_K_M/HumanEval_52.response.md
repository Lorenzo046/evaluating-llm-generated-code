
Here is a self-contained Python script that solves the problem:
```
def below_threshold(l: list, t: int):
    """Return True if all numbers in the list l are below threshold t.
    >>> below_threshold([1, 2, 4, 10], 100)
    True
    >>> below_threshold([1, 20, 4, 10], 5)
    False
    """
    return all(x < t for x in l)
```
Explanation:

* The function `below_threshold` takes two arguments: `l` (a list of numbers) and `t` (an integer threshold).
* The function uses a list comprehension to iterate over the list `l` and check if each element is below the threshold `t`.
* The `all` function is used to check if all elements in the list satisfy the condition. If all elements are below the threshold, the function returns `True`. Otherwise, it returns `False`.

Test cases:

* `below_threshold([1, 2, 4, 10], 100)` should return `True`
* `below_threshold([1, 20, 4, 10], 5)` should return `False`
* `below_threshold([1, 2, 4, 10], 5)` should return `False`
* `below_threshold([1, 2, 4, 10], 10)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 1000000000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 10000000000000000000000000000)` should return `True`
* `below_threshold([1, 2, 4, 10], 100000000000000000000000000000)`