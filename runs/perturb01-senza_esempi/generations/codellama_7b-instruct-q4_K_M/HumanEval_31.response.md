
Here is a self-contained Python script that solves the problem:
```
def is_prime(n):
    """Return true if a given number is prime, and false otherwise.
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
Explanation:

The function `is_prime` takes a single argument `n`, which is the number to be tested for primality.

The function first checks if `n` is less than 2, and if so, returns `False`. This is because 0 and 1 are not prime numbers.

Next, the function uses a loop to iterate over the numbers from 2 to the square root of `n`, inclusive. For each number `i` in the loop, the function checks if `n` is divisible by `i`. If `n` is divisible by `i`, then it is not prime, and the function returns `False`.

If the loop completes without finding any divisors, then `n` is prime, and the function returns `True`.

Note that the function uses the `**` operator to calculate the square root of `n`, and the `range` function to generate the sequence of numbers from 2 to the square root of `n`.