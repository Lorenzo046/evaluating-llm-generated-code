
Here is a self-contained Python script that solves the problem:
```
def func(x, n):
    """Your task is to implement a function that will simplify the expression
    x * n. The function returns True if x * n evaluates to a whole number and False
    otherwise. Both x and n, are string representation of a fraction, and have the following format,
    <numerator>/<denominator> where both numerator and denominator are positive whole numbers.

    You can assume that x, and n are valid fractions, and do not have zero as denominator.

    func("1/5", "5/1") = True
    func("1/6", "2/1") = False
    func("7/10", "10/2") = False
    """
    # Convert the strings to fractions
    x_frac = Fraction(x)
    n_frac = Fraction(n)

    # Multiply the fractions
    result = x_frac * n_frac

    # Check if the result is a whole number
    if result.denominator == 1:
        return True
    else:
        return False
```
This script defines a function `func` that takes two string arguments `x` and `n`, representing fractions in the format `<numerator>/<denominator>`. The function first converts the strings to fractions using the `Fraction` class from the `fractions` module. Then, it multiplies the fractions and checks if the result is a whole number by checking if the denominator is equal to 1. If the result is a whole number, the function returns `True`, otherwise it returns `False`.

Here is an example usage of the function:
```
print(func("1/5", "5/1")) # True
print(func("1/6", "2/1")) # False
print(func("7/10", "10/2")) # False
```
This script can be run in a Python interpreter or in a Python script.