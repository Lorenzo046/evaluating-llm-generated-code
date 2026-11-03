Here is a Python script that solves the problem:

```python
def simplify(x, n):
    # Split the strings into numerator and denominator
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))

    # Calculate the new numerator and denominator
    new_num = x_num * n_num
    new_den = x_den * n_den

    # Check if the new numerator is a whole number
    return new_num % new_den == 0

# Test cases
print(simplify("1/5", "5/1"))  # True
print(simplify("1/6", "2/1"))  # False
print(simplify("7/10", "10/2"))  # False
```

This script first splits the input strings into numerator and denominator. It then calculates the new numerator and denominator by multiplying the numerators and denominators of the input fractions. Finally, it checks if the new numerator is a whole number by checking if the remainder of the division of the new numerator by the new denominator is zero. If the remainder is zero, the function returns True; otherwise, it returns False.
