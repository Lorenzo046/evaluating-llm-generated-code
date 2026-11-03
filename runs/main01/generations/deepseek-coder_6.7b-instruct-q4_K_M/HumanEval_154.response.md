Here is a Python script that solves the problem:

```python
def cycpattern_check(a, b):
    # Check if b is a substring of a
    if b in a:
        return True

    # Check if any rotation of b is a substring of a
    for i in range(len(b)):
        if b[i:] + b[:i] in a:
            return True

    # If no rotation of b is a substring of a, return False
    return False

# Test cases
print(cycpattern_check("abcd","abd"))  # False
print(cycpattern_check("hello","ell"))  # True
print(cycpattern_check("whassup","psus"))  # False
print(cycpattern_check("abab","baa"))  # True
print(cycpattern_check("efef","eeff"))  # False
print(cycpattern_check("himenss","simen"))  # True
```

This script first checks if the second word is a substring of the first word. If it is, it returns True. If not, it checks if any of the rotations of the second word are substrings of the first word. If any rotation is a substring, it returns True. If no rotation is a substring, it returns False.
