```
python
def func(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return set(s0) == set(s1)

# Test cases
print(func('eabcdzzzz', 'dddzzzzzzzddeddabc'))  # True
print(func('abcd', 'dddddddabc'))  # True
print(func('dddddddabc', 'abcd'))  # True
print(func('eabcd', 'dddddddabc'))  # False
print(func('abcd', 'dddddddabce'))  # False
print(func('eabcdzzzz', 'dddzzzzzzzddddabc'))  # False
```