
Here is a self-contained Python script that solves the problem:
```
def iscube(a):
    """
    Check if a is a cube of some integer number.
    """
    if a < 0:
        return iscube(-a)
    for i in range(1, int(a ** 0.5) + 1):
        if a == i ** 3:
            return True
    return False
```
Explanation:

* The function first checks if the input `a` is negative. If it is, it calls itself with the absolute value of `a` to handle negative inputs.
* Then, it iterates over the range of integers from 1 to `a ** 0.5` (inclusive), and checks if each integer `i` is a cube of some integer number. If it finds a cube, it returns `True`.
* If it reaches the end of the loop without finding a cube, it returns `False`.

Note that this function assumes that the input is always valid, i.e., it is an integer. If the input is not an integer, the function will raise a `TypeError`.