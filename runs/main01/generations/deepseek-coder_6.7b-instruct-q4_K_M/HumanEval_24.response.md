Here is a Python script that solves the problem:

```python
def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in range(n-1, 0, -1):
        if n % i == 0:
            return i

# Test the function
print(largest_divisor(15))
```

This script starts from `n-1` and goes down to `1`, checking each number to see if it divides `n` evenly (i.e., if `n` modulo `i` equals `0`). The first number that satisfies this condition is the largest divisor of `n`, so the function returns that number.
