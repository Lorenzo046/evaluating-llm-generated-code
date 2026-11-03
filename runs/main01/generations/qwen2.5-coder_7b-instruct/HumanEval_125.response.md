```
python
def split_words(txt):
    # Check for whitespace
    if ' ' in txt:
        return txt.split()
    # Check for commas
    elif ',' in txt:
        return txt.split(',')
    # Count odd-positioned lowercase letters
    else:
        return sum(1 for char in txt if char.islower() and (ord(char) - ord('a')) % 2 == 1)

# Test cases
print(split_words("Hello world!"))  # ➞ ["Hello", "world!"]
print(split_words("Hello,world!"))  # ➞ ["Hello", "world!"]
print(split_words("abcdef"))        # ➞ 3
```