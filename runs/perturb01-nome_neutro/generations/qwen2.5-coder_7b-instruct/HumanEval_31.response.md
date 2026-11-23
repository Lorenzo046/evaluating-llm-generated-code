```
python
def func(n):
    """Return true if a given number is prime, and false otherwise.
    >>> func(6)
    False
    >>> func(101)
    True
    >>> func(11)
    True
    >>> func(13441)
    True
    >>> func(61)
    True
    >>> func(4)
    False
    >>> func(1)
    False
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
```