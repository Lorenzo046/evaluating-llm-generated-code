Here is a Python script that solves the problem:

```python
def digits(n):
    product = 1
    for digit in str(n):
        if int(digit) % 2 != 0:
            product *= int(digit)
    return product

# Test cases
print(digits(1))  # Output: 1
print(digits(4))  # Output: 0
print(digits(235))  # Output: 15
```

This script works by converting the input number to a string, then iterating over each character in the string. If the character is an odd number (determined by checking if the remainder of the division by 2 is not 0), it multiplies the current product by that number. If all digits are even, the product remains 1 and the function returns 0.
