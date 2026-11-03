Here is a Python script that solves the problem:

```python
from typing import List, Tuple

def rolling_max(numbers: List[int]) -> List[int]:
    """ From a given list of integers, generate a list of rolling maximum element found until given moment
    in the sequence.
    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    if not numbers:
        return []

    max_nums = [numbers[0]]
    for num in numbers[1:]:
        max_nums.append(max(num, max_nums[-1]))

    return max_nums

print(rolling_max([1, 2, 3, 2, 3, 4, 2]))
```

This script defines a function `rolling_max` that takes a list of integers as input and returns a list of the maximum value found at each step of the input list. It does this by iterating over the input list, keeping track of the maximum value found so far and appending it to the output list at each step. If the input list is empty, the function returns an empty list.
