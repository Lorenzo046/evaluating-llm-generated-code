
Here is a self-contained Python script that solves the problem:
```
from typing import List

def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    """
    for i in range(len(numbers) - 1):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) < threshold:
                return True
    return False
```
This script uses a nested loop to iterate over the elements of the input list and checks if any two elements are closer to each other than the given threshold. If such a pair is found, the function returns `True`. Otherwise, it returns `False`.

Here is an example usage of the function:
```
print(has_close_elements([1.0, 2.0, 3.0], 0.5))  # False
print(has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3))  # True
```
This script can be run in a Python interpreter or in a Python script file.

Note that the `threshold` parameter is a float value that represents the maximum distance between two numbers that are considered close. For example, if the threshold is set to 0.5, then any two numbers that are closer than 0.5 to each other will be considered close.