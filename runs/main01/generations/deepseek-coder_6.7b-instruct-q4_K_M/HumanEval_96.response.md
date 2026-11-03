Here is a Python script that solves the problem:

```python
def count_up_to(n):
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, num):
            if num % i == 0:
                return False
        return True

    primes = []
    for i in range(2, n):
        if is_prime(i):
            primes.append(i)
    return primes

# Test cases
print(count_up_to(5))  # [2, 3]
print(count_up_to(11))  # [2, 3, 5, 7]
print(count_up_to(0))  # []
print(count_up_to(20))  # [2, 3, 5, 7, 11, 13, 17, 19]
print(count_up_to(1))  # []
print(count_up_to(18))  # [2, 3, 5, 7, 11, 13, 17]
```

This script defines a function `count_up_to(n)` that returns a list of prime numbers less than `n`. It uses a helper function `is_prime(num)` to check if a number is prime. The `count_up_to(n)` function iterates from 2 to `n` (exclusive), checks if each number is prime, and if it is, adds it to the list of primes.
