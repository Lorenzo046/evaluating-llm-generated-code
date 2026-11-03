Here is a Python script that solves the problem:

```python
def count_upper(s):
    """
    Given a string s, count the number of uppercase vowels in even indices.
    
    For example:
    count_upper('aBCdEf') returns 1
    count_upper('abcdefg') returns 0
    count_upper('dBBE') returns 0
    """
    vowels = 'AEIOU'
    return sum(1 for i in range(0, len(s), 2) if s[i] in vowels)

# Test cases
print(count_upper('aBCdEf'))  # returns 1
print(count_upper('abcdefg'))  # returns 0
print(count_upper('dBBE'))  # returns 0
```

This script defines a function `count_upper` that takes a string `s` as input. It then iterates over the string `s` with a step of 2 (i.e., it only checks the characters at even indices), and counts the number of times an uppercase vowel (`A`, `E`, `I`, `O`, `U`) is found. The function then returns this count.

The test cases at the end of the script demonstrate that the function works as expected.
