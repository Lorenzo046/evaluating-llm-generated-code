
Here is a self-contained Python script that solves the problem:
```
def func(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
This script defines a function `func` that takes a single argument `n` and returns `True` if `n` is prime, and `False` otherwise.

The function first checks if `n` is less than 2, and if so, returns `False`. This is because 1 is not considered a prime number.

Next, the function checks if `n` is divisible by any number between 2 and the square root of `n`. If `n` is divisible by any such number, it is not prime, and the function returns `False`.

If `n` is not divisible by any number between 2 and the square root of `n`, it is prime, and the function returns `True`.

Here is an example of how to use the function:
```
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
```