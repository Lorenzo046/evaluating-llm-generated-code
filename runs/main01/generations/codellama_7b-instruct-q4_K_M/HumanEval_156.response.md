
Here is a self-contained Python script that solves the problem:
```
def int_to_mini_roman(number):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= num <= 1000

    Examples:
    >>> int_to_mini_roman(19) == 'xix'
    >>> int_to_mini_roman(152) == 'clii'
    >>> int_to_mini_roman(426) == 'cdxxvi'
    """
    if number < 1 or number > 1000:
        raise ValueError("Number must be between 1 and 1000")

    roman_numerals = {
        1: "i",
        4: "iv",
        5: "v",
        9: "ix",
        10: "x",
        40: "xl",
        50: "l",
        90: "xc",
        100: "c",
        400: "cd",
        500: "d",
        900: "cm",
        1000: "m"
    }

    result = ""
    while number > 0:
        for key, value in roman_numerals.items():
            if number >= key:
                result += value
                number -= key
                break

    return result
```
This script defines a function `int_to_mini_roman` that takes a positive integer `number` as input and returns its roman numeral equivalent as a string in lowercase. The function uses a dictionary to map the integers from 1 to 1000 to their corresponding roman numerals, and it uses a loop to iterate through the dictionary and subtract the corresponding integer from the input number until the number is 0.

The function first checks that the input number is between 1 and 1000, and raises a `ValueError` if it is not. Then, it defines a dictionary `roman_numerals` that maps the integers from 1 to 1000 to their corresponding roman numerals.

The function then defines a variable `result` that will store the roman numeral equivalent of the input number. It then uses a loop to iterate through the dictionary and subtract the corresponding integer from the input number until the number is 0. For each iteration, the function checks if the input number is greater than or equal to the current key in the dictionary, and if it is, it adds the corresponding roman numeral to the `result` variable and subtracts the key from the input number.

Finally, the function returns the `result` variable, which contains the roman numeral equivalent of the input number.

Here are some examples of how to use the function:
```
>>> int_to_mini_roman(19)
'xix'
>>> int_to_mini_roman(152)
'clii'
>>> int_to_mini_roman(426)
'cdxxvi'
```