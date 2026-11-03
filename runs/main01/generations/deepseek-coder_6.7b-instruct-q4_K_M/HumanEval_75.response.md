Here is a Python script that solves the problem:

```python
def is_multiply_prime(a):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    factors = []
    for i in range(2, a):
        if a % i == 0 and is_prime(i):
            factors.append(i)
            a //= i
            if len(factors) > 3:
                return False
    return len(factors) == 3 and is_prime(a)

# Test cases
print(is_multiply_prime(30))  # True
print(is_multiply_prime(42))  # True
print(is_multiply_prime(100))  # False
print(is_multiply_prime(60))  # False
```

This script defines a function `is_multiply_prime(a)` that checks if a given number `a` is the product of exactly three prime numbers. It uses a helper function `is_prime(n)` to check if a given number `n` is prime. The function `is_multiply_prime(a)` first finds all prime factors of `a` and stores them in the list `factors`. If the number of factors is not exactly 3 or if the remaining number is not prime, the function returns `False`. Otherwise, it returns `True`.
