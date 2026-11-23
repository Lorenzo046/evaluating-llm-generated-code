
Here is a self-contained Python script that solves the problem:
```
def func(n: int):
    """func is a function that sums numbers from 1 to n.
    >>> func(30)
    465
    >>> func(100)
    5050
    >>> func(5)
    15
    >>> func(10)
    55
    >>> func(1)
    1
    """
    return sum(range(1, n+1))
```
This script defines a function `func` that takes an integer `n` as input and returns the sum of the numbers from 1 to `n`. The function uses the built-in `sum` function to calculate the sum of the range of numbers from 1 to `n`.

The script also includes some test cases to demonstrate the correctness of the function. The test cases are written in the form of doctests, which are a way to write automated tests for Python code. The `>>>` symbols indicate that the following lines are test cases, and the `...` symbols indicate that the output of the function should be compared to the expected output.

To run the script, you can simply copy and paste it into a Python interpreter or a Python file, and then call the `func` function with the desired input. For example, to calculate the sum of the numbers from 1 to 30, you can call the function like this:
```
>>> func(30)
465
```
This will return the correct sum of the numbers from 1 to 30.