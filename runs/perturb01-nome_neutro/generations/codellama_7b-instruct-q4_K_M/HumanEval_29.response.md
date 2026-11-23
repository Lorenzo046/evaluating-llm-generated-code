
Here is a self-contained Python script that solves the problem:
```
from typing import List

def func(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> func([], 'a')
    []
    >>> func(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [s for s in strings if s.startswith(prefix)]
```
Explanation:

* The `from typing import List` statement imports the `List` type from the `typing` module.
* The `def func(strings: List[str], prefix: str) -> List[str]:` line defines a function named `func` that takes two arguments: a list of strings (`strings`) and a string (`prefix`). The function returns a list of strings.
* The `>>>` lines are used for testing the function.
* The `return [s for s in strings if s.startswith(prefix)]` line uses a list comprehension to filter the input list of strings (`strings`) for those that start with the given prefix (`prefix`). The resulting list is returned by the function.

Note: The `typing` module is not required for the function to work, but it is used to provide type hints for the function's arguments and return value.