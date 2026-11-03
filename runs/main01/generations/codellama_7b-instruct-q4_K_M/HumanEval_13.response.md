
Here is a self-contained Python script that solves the problem:
```
def greatest_common_divisor(a, b):
    """
    Return a greatest common divisor of two integers a and b
    """
    if a == 0:
        return b
    if b == 0:
        return a
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a
```
This script defines a function `greatest_common_divisor` that takes two integers `a` and `b` as input and returns their greatest common divisor. The function uses a simple iterative algorithm to find the greatest common divisor.

The function first checks if either `a` or `b` is equal to 0. If so, it returns the other number. This is because the greatest common divisor of two numbers is 1 if and only if one of the numbers is 0.

Otherwise, the function enters a loop where it repeatedly subtracts the smaller number from the larger number until the smaller number is 0. At this point, the larger number is the greatest common divisor.

The function then returns the greatest common divisor.

Here is an example of how to use the function:
```
print(greatest_common_divisor(3, 5)) # prints 1
print(greatest_common_divisor(25, 15)) # prints 5
```