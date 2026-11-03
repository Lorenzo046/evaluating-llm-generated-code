Here is a Python script that solves the problem:

```python
from typing import List

def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """
    Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.

    >>> has_close_elements([1.0, 2.0, 3.0], 0.5)
    False
    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    numbers.sort()
    for i in range(1, len(numbers)):
        if numbers[i] - numbers[i - 1] < threshold:
            return True
    return False

if __name__ == "__main__":
    import doctest
    doctest.testmod()
```

This script first sorts the list of numbers. Then it iterates over the sorted list, comparing each number with the previous one. If the difference between any two numbers is less than the threshold, the function returns `True`. If no such pair is found after checking all numbers, the function returns `False`.

The `doctest.testmod()` function is used to run the tests embedded in the function's docstring.
