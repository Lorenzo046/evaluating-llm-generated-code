
Here is a self-contained Python script that solves the problem:
```
def check_if_last_char_is_a_letter(txt):
    """
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.
    """
    if txt[-1].isalpha() and txt[-1] not in txt.split():
        return True
    else:
        return False
```
Explanation:

* The function `check_if_last_char_is_a_letter` takes a string `txt` as input.
* The function first checks if the last character of the string is an alphabetical character using the `isalpha()` method.
* If the last character is an alphabetical character, the function checks if it is not a part of a word by checking if it is not in the list of words obtained by splitting the string using the `split()` method.
* If the last character is not an alphabetical character or it is a part of a word, the function returns `False`.
* Otherwise, the function returns `True`.

Example usage:
```
print(check_if_last_char_is_a_letter("hello world")) # Output: True
print(check_if_last_char_is_a_letter("hello world!")) # Output: False
```