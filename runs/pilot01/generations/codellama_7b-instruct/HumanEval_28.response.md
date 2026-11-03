
Here is a self-contained Python script that solves the problem:
```
from typing import List

def concatenate(strings: List[str]) -> str:
    """ Concatenate list of strings into a single string
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    return ''.join(strings)
```
This script defines a function `concatenate` that takes a list of strings as input and returns a single string that is the concatenation of all the strings in the list. The function uses the `join` method of the `str` class to concatenate the strings.

The script also includes some test cases using the `doctest` module to verify that the function works as expected. The test cases are marked with the `>>>` symbol and are used to test the function with different inputs.

To use this script, save it to a file with a `.py` extension (e.g., `concatenate.py`) and run it using the Python interpreter. For example, you can run it in a terminal or command prompt by typing `python concatenate.py`.