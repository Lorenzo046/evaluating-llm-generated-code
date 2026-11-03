
Here is a self-contained Python script that solves the problem:
```
def count_up_to(n):
    """Implement a function that takes an non-negative integer and returns an array of the first n
    integers that are prime numbers and less than n.
    for example:
    count_up_to(5) => [2,3]
    count_up_to(11) => [2,3,5,7]
    count_up_to(0) => []
    count_up_to(20) => [2,3,5,7,11,13,17,19]
    count_up_to(1) => []
    count_up_to(18) => [2,3,5,7,11,13,17]
    """
    if n < 0:
        return []
    prime_numbers = []
    for i in range(2, n+1):
        if is_prime(i):
            prime_numbers.append(i)
    return prime_numbers

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
This script defines two functions: `count_up_to` and `is_prime`. The `count_up_to` function takes an integer `n` as input and returns an array of the first `n` prime numbers that are less than `n`. The `is_prime` function takes an integer `n` as input and returns `True` if `n` is prime and `False` otherwise.

The `count_up_to` function first checks if `n` is negative. If it is, it returns an empty array. Otherwise, it loops through the numbers from 2 to `n+1` and checks if each number is prime using the `is_prime` function. If a number is prime, it is added to the `prime_numbers` array. The `prime_numbers` array is then returned.

The `is_prime` function first checks if `n` is less than 2. If it is, it returns `False`. Otherwise, it loops through the numbers from 2 to the square root of `n` and checks if each number divides `n` evenly. If any number divides `n` evenly, it returns `False`. Otherwise, it returns `True`.

This script should solve the problem described in the markdown code block.