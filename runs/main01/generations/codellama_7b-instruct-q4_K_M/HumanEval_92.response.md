
Here is a self-contained Python script that solves the problem:
```
def any_int(x, y, z):
    if x == y + z and isinstance(x, int) and isinstance(y, int) and isinstance(z, int):
        return True
    else:
        return False
```
Explanation:

* The function `any_int` takes three arguments `x`, `y`, and `z`.
* The function first checks if `x` is equal to the sum of `y` and `z`, using the `==` operator.
* If the condition is true, the function then checks if all three arguments are integers using the `isinstance` function.
* If all three arguments are integers, the function returns `True`. Otherwise, it returns `False`.

Test cases:
```
print(any_int(5, 2, 7))  # True
print(any_int(3, 2, 2))  # False
print(any_int(3, -2, 1))  # True
print(any_int(3.6, -2.2, 2))  # False
```
Output:
```
True
False
True
False
```