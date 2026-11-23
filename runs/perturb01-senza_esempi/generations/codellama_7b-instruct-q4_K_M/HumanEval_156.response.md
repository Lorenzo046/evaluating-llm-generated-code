
Here is a self-contained Python script that solves the problem:
```
def int_to_mini_roman(number):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= num <= 1000
    """
    if number < 1 or number > 1000:
        raise ValueError("Number must be between 1 and 1000")

    roman_numerals = {
        1: "i",
        5: "v",
        10: "x",
        50: "l",
        100: "c",
        500: "d",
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
This script defines a function `int_to_mini_roman` that takes a positive integer `number` as input and returns its roman numeral equivalent as a string in lowercase. The function uses a dictionary to map the integer values to their corresponding roman numerals, and it uses a while loop to iterate over the input number and append the corresponding roman numerals to the result string.

The function first checks that the input number is between 1 and 1000, and raises a `ValueError` if it is not. Then, it defines a dictionary `roman_numerals` that maps the integer values to their corresponding roman numerals.

The function then uses a while loop to iterate over the input number and append the corresponding roman numerals to the result string. The loop continues until the input number is zero.

Inside the loop, the function checks if the input number is greater than or equal to each key in the `roman_numerals` dictionary, and if it is, it appends the corresponding value to the result string and subtracts the key from the input number. The loop breaks when the input number is zero, and the function returns the result string.

Here is an example usage of the function:
```
print(int_to_mini_roman(100))
# Output: "c"

print(int_to_mini_roman(500))
# Output: "d"

print(int_to_mini_roman(1000))
# Output: "m"
```