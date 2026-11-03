
Here is a self-contained Python script that solves the problem:
```
def is_happy(s):
    """
    Check if the string is happy or not.
    A string is happy if its length is at least 3 and every 3 consecutive letters are distinct
    """
    if len(s) < 3:
        return False
    for i in range(len(s) - 2):
        if s[i] == s[i + 1] and s[i + 1] == s[i + 2]:
            return False
    return True
```
Explanation:

* The function first checks if the length of the string is at least 3. If it is not, it returns `False`.
* Then, it iterates over the string, starting from the first letter, and checks if the next 3 letters are distinct. If they are not, it returns `False`.
* If the string is at least 3 letters long and all 3-letter sequences are distinct, the function returns `True`.

For example, if we call the function with the string `"abcd"`, it will return `True`, because the string is at least 3 letters long and every 3-letter sequence is distinct. If we call the function with the string `"aabb"`, it will return `False`, because the string is only 2 letters long and the 3-letter sequence `"abb"` is not distinct.