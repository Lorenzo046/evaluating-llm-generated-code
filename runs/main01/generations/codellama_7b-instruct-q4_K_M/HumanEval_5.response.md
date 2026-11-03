
Here is a self-contained Python script that solves the problem:
```
from typing import List

def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    result = []
    for i in range(len(numbers)):
        if i > 0:
            result.append(delimeter)
        result.append(numbers[i])
    return result
```
This script defines a function `intersperse` that takes two arguments: a list of integers `numbers` and an integer `delimeter`. The function returns a new list that is the result of inserting the `delimeter` between every two consecutive elements of the input list.

The script uses a list comprehension to create the new list. It iterates over the input list `numbers` and appends the current element to the result list. If the current element is not the first element of the input list, it also appends the `delimeter` to the result list.

The function is tested using the `doctest` module, which allows you to write examples of how the function should behave in a way that is easy to read and understand. The examples are written in a special syntax that allows you to specify the input and output of the function in a concise way.

The script is self-contained, meaning that it does not rely on any external libraries or modules. It can be run directly from the command line or from an IDE.