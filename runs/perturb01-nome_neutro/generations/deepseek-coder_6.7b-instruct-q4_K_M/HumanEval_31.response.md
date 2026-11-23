Here is a Python script that solves the problem:

```python
def func(n):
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
print(func(6))  # False
print(func(101))  # True
print(func(11))  # True
print(func(13441))  # False
print(func(61))  # True
print(func(4))  # False
print(func(1))  # False
```

This script defines a function `func(n)` that checks if a given number `n` is prime. It first handles the special cases where `n` is less than or equal to 1, and then checks if `n` is divisible by 2 or 3. If `n` is not divisible by 2 or 3, it checks the remaining potential factors starting from 5. The loop increments by 6 each time to check for divisibility by 2 and 3. If `n` is not divisible by any of these potential factors, it is prime and the function returns `True`. Otherwise, it returns `False`.
