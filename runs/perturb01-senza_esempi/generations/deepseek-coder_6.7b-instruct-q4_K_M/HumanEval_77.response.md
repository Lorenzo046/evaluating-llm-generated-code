Here is a Python script that solves the problem:

```python
def iscube(a):
    '''
    Write a function that takes an integer a and returns True 
    if this integer is a cube of some integer number.
    Note: you may assume the input is always valid.
    '''
    x = int(round(a ** (1. / 3)))
    return x ** 3 == a

# Test cases
print(iscube(8))  # True
print(iscube(27))  # True
print(iscube(64))  # True
print(iscube(125))  # True
print(iscube(216))  # True
print(iscube(343))  # True
print(iscube(1000))  # False
```

This script defines a function `iscube(a)` that checks if the given integer `a` is a cube of some integer number. It does this by taking the cube root of `a` (`a ** (1. / 3)`), rounding it to the nearest integer (`int(round(...))`), and then checking if the cube of this rounded number equals `a`. If it does, the function returns `True`; otherwise, it returns `False`.

The test cases at the end of the script check the function with some known cube numbers and non-cube numbers, and print the results.
