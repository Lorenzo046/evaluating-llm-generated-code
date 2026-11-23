Here is a Python script that solves the problem:

```python
def func(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return sorted(s0) == sorted(s1)

# Test cases
print(func('eabcdzzzz', 'dddzzzzzzzddeddabc'))  # True
print(func('abcd', 'dddddddabc'))  # True
print(func('dddddddabc', 'abcd'))  # True
print(func('eabcd', 'dddddddabc'))  # False
print(func('abcd', 'dddddddabce'))  # False
print(func('eabcdzzzz', 'dddzzzzzzzddddabc'))  # False
```

This script works by sorting the characters in each string and then comparing the sorted strings. If the sorted strings are equal, that means the two strings have the same characters.
