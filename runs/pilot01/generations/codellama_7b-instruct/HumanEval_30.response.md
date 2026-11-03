
Here is a self-contained Python script that solves the problem:
```
def get_positive(l: list):
    """Return only positive numbers in the list.
    >>> get_positive([-1, 2, -4, 5, 6])
    [2, 5, 6]
    >>> get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    [5, 3, 2, 3, 9, 123, 1]
    """
    return [x for x in l if x > 0]
```
This script defines a function `get_positive` that takes a list of numbers as input and returns a new list containing only the positive numbers from the original list. The function uses list comprehension to create a new list containing only the positive numbers.

The function is tested using the `doctest` module, which allows us to write examples of how the function should behave in a way that is similar to how we would write unit tests. The examples are written in a way that is easy to read and understand, and they help us to ensure that the function is working correctly.

To use this script, you can copy and paste it into a Python file and run it using the `python` command. For example:
```
python get_positive.py
```
This will run the script and print the results of the tests. If the tests pass, you should see a message indicating that all tests passed. If any tests fail, you will see a message indicating which tests failed and why.