Here is a Python script that solves the problem:

```python
from typing import List

def func(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> func([], 'a')
    []
    >>> func(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [s for s in strings if s.startswith(prefix)]

# Test the function
print(func([], 'a'))  # Output: []
print(func(['abc', 'bcd', 'cde', 'array'], 'a'))  # Output: ['abc', 'array']
```

This script defines a function `func` that takes a list of strings and a prefix as input, and returns a new list that only includes the strings from the input list that start with the given prefix. The function uses a list comprehension to achieve this. The `startswith` method of the string class is used to check if a string starts with the given prefix.
