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
            result.append(num)
            seen.add(num)
    return result

# Test the function
print(remove_duplicates([1, 2, 3, 2, 4]))  # Output: [1, 2, 3, 4]
```

This script uses a set to keep track of the numbers that have already been seen. It iterates over the input list and adds each number to the result list and the seen set only if it has not been seen before. This ensures that each number in the result list is unique.
