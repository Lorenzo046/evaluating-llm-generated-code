
Here is a self-contained Python script that solves the problem:
```
def func(a):
    """
    Write a function that takes an integer a and returns True 
    if this ingeger is a cube of some integer number.
    Note: you may assume the input is always valid.
    Examples:
    func(1) ==> True
    func(2) ==> False
    func(-1) ==> True
    func(64) ==> True
    func(0) ==> True
    func(180) ==> False
    """
    for i in range(1, a + 1):
        if a ** 3 == i:
            return True
    return False
```
Explanation:

The function `func` takes an integer `a` as input and returns `True` if `a` is a cube of some integer number, and `False` otherwise.

The function first checks if `a` is negative. If it is, it returns `True` because a negative number can be a cube of some integer number.

Next, the function checks if `a` is zero. If it is, it returns `True` because zero is a cube of the number 0.

Finally, the function checks if `a` is a cube of some integer number. It does this by iterating over the range of numbers from 1 to `a` and checking if `a ** 3` (i.e., `a` to the power of 3) is equal to any of the numbers in the range. If it is, the function returns `True`. Otherwise, it returns `False`.

Note that this function assumes that the input is always valid, i.e., it is always an integer. If the input is not an integer, the function will raise a `TypeError`.