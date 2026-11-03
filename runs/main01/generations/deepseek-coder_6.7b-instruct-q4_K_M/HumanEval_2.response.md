Here is a Python script that solves the problem:

```python
def truncate_number(number: float) -> float:
    """ Given a positive floating point number, it can be decomposed into
    and integer part  (largest integer smaller than given number) and decimals
    (leftover part always smaller than 1).

    Return the decimal part of the number.
    """
    return number - int(number)

# Test the function
print(truncate_number(3.5))  # Output: 0.5
```

This script defines a function `truncate_number` that takes a floating point number as input and returns the decimal part of the number. It does this by subtracting the integer part of the number from the original number. The integer part of the number is obtained using the `int` function, which returns the largest integer less than or equal to the input. The decimal part is the result of the subtraction.
