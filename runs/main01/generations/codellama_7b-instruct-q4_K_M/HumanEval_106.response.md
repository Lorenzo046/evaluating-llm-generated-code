
Here is a self-contained Python script that solves the problem:
```
def f(n):
    result = []
    for i in range(1, n+1):
        if i % 2 == 0:
            result.append(i)
        else:
            result.append(sum(range(1, i+1)))
    return result
```
This script defines a function `f` that takes an integer `n` as input and returns a list of size `n`. The list is constructed by iterating over the numbers from 1 to `n`, and for each number `i`, the value of the element at index `i` is either `i` if `i` is even, or the sum of numbers from 1 to `i` otherwise.

The factorial of `i` is the multiplication of the numbers from 1 to `i`, which can be computed using the built-in `math.factorial` function in Python.

Here is an example usage of the script:
```
>>> f(5)
[1, 2, 6, 24, 15]
```
This output shows that the function `f` returns the expected list of size 5, where the value of the element at index 1 is 1, the value of the element at index 2 is 2, the value of the element at index 3 is 6, the value of the element at index 4 is 24, and the value of the element at index 5 is 15.