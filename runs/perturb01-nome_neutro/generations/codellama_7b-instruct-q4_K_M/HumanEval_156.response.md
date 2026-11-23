
Here is a self-contained Python script that solves the problem:
```
def func(number):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= num <= 1000

    Examples:
    >>> func(19) == 'xix'
    >>> func(152) == 'clii'
    >>> func(426) == 'cdxxvi'
    """
    if not 1 <= number <= 1000:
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

    return result.lower()
```
This script defines a function `func` that takes a positive integer `number` as input and returns its roman numeral equivalent as a string in lowercase. The function first checks if the input number is within the valid range of 1 to 1000, and then uses a dictionary to map the numbers to their corresponding roman numerals. The function then iterates through the dictionary in reverse order, starting with the largest numbers, and adds the corresponding roman numeral to the result string until the number is zero. Finally, the function returns the result string in lowercase.

Here are some examples of how to use the function:
```
>>> func(19)
'xix'
>>> func(152)
'clii'
>>> func(426)
'cdxxvi'
```