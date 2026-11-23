
Here is a self-contained Python script that solves the problem:
```
def iscube(a):
    """
    Write a function that takes an integer a and returns True 
    if this ingeger is a cube of some integer number.
    Note: you may assume the input is always valid.
    """
    for i in range(1, a+1):
        if i**3 == a:
            return True
    return False
```
Explanation:

The function `iscube` takes an integer `a` as input and returns `True` if `a` is a cube of some integer number, and `False` otherwise.

The function works by iterating over the range of integers from 1 to `a+1` and checking if each integer is a cube of `a`. If a cube is found, the function returns `True`. If no cube is found, the function returns `False`.

Note that the function assumes that the input is always valid, meaning that it is an integer. If the input is not an integer, the function will raise a `TypeError`.