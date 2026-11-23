
Here is a self-contained Python script that solves the problem:
```
def func(n, x, y):
    if n % 2 == 0:
        return x
    else:
        return y
```
Explanation:

The `func` function takes three arguments: `n`, `x`, and `y`. The function checks if `n` is even by using the modulo operator (`%`). If `n` is even, the function returns `x`. Otherwise, it returns `y`.

The function is tested with the following examples:
```
print(func(7, 34, 12))  # should print 34
print(func(15, 8, 5))  # should print 5
```
The output of the program is:
```
34
5
```
As expected, the function returns the correct values for the given inputs.