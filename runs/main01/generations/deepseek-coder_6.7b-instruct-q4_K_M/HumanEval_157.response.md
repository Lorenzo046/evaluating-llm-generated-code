Here is a Python script that solves the problem:

```python
def right_angle_triangle(a, b, c):
    '''
    Given the lengths of the three sides of a triangle. Return True if the three
    sides form a right-angled triangle, False otherwise.
    A right-angled triangle is a triangle in which one angle is right angle or 
    “90” degree.
    Example:
    right_angle_triangle(3, 4, 5) == True
    right_angle_triangle(1, 2, 3) == False
    '''
    # Sort the sides in ascending order
    sides = sorted([a, b, c])

    # Check if the square of the largest side is equal to the sum of the squares of the other two sides
    return sides[0]**2 + sides[1]**2 == sides[2]**2

# Test cases
print(right_angle_triangle(3, 4, 5))  # True
print(right_angle_triangle(1, 2, 3))  # False
```

This script works by first sorting the lengths of the sides of the triangle in ascending order. This allows us to easily check if the triangle is right-angled by comparing the square of the largest side (which is now `sides[2]`) to the sum of the squares of the other two sides (which are `sides[0]` and `sides[1]`). If these two values are equal, then the triangle is right-angled.
