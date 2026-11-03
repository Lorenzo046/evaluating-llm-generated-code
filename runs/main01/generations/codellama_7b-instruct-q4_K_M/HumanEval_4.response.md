
Here is a self-contained Python script that solves the problem:
```
from typing import List

def mean_absolute_deviation(numbers: List[float]) -> float:
    """ For a given list of input numbers, calculate Mean Absolute Deviation
    around the mean of this dataset.
    Mean Absolute Deviation is the average absolute difference between each
    element and a centerpoint (mean in this case):
    MAD = average | x - x_mean |
    >>> mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    mean = sum(numbers) / len(numbers)
    deviations = [abs(x - mean) for x in numbers]
    return sum(deviations) / len(deviations)
```
This script defines a function `mean_absolute_deviation` that takes a list of floating-point numbers as input and returns the mean absolute deviation around the mean of the dataset. The function first calculates the mean of the input list using the `sum` function and the `len` function, and then calculates the absolute difference between each element and the mean using a list comprehension. Finally, the function calculates the mean of the absolute differences and returns it.

Here is an example usage of the script:
```
>>> mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
1.0
```
This would calculate the mean absolute deviation around the mean of the dataset `[1.0, 2.0, 3.0, 4.0]`.