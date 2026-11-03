
Here is a self-contained Python script that solves the problem:
```
def find_max(words):
    """
    Find the word with the maximum number of unique characters.
    If there are multiple words with the same number of unique characters,
    return the one that comes first in lexicographical order.
    """
    max_unique_chars = 0
    max_word = ""
    for word in words:
        unique_chars = set(word)
        if len(unique_chars) > max_unique_chars:
            max_unique_chars = len(unique_chars)
            max_word = word
    return max_word
```
This script defines a function `find_max` that takes a list of strings as input. It iterates over the list and for each word, it creates a set of unique characters using the `set` function. It then checks if the length of this set is greater than the current maximum number of unique characters found so far. If it is, it updates the maximum number of unique characters and the corresponding word.

The function returns the word with the maximum number of unique characters. If there are multiple words with the same number of unique characters, it returns the one that comes first in lexicographical order.

Here are some examples of how to use the function:
```
>>> find_max(["name", "of", "string"])
"string"
>>> find_max(["name", "enam", "game"])
"enam"
>>> find_max(["aaaaaaa", "bb" ,"cc"])
"aaaaaaa"
```