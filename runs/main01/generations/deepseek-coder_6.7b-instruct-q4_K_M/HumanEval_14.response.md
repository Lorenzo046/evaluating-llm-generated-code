Here is a Python script that solves the problem:

```python
from typing import List

def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    return [string[:i] for i in range(1, len(string) + 1)]

# Test the function
print(all_prefixes('abc'))
```

This script uses a list comprehension to generate all prefixes of the input string. The range function is used to generate indices from 1 to the length of the string (inclusive). The string slicing operation is used to generate the prefixes. The result is a list of all prefixes from shortest to longest of the input string.
