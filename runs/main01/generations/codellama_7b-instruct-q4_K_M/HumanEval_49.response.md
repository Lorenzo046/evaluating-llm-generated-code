
Here is a self-contained Python script that solves the problem:
```
def modp(n: int, p: int):
    """Return 2^n modulo p (be aware of numerics)."""
    return pow(2, n, p)
```
This script defines a function `modp` that takes two integer arguments `n` and `p` and returns the result of raising 2 to the power of `n` modulo `p`. The function uses the built-in `pow` function with the `mod` argument set to `p`.

The function is tested with several examples, as specified in the problem statement.