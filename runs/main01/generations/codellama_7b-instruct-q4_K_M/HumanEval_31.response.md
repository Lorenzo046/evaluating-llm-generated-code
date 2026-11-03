
Here is a self-contained Python script that solves the problem:
```
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
This script defines a function `is_prime` that takes a single argument `n` and returns `True` if `n` is prime and `False` otherwise. The function uses a simple algorithm to check if `n` is prime. It first checks if `n` is less than 2, in which case it is not prime. If `n` is greater than or equal to 2, it checks if `n` is divisible by any number between 2 and the square root of `n`. If `n` is divisible by any number in this range, it is not prime. Otherwise, it is prime.

Here is an example of how to use the `is_prime` function:
```
>>> is_prime(6)
False
>>> is_prime(101)
True
>>> is_prime(11)
True
>>> is_prime(13441)
True
>>> is_prime(61)
True
>>> is_prime(4)
False
>>> is_prime(1)
False
```