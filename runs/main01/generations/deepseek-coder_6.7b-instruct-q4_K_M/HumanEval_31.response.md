Here is a Python script that solves the problem:

```python
def is_prime(n):
    """Return true if a given number is prime, and false otherwise.
    """
    if n <= 1:
        return False
    elif n <= 3:
        return True
    elif n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# Test cases
print(is_prime(6))  # False
print(is_prime(101))  # True
print(is_prime(11))  # True
print(is_prime(13441))  # False
print(is_prime(61))  # True
print(is_prime(4))  # False
print(is_prime(1))  # False
```

This script defines a function `is_prime(n)` that checks if a given number `n` is prime. It first handles the special cases where `n` is less than or equal to 1, and then checks if `n` is divisible by 2 or 3. If `n` is not divisible by 2 or 3, it checks the remaining numbers for divisibility. If `n` is divisible by any of these numbers, it is not prime, and the function returns `False`. If `n` is not divisible by any of these numbers, it is prime, and the function returns `True`.
