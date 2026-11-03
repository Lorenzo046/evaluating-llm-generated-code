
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
Explanation:

* The `from typing import List` statement imports the `List` type from the `typing` module.
* The `def concatenate(strings: List[str]) -> str` function definition specifies that the `concatenate` function takes a list of strings as input and returns a string.
* The `>>>` syntax is used to indicate that the function should be tested with different inputs.
* The first test case `concatenate([])` checks that the function returns an empty string when given an empty list of strings.
* The second test case `concatenate(['a', 'b', 'c'])` checks that the function returns the concatenation of the three strings when given a list of three strings.
* The `return ''.join(strings)` statement concatenates the list of strings using the `join` method of the `str` class, and returns the result.

Note: The `>>>` syntax is not a standard Python syntax, it is used by the `doctest` module to test the function.