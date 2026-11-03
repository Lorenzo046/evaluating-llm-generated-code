Here is a Python script that solves the problem:

```python
def digitSum(s):
    """
    This function takes a string as input and returns the sum of the ASCII codes of the uppercase characters in the string.

    Examples:
        digitSum("") → 0
        digitSum("abAB") → 131
        digitSum("abcCd") → 67
        digitSum("helloE") → 69
        digitSum("woArBld") → 131
        digitSum("aAaaaXa") → 153
    """
    return sum(ord(c) for c in s if c.isupper())

# Test cases
print(digitSum(""))  # → 0
print(digitSum("abAB"))  # → 131
print(digitSum("abcCd"))  # → 67
print(digitSum("helloE"))  # → 69
print(digitSum("woArBld"))  # → 131
print(digitSum("aAaaaXa"))  # → 153
```

This script defines a function `digitSum` that takes a string `s` as input. It uses a generator expression to iterate over each character `c` in `s`. If `c` is an uppercase letter (determined by the `isupper` method), it adds the ASCII value of `c` (determined by the `ord` function) to the sum. The sum is returned as the result.

The test cases at the end of the script demonstrate the function with various inputs.
