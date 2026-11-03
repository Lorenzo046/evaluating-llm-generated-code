
Here is a self-contained Python script that solves the problem:
```
from typing import List

def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [s for s in strings if s.startswith(prefix)]
```
This script defines a function `filter_by_prefix` that takes two arguments: a list of strings `strings` and a string `prefix`. The function returns a new list containing only the strings in `strings` that start with `prefix`.

The function uses a list comprehension to iterate over the elements of `strings` and check if each element starts with `prefix`. If an element starts with `prefix`, it is added to the new list. The list comprehension is then returned as the result of the function.

The function is tested using the doctest module to ensure that it works as expected.