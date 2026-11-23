
Here is a self-contained Python script that solves the problem:
```
def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    """
    return " ".join(str(i) for i in range(n+1))
```
Explanation:

* The `range(n+1)` function generates a sequence of numbers from 0 to `n` inclusive.
* The `str(i)` function converts each number to a string.
* The `" ".join()` method joins the strings in the sequence with spaces.
* The `-> str` type annotation indicates that the function returns a string.

Example usage:
```
print(string_sequence(5))  # Output: "0 1 2 3 4 5"
```