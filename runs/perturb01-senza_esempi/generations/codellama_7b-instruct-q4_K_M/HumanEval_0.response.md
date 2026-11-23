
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
This script defines a function `has_close_elements` that takes two arguments: a list of floating-point numbers `numbers` and a threshold value `threshold`. The function checks if any two numbers in the list are closer to each other than the given threshold.

The function uses two nested loops to iterate over the elements of the list. The outer loop iterates over the elements of the list, and the inner loop iterates over the remaining elements of the list starting from the element that the outer loop is currently on. The function uses the `abs` function to calculate the absolute difference between the current element and the element in the inner loop, and checks if the absolute difference is less than the threshold. If such a pair of elements is found, the function returns `True`. Otherwise, the function returns `False`.

Here is an example usage of the function:
```
numbers = [1.0, 2.0, 3.0, 4.0, 5.0]
threshold = 1.5

print(has_close_elements(numbers, threshold))  # Output: True
```
In this example, the function checks if there are any two numbers in the list `numbers` that are closer to each other than the threshold value `threshold`. The function returns `True` because the numbers 2.0 and 3.0 are closer to each other than the threshold.