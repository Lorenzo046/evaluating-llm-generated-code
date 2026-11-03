
Here is a self-contained Python script that solves the problem:
```
def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> string_sequence(0)
    '0'
    >>> string_sequence(5)
    '0 1 2 3 4 5'
    """
    return ' '.join(str(i) for i in range(n+1))
```
Explanation:

* The `string_sequence` function takes an integer `n` as input.
* It uses a list comprehension to generate a list of strings representing the numbers from 0 to `n` inclusive.
* The `join` method is used to concatenate the strings in the list with spaces between them.
* The resulting string is returned by the function.

Test cases:

* `string_sequence(0)` should return `'0'`.
* `string_sequence(5)` should return `'0 1 2 3 4 5'`.
* `string_sequence(10)` should return `'0 1 2 3 4 5 6 7 8 9 10'`.