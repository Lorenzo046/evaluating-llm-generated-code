Here is a Python script that solves the problem:

```python
def multiply(a, b):
    # Extract the unit digits of the numbers
    unit_digit_a = abs(a) % 10
    unit_digit_b = abs(b) % 10

    # Return the product of the unit digits
    return unit_digit_a * unit_digit_b

# Test cases
print(multiply(148, 412))  # should return 16
print(multiply(19, 28))  # should return 72
print(multiply(2020, 1851))  # should return 0
print(multiply(14, -15))  # should return 20
```

This script works by first extracting the unit digit of each number by taking the remainder of the absolute value of the number when divided by 10. It then returns the product of these two unit digits.
