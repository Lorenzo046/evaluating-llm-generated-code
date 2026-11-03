Here is a Python script that solves the problem:

```python
def choose_num(x, y):
    if x > y:
        return -1
    elif x % 2 == 0:
        return y if y % 2 == 0 else y - 1
    else:
        return y - 1 if y % 2 == 0 else y - 2

# Test cases
print(choose_num(12, 15))  # Output: 14
print(choose_num(13, 12))  # Output: -1
```

This script works by first checking if `x` is greater than `y`. If it is, the function returns `-1` because there are no numbers in the range `[x, y]`.

If `x` is not greater than `y`, the script then checks if `x` is even. If `x` is even, the function checks if `y` is also even. If `y` is also even, the function returns `y`. If `y` is not even, the function subtracts 1 from `y` and returns the result.

If `x` is not even, the function subtracts 1 from `y` if `y` is even, and subtracts 2 from `y` if `y` is not even. The result is then returned.
