
Here is a self-contained Python script that solves the problem:
```
from typing import List, Any

def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
    return [value for value in values if isinstance(value, int)]
```
This script defines a function `filter_integers` that takes a list of any Python values as input and returns a list of only the integers in the input list. The function uses a list comprehension to iterate over the input list and filter out any values that are not integers. The `isinstance` function is used to check if each value is an integer.