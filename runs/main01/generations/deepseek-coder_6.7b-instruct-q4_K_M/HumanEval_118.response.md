Here is a Python script that solves the problem:

```python
def get_closest_vowel(word):
    vowels = "AEIOUaeiou"
    for i in range(len(word) - 2, 0, -1):
        if word[i] in vowels and word[i-1] not in vowels and word[i+1] not in vowels:
            return word[i]
    return ""

# Test cases
print(get_closest_vowel("yogurt"))  # "u"
print(get_closest_vowel("FULL"))  # "U"
print(get_closest_vowel("quick"))  # ""
print(get_closest_vowel("ab"))  # ""
```

This script works by iterating over the word from right to left (excluding the first and last characters). For each character, it checks if it is a vowel and the characters to its left and right are not vowels. If it finds such a character, it returns it. If it doesn't find any, it returns an empty string.
