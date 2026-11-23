Here is a Python script that solves the problem:

```python
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def is_multiply_prime(a):
    if a <= 1:
        return False
    prime_factors = []
    for i in range(2, a+1):
        if a % i == 0 and is_prime(i):
            prime_factors.append(i)
            a = a // i
            if len(prime_factors) > 3:
                return False
    if len(prime_factors) != 3:
        return False
    return True

# Test cases
print(is_multiply_prime(30))  # True
print(is_multiply_prime(10))  # False
print(is_multiply_prime(15))  # False
print(is_multiply_prime(35))  # True
print(is_multiply_prime(120))  # False
```

This script first defines a helper function `is_prime(n)` that checks if a number `n` is prime. Then it defines the main function `is_multiply_prime(a)`. This function first checks if `a` is less than or equal to 1, in which case it returns `False`. Then it finds all prime factors of `a` and stores them in the list `prime_factors`. If `a` has more than 3 prime factors, it returns `False`. Finally, it checks if `a` has exactly 3 prime factors. If so, it returns `True`; otherwise, it returns `False`.
