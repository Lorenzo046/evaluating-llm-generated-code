
Here is a self-contained Python script that solves the problem:
```
from typing import List, Tuple


def rolling_max(numbers: List[int]) -> List[int]:
    """ From a given list of integers, generate a list of rolling maximum element found until given moment
    in the sequence.
    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    result = []
    current_max = None
    for i, num in enumerate(numbers):
        if current_max is None or num > current_max:
            current_max = num
        result.append(current_max)
    return result
```
This script uses a sliding window approach to find the maximum element in each window of size `n` (where `n` is the length of the input list). The sliding window is implemented using a loop that iterates over the input list, and for each iteration, the maximum element in the current window is found and appended to the result list. The maximum element is updated as the loop progresses, and the result list is returned at the end.

The script also uses type hints to specify the input and output types of the function. The input is a list of integers, and the output is a list of integers.

The script can be run as follows:
```
>>> rolling_max([1, 2, 3, 2, 3, 4, 2])
[1, 2, 3, 3, 3, 4, 4]
```
This will output the expected result, which is a list of integers representing the rolling maximum elements in the input list.