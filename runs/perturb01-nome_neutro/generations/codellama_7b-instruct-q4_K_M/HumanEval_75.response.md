
Here is a self-contained Python script that solves the problem:
```
def func(a):
    """Write a function that returns true if the given number is the multiplication of 3 prime numbers
    and false otherwise.
    Knowing that (a) is less then 100. 
    Example:
    func(30) == True
    30 = 2 * 3 * 5
    """
    if a > 100:
        return False
    for i in range(2, int(a ** 0.5) + 1):
        if a % i == 0:
            return False
    return True
```
Explanation:

* The function first checks if the input `a` is greater than 100. If it is, it immediately returns `False`.
* If `a` is less than or equal to 100, the function checks if it is divisible by any number between 2 and the square root of `a`. If it is divisible by any number, it returns `False`.
* If `a` is not divisible by any number between 2 and the square root of `a`, it means that it is the multiplication of 3 prime numbers. In this case, the function returns `True`.

Note that this function assumes that the input `a` is a positive integer. If the input can be any integer, you may need to modify the function accordingly.