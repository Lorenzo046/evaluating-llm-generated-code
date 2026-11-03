
Here is a self-contained Python script that solves the problem:
```
def max_element(l: list):
    """Return maximum element in the list.
    >>> max_element([1, 2, 3])
    3
    >>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    123
    """
    return max(l)
```
This script defines a function `max_element` that takes a list as input and returns the maximum element in the list. The function uses the built-in `max` function to find the maximum element in the list.

The script also includes some test cases to demonstrate the correctness of the function. The test cases are written in the form of doctests, which are a way to write automated tests for Python code. The `>>>` symbols at the beginning of each line indicate that the line is a test case, and the `...` symbols at the end of each line indicate that the line is a continuation of the previous line.

To run the script, you can simply copy and paste it into a Python interpreter or a Python file, and then call the `max_element` function with a list as input. For example, you can call the function with the list `[1, 2, 3]` and it will return the maximum element in the list, which is `3`.