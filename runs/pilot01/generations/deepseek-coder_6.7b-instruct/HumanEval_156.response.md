Here is a Python script that solves the problem:

```python
def int_to_mini_roman(number):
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
    while  number > 0:
        for _ in range(number // val[i]):
            roman_num += syb[i]
            number -= val[i]
        i += 1
    return roman_num

# Test cases
print(int_to_mini_roman(19))  # 'xix'
print(int_to_mini_roman(152))  # 'clii'
print(int_to_mini_roman(426))  # 'cdxxvi'
```

This script uses a lookup table to map integers to roman numerals. It iterates over the lookup table, appending the corresponding roman numeral to the result string for each integer that can be subtracted from the input number. The iteration continues until the input number becomes zero.

Please note that the function `int_to_mini_roman` does not handle the case where the input number is out of the range 1 to 1000. If you need to handle such cases, you can add a check at the beginning of the function.
