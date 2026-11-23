
Here is a self-contained Python script that solves the problem:
```
from typing import List

def func(numbers: List[float], threshold: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    """
    for i in range(len(numbers) - 1):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) < threshold:
                return True
    return False
```
This script uses a nested loop to iterate over the list of numbers and compare each number to the others. If any two numbers are closer to each other than the given threshold, the function returns `True`. Otherwise, it returns `False`.

Here is an example of how to use the function:
```
print(func([1.0, 2.0, 3.0], 0.5))  # False
print(func([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3))  # True
```
This script assumes that the input list of numbers is a list of floating-point numbers. If the input list contains other types of numbers, the function may not work correctly.