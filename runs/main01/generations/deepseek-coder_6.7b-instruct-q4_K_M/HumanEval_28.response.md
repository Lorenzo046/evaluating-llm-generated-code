Here is a Python script that solves the problem:

```python
from typing import List

def concatenate(strings: List[str]) -> str:
    """ Concatenate list of strings into a single string
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    return ''.join(strings)

# Test cases
print(concatenate([]))  # Expected: ''
print(concatenate(['a', 'b', 'c']))  # Expected: 'abc'
```

This script defines a function `concatenate` that takes a list of strings as input and returns a single string that is the concatenation of all the input strings. The function uses the `join` method of the string class to concatenate the strings. The test cases at the end of the script demonstrate that the function works as expected.
