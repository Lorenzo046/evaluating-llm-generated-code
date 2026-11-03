Here is a Python script that solves the problem:

```python
def words_string(s):
    return s.replace(',', '').split()

# Test cases
print(words_string("Hi, my name is John"))  # ["Hi", "my", "name", "is", "John"]
print(words_string("One, two, three, four, five, six"))  # ["One", "two", "three", "four", "five", "six"]
```

This script works by first replacing all commas in the string with nothing (i.e., removing them), and then splitting the resulting string into words using the `split()` method, which splits a string into words at each space. The result is a list of words.
