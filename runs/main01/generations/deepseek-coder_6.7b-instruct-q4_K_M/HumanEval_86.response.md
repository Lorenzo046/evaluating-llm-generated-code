Here is a Python script that solves the problem:

```python
def anti_shuffle(s):
    words = s.split(' ')
    ordered_words = [''.join(sorted(word)) for word in words]
    return ' '.join(ordered_words)

# Test cases
print(anti_shuffle('Hi'))  # returns 'Hi'
print(anti_shuffle('hello'))  # returns 'ehllo'
print(anti_shuffle('Hello World!!!'))  # returns 'Hello !!!Wdlor'
```

This script works by first splitting the input string into a list of words. It then sorts each word alphabetically by ASCII value and joins them back together with spaces in between. The result is a string where all words are replaced by a new word where all the characters are arranged in ascending order based on ASCII value.
