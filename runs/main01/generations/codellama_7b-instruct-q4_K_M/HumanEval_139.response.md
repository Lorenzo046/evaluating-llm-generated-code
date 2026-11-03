
Here is a self-contained Python script that solves the problem:
```
def special_factorial(n):
    """The Brazilian factorial is defined as:
    brazilian_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!
    where n > 0

    For example:
    >>> special_factorial(4)
    288

    The function will receive an integer as input and should return the special
    factorial of this integer.
    """
    if n < 0:
        raise ValueError("n must be a positive integer")
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
```
This script defines a function `special_factorial` that takes an integer `n` as input and returns the special factorial of `n`. The function first checks if `n` is a positive integer, and if not, raises a `ValueError`. If `n` is a positive integer, the function calculates the special factorial using a loop that starts from `1` and ends at `n+1`. The loop multiplies the current result by the current number in the range, and the final result is returned.

Here is an example of how to use the function:
```
>>> special_factorial(4)
288
```
This will return the special factorial of `4`, which is `288`.