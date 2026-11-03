Here is a Python script that solves the problem:

```python
def select_words(s, n):
    vowels = "aeiouAEIOU"
    words = s.split()
    consonants = [word for word in words if sum(1 for char in word if char not in vowels) == n]
    return consonants

# Test cases
print(select_words("Mary had a little lamb", 4))  # ["little"]
print(select_words("Mary had a little lamb", 3))  # ["Mary", "lamb"]
print(select_words("simple white space", 2))  # []
print(select_words("Hello world", 4))  # ["world"]
print(select_words("Uncle sam", 3))  # ["Uncle"]
```

This script first splits the input string `s` into a list of words. Then it creates a list of words that contain exactly `n` consonants. The number of consonants in a word is determined by counting the number of characters that are not vowels. The function then returns this list of words.
