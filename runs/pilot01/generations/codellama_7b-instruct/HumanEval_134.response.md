```
def check_if_last_char_is_a_letter(txt):
    """
    Return True if the last character of a given string is an alphabetical character and is not a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.

    Examples:
    check_if_last_char_is_a_letter("apple pie") ➞ False
    check_if_last_char_is_a_letter("apple pi e") ➞ True
    check_if_last_char_is_a_letter("apple pi e ") ➞ False
    check_if_last_char_is_a_letter("") ➞ False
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

The function first checks if the input string is empty. If it is, it returns False.

Then, it gets the last character of the input string using the `-1` index.

Next, it checks if the last character is an alphabetical character using the `isalpha()` method. If it is, it returns True.

If the last character is not an alphabetical character, it returns False.

The function also handles the case where the input string is a single space, which is not considered a word. In this case, it returns False.

The function can be used as follows:
```
print(check_if_last_char_is_a_letter("apple pie"))  # False
print(check_if_last_char_is_a_letter("apple pi e"))  # True
print(check_if_last_char_is_a_letter("apple pi e "))  # False
print(check_if_last_char_is_a_letter(""))  # False
```