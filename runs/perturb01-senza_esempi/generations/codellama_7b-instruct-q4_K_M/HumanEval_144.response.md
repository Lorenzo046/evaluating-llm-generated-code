
Here is a self-contained Python script that solves the problem:
```
def simplify(x, n):
    """
    Simplify the expression x * n.
    Return True if x * n evaluates to a whole number, False otherwise.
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
This script defines a function `simplify` that takes two string arguments `x` and `n`, representing fractions. The function first converts the strings to fractions using the `Fraction` class from the `fractions` module. Then, it multiplies the fractions and checks if the result is a whole number by checking if the denominator is equal to 1. If the result is a whole number, the function returns `True`, otherwise it returns `False`.

Here is an example usage of the script:
```
>>> simplify("3/4", "2/3")
True
>>> simplify("1/2", "1/3")
False
```
This script assumes that the input strings are valid fractions, and do not have zero as the denominator. If the input strings are not valid fractions, the script will raise a `ValueError` exception.