Here is a Python script that solves the problem:

```python
def int_to_mini_roman(num):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= num <= 1000
    """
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
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

# Test the function
print(int_to_mini_roman(1))  # Output: "i"
print(int_to_mini_roman(4))  # Output: "iv"
print(int_to_mini_roman(6))  # Output: "vi"
print(int_to_mini_roman(9))  # Output: "ix"
print(int_to_mini_roman(23))  # Output: "xxiv"
print(int_to_mini_roman(44))  # Output: "xliv"
print(int_to_mini_roman(89))  # Output: "lxxxix"
print(int_to_mini_roman(999))  # Output: "cmxcix"
```

This script defines a function `int_to_mini_roman` that converts a given integer to its roman numeral equivalent. The function uses a while loop to iterate over the list of roman numeral values and their corresponding symbols. For each value, it appends the corresponding symbol to the roman numeral string as many times as the integer can be divided by that value. The remainder of the integer is then subtracted from it. This process continues until the integer becomes zero. The function finally returns the roman numeral string.
