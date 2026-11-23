Here is a Python script that solves the problem:

```python
def func(a):
    return round(a ** (1. / 3)) ** 3 == abs(a)

# Test cases
print(func(1))  # True
print(func(2))  # False
print(func(-1))  # True
print(func(64))  # True
print(func(0))  # True
print(func(180))  # False
```

This script defines a function `func(a)` that takes an integer `a` as input. The function returns `True` if `a` is a cube of some integer number, and `False` otherwise.

The function works by taking the cube root of `a` (`a ** (1. / 3)`), rounding it to the nearest integer (`round(...)`), and then cubing that result (`rounded_cube ** 3`). If this result is equal to the absolute value of `a` (`abs(a)`), then `a` is a cube of some integer, and the function returns `True`. Otherwise, the function returns `False`.

The test cases at the end of the script test the function with various inputs to verify that it works as expected.
