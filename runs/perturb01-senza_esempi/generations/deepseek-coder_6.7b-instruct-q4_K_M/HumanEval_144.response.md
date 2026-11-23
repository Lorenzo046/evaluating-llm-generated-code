Here is a Python script that solves the problem:

```python
def simplify(x, n):
    """Your task is to implement a function that will simplify the expression
    x  * n. The function returns True if x * n evaluates to a whole number and False
    otherwise. Both x and n, are string representation of a fraction, and have the following format,
    <numerator>/<denominator> where both numerator and denominator are positive whole numbers.

    You can assume that x, and n are valid fractions, and do not have zero as denominator.
    """
    # Split the strings into numerator and denominator
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))

    # Calculate the numerator and denominator of the simplified fraction
    new_num = x_num * n_num
    new_den = x_den * n_den

    # Check if the simplified fraction is a whole number
    return new_num % new_den == 0

# Test the function
print(simplify('1/2', '2/3'))  # True
print(simplify('3/4', '4/3'))  # False
```

This script first splits the input strings into numerators and denominators. It then calculates the numerator and denominator of the simplified fraction by multiplying the numerators together and the denominators together. Finally, it checks if the simplified fraction is a whole number by checking if the remainder of the division of the numerator by the denominator is zero. If the remainder is zero, the function returns True; otherwise, it returns False.
