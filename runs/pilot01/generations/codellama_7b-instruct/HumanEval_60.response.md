
Here is a self-contained Python script that solves the problem:
```
def sum_to_n(n: int):
    """sum_to_n is a function that sums numbers from 1 to n.
    >>> sum_to_n(30)
    465
    >>> sum_to_n(100)
    5050
    >>> sum_to_n(5)
    15
    >>> sum_to_n(10)
    55
    >>> sum_to_n(1)
    1
    """
    return sum(range(1, n+1))
```
This script defines a function `sum_to_n` that takes an integer `n` as input and returns the sum of the numbers from 1 to `n`. The function uses the built-in `range` function to generate a sequence of numbers from 1 to `n+1`, and then uses the `sum` function to calculate the sum of these numbers.

The script also includes some doctests, which are used to verify that the function works correctly. The doctests are written in a special format that allows Python to automatically run the tests and check that the output is correct.

To use this script, simply copy and paste it into a Python file (e.g. `sum_to_n.py`) and run it using the `python` command. For example:
```
$ python sum_to_n.py
```
This will run the script and print the results of the doctests. If the tests pass, the output will be a series of `OK` messages. If any of the tests fail, the output will include an error message indicating which test failed and why.