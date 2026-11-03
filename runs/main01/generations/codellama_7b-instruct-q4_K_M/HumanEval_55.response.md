
Here is a self-contained Python script that solves the problem:
```
def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    if n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        return fib(n-1) + fib(n-2)
```
This script defines a function `fib` that takes an integer `n` as input and returns the `n`-th Fibonacci number. The function uses a recursive approach to calculate the Fibonacci numbers. The base cases are when `n` is 1 or 2, in which case the function returns 1. Otherwise, the function calls itself with `n-1` and `n-2` as arguments and returns the sum of the two results.

The script also includes some test cases to demonstrate the correctness of the function. The test cases are written in the form of doctests, which are automatically run when the script is executed. The test cases check that the function returns the correct Fibonacci number for different values of `n`.