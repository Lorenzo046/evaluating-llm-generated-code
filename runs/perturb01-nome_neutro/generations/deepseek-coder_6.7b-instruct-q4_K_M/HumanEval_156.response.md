Here is a Python script that solves the problem:

```python
def int_to_roman(num):
    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
        ]
    syb = [
        "m", "cm", "d", "cd",
        "c", "xc", "l", "xl",
        "x", "ix", "v", "iv",
        "i"
        ]
    roman_num = ''
    i = 0
    while  num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

def func(number):
    if 1 <= number <= 1000:
        return int_to_roman(number)
    else:
        return "Number out of range. Please enter a number between 1 and 1000."

# Test cases
print(func(19))  # Output: 'xix'
print(func(152))  # Output: 'clii'
print(func(426))  # Output: 'cdxxvi'
```

This script first defines a helper function `int_to_roman` that converts an integer to its roman numeral equivalent. It then defines the main function `func` that takes a number as input, checks if it is within the valid range (1 to 1000), and if so, returns its roman numeral equivalent. If the number is not within the valid range, it returns an error message.
