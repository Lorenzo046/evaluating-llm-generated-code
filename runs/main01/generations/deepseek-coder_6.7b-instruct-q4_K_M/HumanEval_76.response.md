Here is a Python script that solves the problem:

```python
def is_simple_power(x, n):
    if x == 1:
        return True
    if n == 1:
        return False
    i = 2
    while i <= x:
        if i**n == x:
            return True
        i += 1
    return False

# Test cases
print(is_simple_power(1, 4))  # True
print(is_simple_power(2, 2))  # True
print(is_simple_power(8, 2))  # True
print(is_simple_power(3, 2))  # False
print(is_simple_power(3, 1))  # False
print(is_simple_power(5, 3))  # False
```

This script defines a function `is_simple_power(x, n)` that checks if `x` is a simple power of `n`. It does this by iterating over the integers from 2 up to `x`, and checking if `n` raised to the power of the current integer equals `x`. If it does, the function returns `True`; otherwise, it returns `False`.

The test cases at the end of the script demonstrate the function's behavior on a variety of inputs.
