
Here is a self-contained Python script that solves the problem:
```
def right_angle_triangle(a, b, c):
    """
    Given the lengths of the three sides of a triangle. Return True if the three
    sides form a right-angled triangle, False otherwise.
    A right-angled triangle is a triangle in which one angle is right angle or 
    90 degree.
    Example:
    right_angle_triangle(3, 4, 5) == True
    right_angle_triangle(1, 2, 3) == False
    """
    if a**2 + b**2 == c**2:
        return True
    else:
        return False
```
Explanation:

The script defines a function `right_angle_triangle` that takes three arguments `a`, `b`, and `c`, which represent the lengths of the three sides of a triangle. The function first calculates the sum of the squares of the three sides using the formula `a**2 + b**2 + c**2`. If this sum is equal to the square of the length of the third side `c`, then the three sides form a right-angled triangle, and the function returns `True`. Otherwise, the function returns `False`.

The function is tested using the examples provided in the problem statement.