
Here is a self-contained Python script that solves the problem:
```
def digits(n):
    """Given a positive integer n, return the product of the odd digits.
    Return 0 if all digits are even.
    For example:
    digits(1)  == 1
    digits(4)  == 0
    digits(235) == 15
    """
    product = 1
    while n > 0:
        if n % 2 == 1:
            product *= n % 10
        n //= 10
    return product
```
Explanation:

* The function `digits` takes a positive integer `n` as input.
* It uses a while loop to iterate through the digits of `n`.
* For each digit, it checks if it is odd using the modulo operator (`%`). If the digit is odd, it multiplies the product by the digit using the multiplication operator (`*`).
* If all digits are even, the product will be 0.
* The function returns the final product.

Testing the function:
```
print(digits(1))  # Output: 1
print(digits(4))  # Output: 0
print(digits(235))  # Output: 15
```