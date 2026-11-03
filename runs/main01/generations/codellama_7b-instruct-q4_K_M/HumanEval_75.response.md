
Here is a self-contained Python script that solves the problem:
```
def is_multiply_prime(a):
    """
    Write a function that returns true if the given number is the multiplication of 3 prime numbers
    and false otherwise.
    Knowing that (a) is less then 100.
    Example:
    is_multiply_prime(30) == True
    30 = 2 * 3 * 5
    """
    if a > 100:
        return False
    for i in range(2, int(a ** 0.5) + 1):
        if a % i == 0:
            return False
    return True
```
Explanation:

* The function first checks if the input `a` is greater than 100. If it is, it returns `False` immediately.
* Then, it iterates over the range of numbers from 2 to the square root of `a` (inclusive) and checks if `a` is divisible by any of these numbers. If it is, it returns `False`.
* If none of the numbers in the range divide `a`, it returns `True`.

Note that this function assumes that the input `a` is a positive integer less than 100. If the input can be any positive integer, you may need to modify the function accordingly.