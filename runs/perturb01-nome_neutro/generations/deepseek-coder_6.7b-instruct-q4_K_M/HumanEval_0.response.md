Here is a Python script that solves the problem:

```python
from typing import List

def func(numbers: List[float], threshold: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    >>> func([1.0, 2.0, 3.0], 0.5)
    False
    >>> func([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    numbers.sort()
    for i in range(1, len(numbers)):
        if numbers[i] - numbers[i-1] < threshold:
            return True
    return False

# Test cases
print(func([1.0, 2.0, 3.0], 0.5))  # False
print(func([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3))  # True
```

This script first sorts the list of numbers. Then it iterates over the sorted list and checks if the difference between the current number and the previous number is less than the threshold. If it is, the function returns True. If no such pair is found after checking all pairs, the function returns False.
