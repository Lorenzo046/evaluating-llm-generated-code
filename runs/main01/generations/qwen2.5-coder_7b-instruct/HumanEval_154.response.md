```
python
def cycpattern_check(a, b):
    """You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True

    """
    if b in a:
        return True
    for i in range(1, len(b)):
        rotated_b = b[i:] + b[:i]
        if rotated_b in a:
            return True
    return False

# Test cases
print(cycpattern_check("abcd", "abd"))  # => False
print(cycpattern_check("hello", "ell"))  # => True
print(cycpattern_check("whassup", "psus"))  # => False
print(cycpattern_check("abab", "baa"))  # => True
print(cycpattern_check("efef", "eeff"))  # => False
print(cycpattern_check("himenss", "simen"))  # => True
```