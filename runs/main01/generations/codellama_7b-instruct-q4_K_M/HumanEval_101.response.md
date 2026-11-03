
Here is a self-contained Python script that solves the problem:
```
def words_string(s):
    """
    You will be given a string of words separated by commas or spaces. Your task is
    to split the string into words and return an array of the words.
    
    For example:
    words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]
    """
    return s.split()
```
This script uses the `split()` method of the string `s` to split it into a list of words. The `split()` method takes an optional argument, which is a string that specifies the separator to use. In this case, we are using the default separator, which is a space character. The `split()` method returns a list of the words in the string.