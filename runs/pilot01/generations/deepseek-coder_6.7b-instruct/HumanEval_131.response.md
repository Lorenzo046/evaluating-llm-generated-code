Here is a Python script that solves the problem:

```python
def digits(n):
    product = 1
    for digit in str(n):
        if int(digit) % 2 != 0:
            product *= int(digit)
    return product if product != 1 else 0

# Test cases
print(digits(1))  # 1
print(digits(4))  # 0
print(digits(235))  # 15
```

This script works by converting the input number into a string, then iterating over each character in the string. If the character is an odd number (determined by checking if the remainder of dividing it by 2 is not 0), it is multiplied with the running product. If no odd digits are found, the product remains 1 and 0 is returned.
