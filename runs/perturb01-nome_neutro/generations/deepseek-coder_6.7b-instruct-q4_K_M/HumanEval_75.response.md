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

def func(a):
    factors = []
    for i in range(2, a):
        if a % i == 0 and is_prime(i):
            factors.append(i)
    if len(factors) < 3:
        return False
    product = 1
    for factor in factors:
        product *= factor
    return product == a

# Test cases
print(func(30))  # True
print(func(60))  # False
print(func(105))  # True
```

This script first defines a helper function `is_prime(n)` that checks if a number `n` is prime. Then it defines the main function `func(a)`. The function `func(a)` first finds all prime factors of `a` and stores them in a list `factors`. If the number of factors is less than 3, it returns `False`. Otherwise, it calculates the product of all factors and checks if it equals `a`. If it does, the function returns `True`; otherwise, it returns `False`.

The test cases check if `30`, `60`, and `105` can be expressed as the multiplication of 3 prime numbers. The expected results are `True`, `False`, and `True`, respectively.
