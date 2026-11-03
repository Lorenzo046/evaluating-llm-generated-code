Here is a Python script that solves the problem:

```python
def triangle_area(a, h):
    """Given length of a side and high return area for a triangle.
    >>> triangle_area(5, 3)
    7.5
    """
    return 0.5 * a * h

# Test the function
print(triangle_area(5, 3))
```

This script defines a function `triangle_area` that calculates the area of a triangle given the length of a side `a` and the height `h`. The formula for the area of a triangle is `0.5 * base * height`. The function returns the area of the triangle. The last line of the script tests the function with the example values `5` and `3`.
