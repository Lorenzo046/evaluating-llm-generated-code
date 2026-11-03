Here is a Python script that solves the problem:

```python
def find_max(words):
    max_unique_chars = 0
    max_word = ''
    for word in words:
        unique_chars = len(set(word))
        if unique_chars > max_unique_chars:
            max_unique_chars = unique_chars
            max_word = word
        elif unique_chars == max_unique_chars:
            max_word = min(max_word, word)
    return max_word

print(find_max(["name", "of", "string"]))  # Output: "string"
print(find_max(["name", "enam", "game"]))  # Output: "enam"
print(find_max(["aaaaaaa", "bb", "cc"]))  # Output: "aaaaaaa"
```

This script defines a function `find_max` that takes a list of words as input. It iterates over each word in the list, calculates the number of unique characters in the word, and keeps track of the word with the maximum number of unique characters. If multiple words have the same maximum number of unique characters, it chooses the one that comes first in lexicographical order. The function then returns the word with the maximum number of unique characters.
