
Here is a self-contained Python script that solves the problem:
```
def check_if_last_char_is_a_letter(txt):
    """
    Return True if the last character of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    """
    if len(txt) == 0:
        return False
    last_char = txt[-1]
    if last_char.isalpha():
        return True
    else:
        return False
```
Explanation:

* The function first checks if the input string is empty. If it is, it returns False immediately.
* If the input string is not empty, it extracts the last character using the `-1` index.
* It then checks if the last character is an alphabetical character using the `isalpha()` method. If it is, it returns True.
* If the last character is not an alphabetical character, it returns False.

Note that this function assumes that the input string is a single word, and does not handle cases where the input string contains multiple words. If you need to handle such cases, you may need to modify the function accordingly.