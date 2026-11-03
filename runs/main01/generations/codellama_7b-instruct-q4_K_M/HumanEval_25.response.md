
Here is a self-contained Python script that solves the problem:
```
from typing import List

def factorize(n: int) -> List[int]:
    """ Return list of prime factors of given integer in the order from smallest to largest.
    Each of the factors should be listed number of times corresponding to how many times it appeares in factorization.
    Input number should be equal to the product of all factors
    >>> factorize(8)
    [2, 2, 2]
    >>> factorize(25)
    [5, 5]
    >>> factorize(70)
    [2, 5, 7]
    """
    factors = []
    while n > 1:
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                factors.append(i)
                n //= i
                break
        else:
            factors.append(n)
            n = 1
    return factors
```
This script uses a loop to iterate over the prime numbers less than or equal to the square root of the input number, and checks if the input number is divisible by each prime number. If it is divisible, it adds the prime number to the list of factors and divides the input number by that prime number. If it is not divisible, it adds the input number to the list of factors and sets the input number to 1.

The script uses the `typing` module to specify the type of the input and output parameters. The `List[int]` type indicates that the function returns a list of integers.

The script also uses the `>>>` syntax to provide examples of how to use the function. The `>>>` syntax is used to indicate that the following lines are examples of how to use the function, and the output should be displayed in the console.