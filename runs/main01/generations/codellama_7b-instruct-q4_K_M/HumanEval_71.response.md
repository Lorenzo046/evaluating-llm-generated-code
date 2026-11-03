```
def triangle_area(a, b, c):
    """
    Given the lengths of the three sides of a triangle. Return the area of
    the triangle rounded to 2 decimal points if the three sides form a valid triangle. 
    Otherwise return -1
    Three sides make a valid triangle when the sum of any two sides is greater 
    than the third side.
    Example:
    triangle_area(3, 4, 5) == 6.00
    triangle_area(1, 2, 10) == -1
    """
    if a + b > c and b + c > a and c + a > b:
        s = (a + b + c) / 2
        area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
        return round(area, 2)
    else:
        return -1
```
This script defines a function `triangle_area` that takes three side lengths as input and returns the area of the triangle rounded to 2 decimal points if the three sides form a valid triangle. If the three sides do not form a valid triangle, the function returns -1.

The function first checks if the three sides form a valid triangle by checking if the sum of any two sides is greater than the third side. If the three sides do not form a valid triangle, the function returns -1.

If the three sides form a valid triangle, the function calculates the area of the triangle using the formula for the area of a triangle. The formula is based on the half-perimeter of the triangle, which is calculated using the formula `(a + b + c) / 2`. The area is then calculated using the formula `(s * (s - a) * (s - b) * (s - c)) ** 0.5`, where `s` is the half-perimeter.

Finally, the function rounds the area to 2 decimal points using the `round` function and returns the result.