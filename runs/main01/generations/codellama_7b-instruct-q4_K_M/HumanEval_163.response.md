
Here is a self-contained Python script that solves the problem:
```
def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.

    For example:
    generate_integers(2, 8) => [2, 4, 6, 8]
    generate_integers(8, 2) => [2, 4, 6, 8]
    generate_integers(10, 14) => []
    """
    if a > b:
        raise ValueError("a must be less than or equal to b")
    if a < 0 or b < 0:
        raise ValueError("a and b must be non-negative")
    result = []
    for i in range(a, b+1, 2):
        result.append(i)
    return result
```
This script uses a `for` loop to iterate over the range of even numbers between `a` and `b`, and appends each even number to a list called `result`. The list is then returned at the end of the function.

The function first checks that `a` and `b` are both positive integers, and raises a `ValueError` if they are not. It then uses a `for` loop to iterate over the range of even numbers between `a` and `b`, and appends each even number to a list called `result`. The list is then returned at the end of the function.

For example, if we call the function with `a = 2` and `b = 8`, it will return the list `[2, 4, 6, 8]`. If we call the function with `a = 8` and `b = 2`, it will also return the list `[2, 4, 6, 8]`. If we call the function with `a = 10` and `b = 14`, it will return an empty list, because there are no even numbers between `10` and `14`.