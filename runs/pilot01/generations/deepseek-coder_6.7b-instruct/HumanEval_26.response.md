Here is a Python script that solves the problem:

```python
from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    result = []
    seen = set()
    for num in numbers:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

# Test the function
print(remove_duplicates([1, 2, 3, 2, 4]))
```

This script defines a function `remove_duplicates` that takes a list of integers as input and returns a new list with all duplicates removed. The function uses a set to keep track of the numbers that have already been seen. If a number is not in the set, it is added to the result list and the set. The order of the elements in the input list is preserved in the output list.
