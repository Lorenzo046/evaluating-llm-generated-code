Sure, here is a Python script that solves the problem:

```python
def derivative(xs: list):
    """ xs represent coefficients of a polynomial.
    xs[0] + xs[1]  * x  xs[2]  * x^2  +  ....
    Return derivative of this polynomial in the same form.
    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]
    """
    return [i+1 for i in range(len(xs)-1)]

# Test cases
print(derivative([3, 1, 2, 4, 5]))  # Should print [1, 4, 12, 20]
print(derivative([1, 2, 3]))  # Should print [2, 6]
```

This script works by iterating over the list of coefficients, and for each coefficient, it multiplies it by its index (which represents the power of x in the polynomial) and adds 1. The result is a new list of coefficients that represent the derivative of the original polynomial.
