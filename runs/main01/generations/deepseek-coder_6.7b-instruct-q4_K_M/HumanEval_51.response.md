Here is the Python script that solves the problem:

```python
def remove_vowels(text):
    vowels = 'aeiouAEIOU'
    return ''.join([char for char in text if char not in vowels])

# Test cases
print(remove_vowels(''))  # ''
print(remove_vowels("abcdef\nghijklm"))  # 'bcdf\nghjklm'
print(remove_vowels('abcdef'))  # 'bcdf'
print(remove_vowels('aaaaa'))  # ''
print(remove_vowels('aaBAA'))  # 'B'
print(remove_vowels('zbcd'))  # 'zbcd'
```

This script defines a function `remove_vowels` that takes a string as input and returns a string with all vowels removed. It does this by using a list comprehension to iterate over each character in the input string, and only includes it in the output string if it is not a vowel. The `join` function is used to concatenate the characters back into a single string.

The test cases at the end of the script demonstrate that the function works as expected.
