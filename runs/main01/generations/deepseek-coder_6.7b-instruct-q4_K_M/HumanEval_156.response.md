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
        'm', 'cm', 'd', 'cd',
        'c', 'xc', 'l', 'xl',
        'x', 'ix', 'v', 'iv',
        'i'
        ]
    roman_num = ''
    i = 0
    while  number > 0:
        for _ in range(number // val[i]):
            roman_num += syb[i]
            number -= val[i]
        i += 1
    return roman_to_mini(roman_num)

def roman_to_mini(roman_num):
    roman_num = roman_num.replace('iiii', 'iv')
    roman_num = roman_num.replace('cccc', 'cd')
    roman_num = roman_num.replace('viv', 'ix')
    roman_num = roman_num.replace('lxl', 'xc')
    roman_num = roman_num.replace('dcd', 'cm')
    return roman_num

print(int_to_mini_roman(19))  # 'xix'
print(int_to_mini_roman(152))  # 'clii'
print(int_to_mini_roman(426))  # 'cdxxvi'
```

This script first converts the integer to its roman numeral equivalent using a while loop and a list of roman numerals and their corresponding values. It then simplifies the roman numeral to its mini form by replacing 'iiii' with 'iv', 'cccc' with 'cd', 'viv' with 'ix', 'lxl' with 'xc', and 'dcd' with 'cm'.
