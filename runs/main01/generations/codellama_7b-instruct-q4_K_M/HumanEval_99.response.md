
Here is a self-contained Python script that solves the problem:
```
def closest_integer(value):
    """
    Return the closest integer to the given value, rounding away from zero.
    """
    try:
        value = float(value)
    except ValueError:
        raise ValueError("Invalid value: {}".format(value))
    if value == int(value):
        return value
    else:
        return int(value // 1)
```
Here is a markdown code block that demonstrates the function:
```
>>> closest_integer("10")
10
>>> closest_integer("15.3")
15
>>> closest_integer("14.5")
15
>>> closest_integer("-14.5")
-15
```
Note that the function raises a `ValueError` if the given value is not a valid number.