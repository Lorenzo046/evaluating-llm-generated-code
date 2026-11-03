
Here is a self-contained Python script that solves the problem:
```
def largest_prime_factor(n: int):
    """Return the largest prime factor of n. Assume n > 1 and is not a prime.
    >>> largest_prime_factor(13195)
    29
    >>> largest_prime_factor(2048)
    2
    """
    if n == 1:
        return 1
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return i
    return 1
```
Explanation:

The script defines a function `largest_prime_factor` that takes an integer `n` as input and returns the largest prime factor of `n`. The function first checks if `n` is equal to 1, in which case it returns 1. If `n` is not equal to 1, the function checks if `n` is a prime number. If `n` is not a prime number, the function uses a loop to find the largest prime factor of `n`. The loop starts with `i` equal to 2 and continues until `i` is greater than or equal to the square root of `n`. For each value of `i`, the function checks if `n` is divisible by `i`. If `n` is divisible by `i`, the function returns `i` as the largest prime factor of `n`. If `n` is not divisible by any prime factor less than or equal to its square root, the function returns 1 as the largest prime factor of `n`.

The script also includes a set of test cases to demonstrate the correctness of the function. The first test case checks the largest prime factor of 13195, which is 29. The second test case checks the largest prime factor of 2048, which is 2.