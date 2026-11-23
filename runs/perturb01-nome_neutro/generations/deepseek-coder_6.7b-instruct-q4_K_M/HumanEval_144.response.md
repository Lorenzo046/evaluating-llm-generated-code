Here is a Python script that solves the problem:

```python
def func(x, n):
    # Split the strings into numerator and denominator
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))

    # Calculate the result of the expression x * n
    result_num = x_num * n_num
    result_den = x_den * n_den

    # Check if the result is a whole number
    if result_num % result_den == 0:
        return True
    else:
        return False

# Test the function
print(func("1/5", "5/1"))  # True
print(func("1/6", "2/1"))  # False
print(func("7/10", "10/2"))  # False
```

This script first splits the input strings into numerator and denominator. It then calculates the numerator and denominator of the result of the expression `x * n`. Finally, it checks if the result is a whole number by checking if the remainder of the division of the numerator by the denominator is zero. If the remainder is zero, the function returns `True`, otherwise it returns `False`.
