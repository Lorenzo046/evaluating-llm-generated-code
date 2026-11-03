Here is a Python script that solves the problem:

```python
def count_distinct_characters(string: str) -> int:
    """ Given a string, find out how many distinct characters 
    (regardless of case) does it consist of
    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    """
    distinct_characters = set(string.lower())
    count = sum(1 for char in distinct_characters if char.isalpha())
    return count

# Test cases
print(count_distinct_characters('xyzXYZ'))  # Output: 3
print(count_distinct_characters('Jerry'))  # Output: 4
```

This script works by first converting the input string to lowercase and creating a set of its characters. A set in Python is a data structure that only contains unique elements, so this automatically removes any duplicate characters. Then it counts the number of alphabet characters in the set.

Please note that this script considers only alphabet characters as distinct. If you want to consider digits, whitespace, punctuation, etc., as distinct characters, you can modify the script accordingly.
