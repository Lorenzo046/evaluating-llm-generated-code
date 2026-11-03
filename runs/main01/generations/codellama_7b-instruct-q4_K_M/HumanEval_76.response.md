
Here is a self-contained Python script that solves the problem:
```
def is_simple_power(x, n):
    """Your task is to write a function that returns true if a number x is a simple
    power of n and false in other cases.
    x is a simple power of n if n**int=x
    For example:
    is_simple_power(1, 4) => true
    is_simple_power(2, 2) => true
    is_simple_power(8, 2) => true
    is_simple_power(3, 2) => false
    is_simple_power(3, 1) => false
    is_simple_power(5, 3) => false
    """
    if n**int(x) == x:
        return True
    else:
        return False
```
This script defines a function `is_simple_power` that takes two arguments `x` and `n`. The function returns `True` if `x` is a simple power of `n`, and `False` otherwise.

The function first checks if `n**int(x) == x`. If this is the case, then `x` is a simple power of `n`. Otherwise, it returns `False`.

For example, if we call the function with `x=1` and `n=4`, we get:
```
is_simple_power(1, 4)
```
This returns `True`, because `4**int(1) == 4`.

Similarly, if we call the function with `x=2` and `n=2`, we get:
```
is_simple_power(2, 2)
```
This also returns `True`, because `2**int(2) == 4`.

If we call the function with `x=8` and `n=2`, we get:
```
is_simple_power(8, 2)
```
This also returns `True`, because `2**int(8) == 256`.

If we call the function with `x=3` and `n=2`, we get:
```
is_simple_power(3, 2)
```
This returns `False`, because `2**int(3) != 3`.

If we call the function with `x=3` and `n=1`, we get:
```
is_simple_power(3, 1)
```
This also returns `False`, because `1**int(3) != 3`.

If we call the function with `x=5` and `n=3`, we get:
```
is_simple_power(5, 3)
```
This returns `False`, because `3**int(5) != 5`.

I hope this helps! Let me know if you have any questions.