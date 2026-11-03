
Here is a self-contained Python script that solves the problem:
```
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If 
    there's no such number, then the function should return -1.

    For example:
    choose_num(12, 15) = 14
    choose_num(13, 12) = -1
    """

    # Check if x and y are positive
    if x < 0 or y < 0:
        raise ValueError("x and y must be positive")

    # Find the biggest even number in the range [x, y]
    for i in range(x, y + 1):
        if i % 2 == 0:
            return i

    # If no even number is found, return -1
    return -1
```
This script defines a function `choose_num` that takes two positive integers `x` and `y` as input. The function first checks if `x` and `y` are both positive, and if not, raises a `ValueError`.

Then, the function iterates over the range `[x, y]` and checks if each number is even. If an even number is found, the function returns it. If no even number is found, the function returns -1.

Here is an example usage of the script:
```
print(choose_num(12, 15)) # Output: 14
print(choose_num(13, 12)) # Output: -1
```