
Here is a self-contained Python script that solves the problem:
```
def x_or_y(n, x, y):
    if is_prime(n):
        return x
    else:
        return y

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
Explanation:

The `x_or_y` function takes three arguments: `n`, `x`, and `y`. It returns `x` if `n` is a prime number, and `y` otherwise.

The `is_prime` function takes one argument: `n`. It returns `True` if `n` is a prime number, and `False` otherwise.

The `is_prime` function uses a simple algorithm to check if a number is prime. It starts by checking if `n` is less than 2, and if so, it returns `False`. Otherwise, it iterates over the numbers from 2 to the square root of `n`, and checks if `n` is divisible by any of those numbers. If it finds a divisor, it returns `False`. If it reaches the end of the loop without finding a divisor, it returns `True`.

The `x_or_y` function uses the `is_prime` function to determine whether `n` is a prime number. If it is a prime number, it returns `x`. Otherwise, it returns `y`.