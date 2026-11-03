
Here is a self-contained Python script that solves the problem:
```
def change_base(x: int, base: int):
    """Change numerical base of input number x to base.
    return string representation after the conversion.
    base numbers are less than 10.
    """
    if base < 2 or base > 9:
        raise ValueError("Base must be between 2 and 9")
    if x < 0:
        raise ValueError("Negative numbers are not supported")
    result = ""
    while x > 0:
        result = str(x % base) + result
        x //= base
    return result
```
This script defines a function `change_base` that takes two arguments: `x` and `base`. The function first checks if the base is between 2 and 9, and if the number `x` is negative. If either of these conditions is not met, the function raises a `ValueError`.

If both conditions are met, the function uses a loop to convert the number `x` to the desired base. It uses the modulo operator (`%`) to get the remainder of `x` divided by `base`, and the floor division operator (`//`) to get the quotient of `x` divided by `base`. It then appends the remainder to the result string and updates `x` to the quotient.

Finally, the function returns the result string.

Here are some examples of how to use the function:
```
>>> change_base(8, 3)
'22'
>>> change_base(8, 2)
'1000'
>>> change_base(7, 2)
'111'
```