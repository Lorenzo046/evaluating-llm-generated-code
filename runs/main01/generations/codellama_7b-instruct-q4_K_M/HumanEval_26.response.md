
Here is a self-contained Python script that solves the problem:
```
from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    seen = set()
    result = []
    for num in numbers:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result
```
This script uses a set to keep track of the elements that have already been seen, and a list to store the result. It iterates through the input list, and for each element, it checks if it has already been seen. If it has not, it adds it to the set and appends it to the result list. The result list is then returned.

Note that this script assumes that the input list is a list of integers. If the input list contains other types of elements, such as strings or floats, the script may not work correctly.