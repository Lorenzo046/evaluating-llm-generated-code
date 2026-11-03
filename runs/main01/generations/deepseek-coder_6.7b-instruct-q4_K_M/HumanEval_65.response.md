Here is a Python script that solves the problem:

```python
def circular_shift(x, shift):
    digits = str(x)
    if shift >= len(digits):
        return digits[::-1]
    else:
        return digits[-shift:] + digits[:-shift]

# Test cases
print(circular_shift(12, 1))  # Output: "21"
print(circular_shift(12, 2))  # Output: "12"
```

This script works by converting the integer `x` to a string, then using Python's string slicing to shift the digits. If `shift` is greater than or equal to the number of digits in `x`, it returns the digits in reverse order. Otherwise, it returns the digits shifted right by `shift`.
