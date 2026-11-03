
Here is a self-contained Python script that solves the problem:
```
from typing import List, Optional

def longest(strings: List[str]) -> Optional[str]:
    """ Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
    if not strings:
        return None
    return max(strings, key=len)
```
Explanation:

* The function `longest` takes a list of strings as input and returns an optional string.
* The function first checks if the input list is empty. If it is, it returns `None`.
* If the input list is not empty, it uses the `max` function with the `key` argument set to `len` to find the longest string in the list.
* The `len` function is used to get the length of each string in the list.
* The `max` function returns the longest string in the list.
* The function returns the longest string in the list.

Testing:
```
>>> longest([])
None
>>> longest(['a', 'b', 'c'])
'a'
>>> longest(['a', 'bb', 'ccc'])
'ccc'
```