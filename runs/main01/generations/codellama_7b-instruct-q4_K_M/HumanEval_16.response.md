
Here is a self-contained Python script that solves the problem:
```
def count_distinct_characters(string: str) -> int:
    """ Given a string, find out how many distinct characters (regardless of case) does it consist of
    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    """
    return len(set(string.lower()))
```
Explanation:

* The `string.lower()` method converts the input string to lowercase.
* The `set()` function creates a set from the lowercase string, which removes duplicates.
* The `len()` function returns the length of the set, which is the number of distinct characters in the string.

Note: The `str.lower()` method is used to convert the string to lowercase, as the problem statement states that the characters should be considered regardless of case.