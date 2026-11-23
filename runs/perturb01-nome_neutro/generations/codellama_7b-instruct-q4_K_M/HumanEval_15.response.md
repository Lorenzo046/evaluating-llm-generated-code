
Here is a self-contained Python script that solves the problem:
```
def func(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> func(0)
    '0'
    >>> func(5)
    '0 1 2 3 4 5'
    """
    return ' '.join(map(str, range(n+1)))
```
Explanation:

* The `range(n+1)` function generates a sequence of numbers from 0 to n inclusive.
* The `map(str, ...)` function converts each number in the sequence to a string.
* The `join(...)` function joins the strings in the sequence with spaces.
* The `return` statement returns the resulting string.

Note: The `>>>` prompts are used to test the function in the Python interpreter.