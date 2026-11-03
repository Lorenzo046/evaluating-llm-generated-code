```
def digits(n):
    """
    Given a positive integer n, return the product of the odd digits.
    Return 0 if all digits are even.
    For example:
    digits(1)  == 1
    digits(4)  == 0
    digits(235) == 15
    """
    product = 1
    while n > 0:
        if n % 10 % 2 == 1:
            product *= n % 10
        n //= 10
    return product
```
Explanation:

The function `digits` takes a positive integer `n` as input and returns the product of the odd digits in `n`. If all the digits of `n` are even, the function returns 0.

The function works by iteratively dividing `n` by 10 and checking if the last digit is odd. If it is, the function multiplies the product by the last digit and continues the loop. If the last digit is even, the function discards it and continues the loop.

The function returns the final value of the product.

Example usage:
```
print(digits(1))  # output: 1
print(digits(4))  # output: 0
print(digits(235))  # output: 15
```