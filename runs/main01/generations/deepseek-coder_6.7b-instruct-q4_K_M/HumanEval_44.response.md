Here is a Python script that solves the problem:

```python
def change_base(x: int, base: int) -> str:
    """Change numerical base of input number x to base.
    return string representation after the conversion.
    base numbers are less than 10.
    """
    if not 2 <= base <= 10:
        raise ValueError("Base must be between 2 and 10")
    if x == 0:
        return '0'
    digits = []
    while x:
        x, remainder = divmod(x, base)
        digits.append(str(remainder))
    return ''.join(reversed(digits))

# Test cases
print(change_base(8, 3))  # Output: '22'
print(change_base(8, 2))  # Output: '1000'
print(change_base(7, 2))  # Output: '111'
```

This script defines a function `change_base` that takes two arguments: `x`, the number to be converted, and `base`, the base to which `x` should be converted. The function uses a while loop to repeatedly divide `x` by `base` and append the remainder to a list of digits. The function then returns the string representation of these digits in reverse order. If `base` is not between 2 and 10, the function raises a `ValueError`.

The test cases at the end of the script demonstrate the function's functionality.
