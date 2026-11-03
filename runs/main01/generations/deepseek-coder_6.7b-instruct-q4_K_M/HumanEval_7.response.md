Here is a Python script that solves the problem:

```python
from typing import List

def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring
    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [s for s in strings if substring in s]

# Test the function
print(filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a'))
```

This script uses a list comprehension to filter the input list of strings. It checks if the substring is in each string using the `in` keyword, and if it is, it adds the string to the output list.
