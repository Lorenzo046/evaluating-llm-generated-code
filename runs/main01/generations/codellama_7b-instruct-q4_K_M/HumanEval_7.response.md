
Here is a self-contained Python script that solves the problem:
```
from typing import List

def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring
    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [s for s in strings if substring in s]
```
Explanation:

* The function `filter_by_substring` takes two arguments: `strings` (a list of strings) and `substring` (a string).
* It uses list comprehension to create a new list of strings that contain the `substring`.
* The list comprehension iterates over the `strings` list and checks if the `substring` is in each string using the `in` operator. If it is, the string is added to the new list.
* The function returns the new list of strings that contain the `substring`.

Test cases:

* `filter_by_substring([], 'a')`: This should return an empty list, since there are no strings in the input list that contain the substring 'a'.
* `filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')`: This should return a list containing the strings 'abc', 'bacd', and 'array', since all of these strings contain the substring 'a'.