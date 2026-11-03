Here is a Python script that solves the problem:

```python
def largest_prime_factor(n: int):
    """Return the largest prime factor of n. Assume n > 1 and is not a prime.
    >>> largest_prime_factor(13195)
    29
    >>> largest_prime_factor(2048)
    2
    """
    i = 2
    while i * i <= n:
        if n % i:
            i += 1
        else:
            n //= i
    return n

# Test cases
print(largest_prime_factor(13195))  # Output: 29
print(largest_prime_factor(2048))  # Output: 2
```

This script uses a simple algorithm to find the largest prime factor of a number. It starts by dividing the number by 2, then continues to divide by odd numbers starting from 3 until the number is no longer divisible. The last factor found is the largest prime factor.
