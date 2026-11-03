Here is a Python script that solves the problem:

```python
FIX = """
Add more test cases.
"""

def vowels_count(s):
    """Write a function vowels_count which takes a string representing
    a word as input and returns the number of vowels in the string.
    Vowels in this case are 'a', 'e', 'i', 'o', 'u'. Here, 'y' is also a
    vowel, but only when it is at the end of the given word.

    Example:
    >>> vowels_count("abcde")
    2
    >>> vowels_count("ACEDY")
    3
    """
    vowels = "aeiou"
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    if s[-1].lower() == 'y':
        count += 1
    return count

# Test cases
print(vowels_count("abcde"))  # Output: 2
print(vowels_count("ACEDY"))  # Output: 3
```

This script defines a function `vowels_count` that takes a string `s` as input and returns the number of vowels in `s`. The function iterates over each character in `s`, checking if it is a vowel. If it is, the count is incremented. Finally, if the last character of `s` is 'y' (ignoring case), the count is incremented again. The function is then tested with the strings "abcde" and "ACEDY".
