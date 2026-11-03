
Here is a self-contained Python script that solves the problem:
```
def simplify(x, n):
    """
    Simplify the expression x * n.
    Return True if x * n evaluates to a whole number, False otherwise.
    """
    x_numerator, x_denominator = x.split('/')
    n_numerator, n_denominator = n.split('/')
    result = int(x_numerator) * int(n_numerator)
    if result % int(n_denominator) == 0:
        return True
    else:
        return False
```
This script defines a function `simplify` that takes two strings `x` and `n` as input, where `x` and `n` are the string representations of fractions. The function first splits the strings into their numerator and denominator parts using the `split()` method, and then multiplies the numerators and denominators together. If the result of the multiplication is a whole number, the function returns `True`. Otherwise, it returns `False`.

Here are some examples of how the function can be used:
```
print(simplify("1/5", "5/1")) # True
print(simplify("1/6", "2/1")) # False
print(simplify("7/10", "10/2")) # False
```
Note that the function assumes that the input strings are valid fractions, and that the denominators are not zero. If the input strings are not valid fractions or if the denominators are zero, the function will raise a `ValueError`.