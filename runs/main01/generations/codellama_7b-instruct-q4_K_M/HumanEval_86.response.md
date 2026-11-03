
Here is a self-contained Python script that solves the problem:
```
def anti_shuffle(s):
    """
    Write a function that takes a string and returns an ordered version of it.
    Ordered version of string, is a string where all words (separated by space)
    are replaced by a new word where all the characters arranged in
    ascending order based on ascii value.
    Note: You should keep the order of words and blank spaces in the sentence.

    For example:
    anti_shuffle('Hi') returns 'Hi'
    anti_shuffle('hello') returns 'ehllo'
    anti_shuffle('Hello World!!!') returns 'Hello !!!Wdlor'
    """
    words = s.split()
    ordered_words = []
    for word in words:
        ordered_word = ''.join(sorted(word))
        ordered_words.append(ordered_word)
    return ' '.join(ordered_words)
```
This script defines a function `anti_shuffle` that takes a string `s` as input and returns an ordered version of it. The function first splits the input string into a list of words using the `split()` method, and then iterates over the list of words to create a new list of ordered words. The `sorted()` method is used to sort the characters of each word in ascending order based on their ASCII value. Finally, the function joins the list of ordered words into a single string using the `join()` method.

Here is an example of how to use the `anti_shuffle` function:
```
print(anti_shuffle('Hello World!!!'))
```
This will output the string `'Hello !!!Wdlor'`, which is the ordered version of the input string.