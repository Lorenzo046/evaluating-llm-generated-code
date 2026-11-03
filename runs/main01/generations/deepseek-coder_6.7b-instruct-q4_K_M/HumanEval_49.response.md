Here is a Python script that solves the problem:

```python
def modp(n: int, p: int) -> int:
    """Return 2^n modulo p (be aware of numerics).
    """
    return (2 ** n) % p

# Test cases
print(modp(3, 5))  # 3
print(modp(1101, 101))  # 2
print(modp(0, 101))  # 1
print(modp(3, 11))  # 8
print(modp(100, 101))  # 1
```

This script defines a function `modp` that takes two integers `n` and `p` as input and returns the result of `2^n mod p`. The function uses the modulo operator `%` to compute the remainder of the division of `2^n` by `p`. The function is then tested with the provided test cases.
