```
python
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
    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syms = [
        "m", "cm", "d", "cd",
        "c", "xc", "l", "xl",
        "x", "ix", "v", "iv",
        "i"
    ]
    roman_num = ''
    i = 0
    while number > 0:
        for _ in range(number // val[i]):
            roman_num += syms[i]
            number -= val[i]
        i += 1
    return roman_num

# Check function to verify the correctness of the solution
def check():
    assert func(19) == 'xix'
    assert func(152) == 'clii'
    assert func(426) == 'cdxxvi'
    print("All tests passed!")

check()
```