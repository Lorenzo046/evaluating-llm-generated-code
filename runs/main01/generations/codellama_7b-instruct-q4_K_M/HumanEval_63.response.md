
Here is a self-contained Python script that solves the problem:
```
def fibfib(n: int):
    """The FibFib number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    fibfib(0) == 0
    fibfib(1) == 0
    fibfib(2) == 1
    fibfib(n) == fibfib(n-1) + fibfib(n-2) + fibfib(n-3).
    Please write a function to efficiently compute the n-th element of the fibfib number sequence.
    >>> fibfib(1)
    0
    >>> fibfib(5)
    4
    >>> fibfib(8)
    24
    """
    if n == 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        return fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
```
This script defines a function `fibfib` that takes an integer `n` as input and returns the `n`-th element of the FibFib number sequence. The function uses a recursive approach to compute the `n`-th element, by calling itself with `n-1`, `n-2`, and `n-3` as arguments. The base cases are defined for `n=0`, `n=1`, and `n=2`, and the function returns `0` for these cases.

The script also includes some test cases to demonstrate the functionality of the `fibfib` function.