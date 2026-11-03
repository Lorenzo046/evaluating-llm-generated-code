
Here is a self-contained Python script that solves the problem:
```
def prime_fib(n: int):
    """
    prime_fib returns n-th number that is a Fibonacci number and it's also prime.
    """
    if n == 1:
        return 2
    elif n == 2:
        return 3
    else:
        a, b = 0, 1
        for i in range(n-2):
            a, b = b, a+b
        if is_prime(a):
            return a
        else:
            return b

def is_prime(n: int):
    if n == 1 or n == 0:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
```
Explanation:

The `prime_fib` function first checks if `n` is 1 or 2, and returns the corresponding Fibonacci number. Otherwise, it calculates the `n-2`th Fibonacci number using the recursive formula `a, b = b, a+b`, and then checks if the resulting number is prime using the `is_prime` function. If the number is prime, it returns it, otherwise it returns the other Fibonacci number.

The `is_prime` function checks if a number is prime by iterating from 2 to the square root of the number and checking if the number is divisible by any of the numbers in that range. If the number is not divisible by any of those numbers, it is prime.