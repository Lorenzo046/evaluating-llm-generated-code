
Here is a self-contained Python script that solves the problem:
```
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    """
    return [string for string in strings if string.startswith(prefix)]


# Test the function
strings = ["apple", "banana", "orange", "grape"]
prefix = "a"
filtered_strings = filter_by_prefix(strings, prefix)
print(filtered_strings)  # Output: ["apple", "banana"]
```
Explanation:

* The `filter_by_prefix` function takes two arguments: `strings` (a list of strings) and `prefix` (a string).
* It uses a list comprehension to iterate over the `strings` list and filter out the strings that do not start with the `prefix`.
* The resulting list is returned by the function.
* The function is tested by calling it with a list of strings and a prefix, and printing the resulting filtered list.