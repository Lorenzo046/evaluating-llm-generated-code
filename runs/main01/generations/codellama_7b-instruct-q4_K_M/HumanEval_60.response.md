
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
This script defines a function `sum_to_n` that takes an integer `n` as input and returns the sum of the numbers from 1 to `n`. The function uses the built-in `range` function to generate a sequence of numbers from 1 to `n`, and then uses the `sum` function to calculate the sum of the sequence.

The script also includes some test cases to demonstrate the correctness of the function. The test cases are written using the `doctest` module, which allows you to write test cases in a natural language format. The `doctest` module will automatically run the test cases and report the results.

To run the script, you can simply copy and paste it into a Python interpreter or a Python file, and then run the script using the `python` command. For example, if you save the script to a file called `sum_to_n.py`, you can run it using the following command:
```
python sum_to_n.py
```
This will run the script and print the results of the test cases.