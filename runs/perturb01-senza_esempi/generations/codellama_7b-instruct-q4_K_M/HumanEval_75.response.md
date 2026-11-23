
Here is a self-contained Python script that solves the problem:
```
def is_multiply_prime(a):
    """Write a function that returns true if the given number is the multiplication of 3 prime numbers
    and false otherwise.
    Knowing that (a) is less then 100. 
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

* The function first checks if the input `a` is greater than 100. If it is, it immediately returns `False` because the product of three prime numbers cannot be greater than 100.
* If `a` is less than or equal to 100, the function checks if it is divisible by any number between 2 and the square root of `a`. If it is divisible by any number, it returns `False`.
* If `a` is not divisible by any number between 2 and the square root of `a`, it means that it is the product of three prime numbers. In this case, the function returns `True`.

Note that this function assumes that the input `a` is a positive integer. If the input can be negative or non-integer, additional checks may be necessary to ensure that the function works correctly.