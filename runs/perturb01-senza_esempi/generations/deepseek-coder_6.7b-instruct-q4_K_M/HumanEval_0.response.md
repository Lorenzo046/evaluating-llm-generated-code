Sure, here is a Python script that solves the problem:

```python
from typing import List

def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    """
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if abs(numbers[i] - numbers[j]) < threshold:
                return True
    return False

# Test the function
print(has_close_elements([1.0, 2.0, 3.0, 4.0], 1.5))  # Returns: True
print(has_close_elements([1.0, 2.0, 3.0, 4.0], 0.5))  # Returns: False
```

This script defines a function `has_close_elements` that takes a list of numbers and a threshold as input. It iterates over the list and for each number, it checks all the numbers that come after it. If the difference between any two numbers is less than the threshold, the function returns `True`. If no such pair of numbers is found after checking all pairs, the function returns `False`.
