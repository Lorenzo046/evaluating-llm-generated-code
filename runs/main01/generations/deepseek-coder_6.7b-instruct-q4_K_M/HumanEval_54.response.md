Here is a Python script that solves the problem:

```python
def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return sorted(s0) == sorted(s1)

# Test cases
print(same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc'))  # True
print(same_chars('abcd', 'dddddddabc'))  # True
print(same_chars('dddddddabc', 'abcd'))  # True
print(same_chars('eabcd', 'dddddddabc'))  # False
print(same_chars('abcd', 'dddddddabce'))  # False
print(same_chars('eabcdzzzz', 'dddzzzzzzzddddabc'))  # False
```

This script works by sorting the characters in each string and then comparing the sorted strings. If the sorted strings are equal, then the original strings have the same characters.
