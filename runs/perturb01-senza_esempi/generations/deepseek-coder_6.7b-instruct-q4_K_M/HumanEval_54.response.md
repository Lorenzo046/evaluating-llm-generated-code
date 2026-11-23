Sure, here is a Python script that solves the problem:

```python
def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return sorted(s0) == sorted(s1)

# Test the function
print(same_chars("listen", "silent"))  # True
print(same_chars("hello", "world"))  # False
```

This script defines a function `same_chars` that takes two strings as input and returns `True` if they contain the same characters, and `False` otherwise. The function works by sorting the characters in each string and comparing the sorted strings. If the sorted strings are equal, the function returns `True`; otherwise, it returns `False`.
