
Here is a self-contained Python script that solves the problem:
```
def func(txt):
    """
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.

    Examples:
    func("apple pie") ➞ False
    func("apple pi e") ➞ True
    func("apple pi e ") ➞ False
    func("") ➞ False
    """
    if txt == "":
        return False
    if txt[-1].isalpha() and txt.rfind(" ") == -1:
        return True
    else:
        return False
```
Explanation:

* The function `func` takes a string `txt` as input.
* The function first checks if the input string is empty. If it is, it returns `False`.
* If the input string is not empty, the function checks if the last character of the string is an alphabetical character using the `isalpha()` method.
* If the last character is an alphabetical character, the function checks if it is not a part of a word using the `rfind()` method. The `rfind()` method returns the index of the last occurrence of a substring in a string, or `-1` if the substring is not found. If the last character is not a part of a word, the function returns `True`.
* Otherwise, the function returns `False`.

Note: The `rfind()` method is used to find the last occurrence of a substring in a string. The `rfind()` method is used because it is more efficient than using the `find()` method, which finds the first occurrence of a substring in a string. The `rfind()` method is also used because it returns the index of the last occurrence of a substring, which is useful for determining if a character is not a part of a word.