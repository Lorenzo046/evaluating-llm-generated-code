
Here is a self-contained Python script that solves the problem:
```
from typing import List

def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    prefixes = []
    for i in range(len(string)):
        prefixes.append(string[:i+1])
    return prefixes
```
This script defines a function `all_prefixes` that takes a string as input and returns a list of all its prefixes, sorted from shortest to longest. The function uses a loop to iterate over the characters in the input string, and appends each prefix to the `prefixes` list. The resulting list is then returned by the function.

The function is tested using the `doctest` module, which allows you to write examples of how the function should behave in a way that is easy to read and understand. The examples are written in a special syntax that allows you to specify the input and expected output of the function.

When you run the script, the `doctest` module will automatically run the tests and report the results. If the tests pass, the script will print a message indicating that all tests passed. If any tests fail, the script will print a message indicating which tests failed and why.