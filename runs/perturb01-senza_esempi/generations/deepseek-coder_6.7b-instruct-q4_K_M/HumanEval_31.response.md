Sure, here is a simple Python script that checks if a given number is prime:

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

# Test the function
print(is_prime(5))  # True
print(is_prime(10))  # False
```

This script works by first checking if the number is less than or equal to 1, in which case it is not prime. Then it checks if the number is less than or equal to 3, in which case it is prime. After that, it checks if the number is divisible by 2 or 3. If it is, then it is not prime.

Then it checks the remaining possible factors starting from 5, and continues to check in steps of 6 (i.e., checking both i and i+2). If the number is divisible by any of these, then it is not prime. If the number is not divisible by any of these, then it is prime.
