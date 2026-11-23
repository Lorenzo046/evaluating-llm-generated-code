Sure, here is a Python script that solves the problem:

```python
from typing import List

def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    """
    return [s for s in strings if s.startswith(prefix)]

# Test the function
strings = ["apple", "banana", "cherry", "date", "appletree"]
prefix = "app"
print(filter_by_prefix(strings, prefix))  # Output: ['apple', 'appletree']
```

This script defines a function `filter_by_prefix` that takes a list of strings and a prefix as input, and returns a new list that only includes the strings that start with the given prefix. The function uses a list comprehension to achieve this. The `startswith` method is used to check if each string starts with the given prefix.
