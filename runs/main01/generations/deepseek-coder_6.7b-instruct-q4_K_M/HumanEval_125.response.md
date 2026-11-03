Here is a Python script that solves the problem:

```python
def split_words(txt):
    if ' ' in txt:
        return txt.split(' ')
    elif ',' in txt:
        return txt.split(',')
    else:
        return sum(1 for c in txt if c.islower() and (ord(c) - ord('a')) % 2 != 0)

# Test cases
print(split_words("Hello world!"))  # ➞  ["Hello", "world!"]
print(split_words("Hello,world!"))  # ➞  ["Hello", "world!"]
print(split_words("abcdef"))  # ➞ 3
```

This script first checks if there are any whitespace characters in the input string. If there are, it splits the string on these characters and returns the resulting list of words. If there are no whitespace characters, it checks for commas. If there are, it splits the string on these characters and returns the resulting list of words. If there are no whitespace or commas, it counts the number of lower-case letters with odd order in the alphabet and returns this count.
