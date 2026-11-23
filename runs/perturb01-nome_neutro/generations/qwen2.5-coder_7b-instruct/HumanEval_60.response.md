```
python
def func(n: int) -> int:
    """func is a function that sums numbers from 1 to n.
    >>> func(30)
    465
    >>> func(100)
    5050
    >>> func(5)
    15
    >>> func(10)
    55
    >>> func(1)
    1
    """
    return sum(range(1, n + 1))
```