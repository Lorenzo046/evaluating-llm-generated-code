Here is a Python script that solves the problem:

```python
def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return ''.join([char.upper() if char.islower() else char.lower() for char in string])

# Test the function
print(flip_case('Hello'))  # Output: 'hELLO'
```

This script defines a function `flip_case` that takes a string as input and returns a new string where all lowercase characters are converted to uppercase and all uppercase characters are converted to lowercase. The function uses a list comprehension to iterate over each character in the input string, checks if it's lowercase or uppercase using the `islower` method, and converts it to the opposite case using the `upper` and `lower` methods. The resulting characters are then joined together into a single string using the `join` method.

The last two lines of the script are used to test the function with the example string 'Hello'. The output of the function is printed to the console.
