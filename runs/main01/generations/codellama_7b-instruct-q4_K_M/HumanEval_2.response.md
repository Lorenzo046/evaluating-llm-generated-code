
Here is a self-contained Python script that solves the problem:
```
def truncate_number(number: float) -> float:
    """ Given a positive floating point number, it can be decomposed into
    and integer part (largest integer smaller than given number) and decimals
    (leftover part always smaller than 1).

    Return the decimal part of the number.
    >>> truncate_number(3.5)
    0.5
    """
    integer_part, decimal_part = math.modf(number)
    return decimal_part
```
Explanation:

The `math.modf()` function is used to decompose a floating point number into its integer part and decimal part. The `math.modf()` function returns a tuple containing the integer part and the decimal part.

In this script, we first call the `math.modf()` function with the input number as an argument. This returns a tuple containing the integer part and the decimal part. We then extract the decimal part from the tuple using the `[]` operator.

The `math.modf()` function is a built-in function in Python's `math` module, which is used for mathematical operations. It is a good practice to use built-in functions whenever possible, as they are optimized for performance and are often more readable than custom implementations.