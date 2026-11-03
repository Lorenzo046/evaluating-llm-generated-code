Here is a Python script that solves the problem:

```python
import math

def triangle_area(a, b, c):
    '''
    Given the lengths of the three sides of a triangle. Return the area of
    the triangle rounded to 2 decimal points if the three sides form a valid triangle. 
    Otherwise return -1
    Three sides make a valid triangle when the sum of any two sides is greater 
    than the third side.
    Example:
    triangle_area(3, 4, 5) == 6.00
    triangle_area(1, 2, 10) == -1
    '''
    # Check if the sides form a valid triangle
    if (a < b + c) and (b < a + c) and (c < a + b):
        # Calculate semi-perimeter
        s = (a + b + c) / 2
        # Calculate area using Heron's formula
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        return round(area, 2)
    else:
        return -1

# Test cases
print(triangle_area(3, 4, 5))  # Expected output: 6.00
print(triangle_area(1, 2, 10))  # Expected output: -1
```

This script first checks if the given sides can form a valid triangle. If they can, it calculates the semi-perimeter of the triangle and then uses Heron's formula to calculate the area. The area is then rounded to 2 decimal points. If the sides cannot form a valid triangle, the script returns -1.
