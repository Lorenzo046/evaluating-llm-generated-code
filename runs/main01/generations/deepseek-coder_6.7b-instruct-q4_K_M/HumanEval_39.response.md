Here is a Python script that solves the problem:

```python
def is_prime(n: int) -> bool:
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

def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    else:
        a, b = 0, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b

def prime_fib(n: int) -> int:
    i = 1
    while True:
        fib_num = fibonacci(i)
        if is_prime(fib_num):
            n -= 1
            if n == 0:
                return fib_num
        i += 1

# Test cases
print(prime_fib(1))  # 2
print(prime_fib(2))  # 3
print(prime_fib(3))  # 5
print(prime_fib(4))  # 13
print(prime_fib(5))  # 89
```

This script defines three functions:

- `is_prime(n: int) -> bool`: checks if a number is prime.
- `fibonacci(n: int) -> int`: calculates the n-th Fibonacci number.
- `prime_fib(n: int) -> int`: finds the n-th Fibonacci number that is also prime.

The `prime_fib(n: int)` function uses a while loop to generate Fibonacci numbers and check if they are prime. If a Fibonacci number is prime, it decreases the count `n` by 1. When `n` reaches 0, the function returns the current Fibonacci number.

Please note that this script may take a long time to run for large inputs due to the nature of the problem.
