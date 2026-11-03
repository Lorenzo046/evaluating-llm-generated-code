Here is a Python script that solves the problem:

```python
def closest_integer(value):
    '''
    Create a function that takes a value  (string) representing a number
    and returns the closest integer to it. If the number is equidistant
    from two integers, round it away from zero.

    Examples
    >>> closest_integer("10")
    10
    >>> closest_integer("15.3")
    15

    Note:
    Rounding away from zero means that if the given number is equidistant
    from two integers, the one you should return is the one that is the
    farthest from zero. For example closest_integer("14.5") should
    return 15 and closest_integer("-14.5") should return -15.
    '''
    num = float(value)
    if num > 0:
        return int(num) if num - int(num) < 0.5 else int(num) + 1
    else:
        return int(num) if int(num) - num < 0.5 else int(num) - 1

# Test cases
print(closest_integer("10"))  # 10
print(closest_integer("15.3"))  # 15
print(closest_integer("14.5"))  # 15
print(closest_integer("-14.5"))  # -15
```

This script defines a function `closest_integer` that takes a string `value` representing a number. It converts the string to a float `num`. If `num` is greater than 0, it checks if the decimal part of `num` is less than 0.5. If it is, it returns the integer part of `num`. Otherwise, it returns the integer part of `num` plus 1. If `num` is less than or equal to 0, it does the same thing but subtracts 1 instead of adding 1.
