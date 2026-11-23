Sure, here is a Python script that solves the problem:

```python
def is_prime(n):
    """Check if a number is prime."""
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

def x_or_y(n, x, y):
    """A simple program which should return the value of x if n is 
    a prime number and should return the value of y otherwise.
    """
    if is_prime(n):
        return x
    else:
        return y
```

In this script, the `is_prime` function checks if a number is prime. The `x_or_y` function uses this to return `x` if `n` is prime and `y` otherwise.
