Here is a Python script that solves the problem:

```python
def is_happy(s):
    if len(s) < 3:
        return False
    for i in range(len(s) - 2):
        if len(set(s[i:i+3])) != 3:
            return False
    return True

# Test cases
print(is_happy('a'))  # False
print(is_happy('aa'))  # False
print(is_happy('abcd'))  # True
print(is_happy('aabb'))  # False
print(is_happy('adb'))  # True
print(is_happy('xyy'))  # False
```

This script defines a function `is_happy` that checks if a string `s` is happy. It first checks if the length of `s` is less than 3, and if so, it returns `False`. Then, it iterates over the string `s` with a step of 3, and for each group of 3 characters, it checks if all the characters are distinct by converting the group to a set and checking if the length of the set is 3. If any group of 3 characters is not distinct, it returns `False`. If the function has not returned `False` by the end of the string, it returns `True`, indicating that the string is happy.
