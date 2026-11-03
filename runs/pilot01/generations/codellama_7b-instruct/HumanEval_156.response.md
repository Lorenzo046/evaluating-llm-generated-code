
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
    if not 1 <= number <= 1000:
        raise ValueError("Number must be between 1 and 1000")

    roman_numerals = ["m", "cm", "d", "cd", "c", "xc", "l", "xl", "x", "ix", "v", "iv", "i"]
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]

    roman_numeral = ""
    while number > 0:
        for i in range(len(values)):
            if number >= values[i]:
                number -= values[i]
                roman_numeral += roman_numerals[i]
                break

    return roman_numeral
```
This script defines a function `int_to_mini_roman` that takes a positive integer `number` as input and returns its roman numeral equivalent as a string in lowercase. The function uses a list of roman numerals and their corresponding values to generate the roman numeral representation of the input number.

The function first checks if the input number is within the valid range of 1 to 1000. If it is not, it raises a `ValueError` with an appropriate message.

Next, the function initializes two lists: `roman_numerals` and `values`. `roman_numerals` contains the roman numerals in lowercase, and `values` contains the corresponding values for each roman numeral.

The function then enters a loop where it iterates over the values in `values` and checks if the input number is greater than or equal to each value. If it is, the function subtracts the corresponding value from the input number and appends the corresponding roman numeral to the `roman_numeral` string.

Once the loop is complete, the function returns the `roman_numeral` string.

For example, if the input number is 19, the function will return the string `'xix'`. If the input number is 152, the function will return the string `'clii'`. If the input number is 426, the function will return the string `'cdxxvi'`.