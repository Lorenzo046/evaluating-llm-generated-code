
Here is a self-contained Python script that solves the problem:
```
def triangle_area(a, h):
    """Given length of a side and high return area for a triangle.
    >>> triangle_area(5, 3)
    7.5
    """
    return (a * h) / 2
```
This script defines a function `triangle_area` that takes two arguments: `a` and `h`. The function calculates the area of a triangle by multiplying the length of a side by half the height, and returns the result.

The script also includes a doctest to test the function. The doctest is a way to write examples of how to use the function, and the script will check that the examples work as expected. In this case, the doctest checks that `triangle_area(5, 3)` returns `7.5`.

To use this script, you can copy and paste it into a Python file, and then run the file to test the function. For example, you can run the file from the command line by typing `python my_script.py`.