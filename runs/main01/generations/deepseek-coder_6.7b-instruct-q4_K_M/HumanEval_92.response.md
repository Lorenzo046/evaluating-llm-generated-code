Here is a Python script that solves the problem:

```python
def any_int(x, y, z):
    if isinstance(x, int) and isinstance(y, int) and isinstance(z, int):
        if x == y + z or y == x + z or z == x + y:
            return True
    return False

# Test cases
print(any_int(5, 2, 7))  # ➞ True
print(any_int(3, 2, 2))  # ➞ False
print(any_int(3, -2, 1))  # ➞ True
print(any_int(3.6, -2.2, 2))  # ➞ False
```

This script defines a function `any_int` that takes three arguments `x`, `y`, and `z`. It first checks if all three arguments are integers. If they are, it then checks if one of the numbers is equal to the sum of the other two. If this condition is met, the function returns `True`; otherwise, it returns `False`.
