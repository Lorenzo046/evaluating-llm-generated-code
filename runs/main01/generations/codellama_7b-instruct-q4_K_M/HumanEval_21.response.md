
Here is a self-contained Python script that solves the problem:
```
from typing import List

def rescale_to_unit(numbers: List[float]) -> List[float]:
    """ Given list of numbers (of at least two elements), apply a linear transform to that list,
    such that the smallest number will become 0 and the largest will become 1
    >>> rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    min_val = min(numbers)
    max_val = max(numbers)
    return [((x - min_val) / (max_val - min_val)) for x in numbers]
```
This script uses the `min` and `max` functions from the `math` module to find the smallest and largest values in the input list, respectively. It then uses the formula `(x - min_val) / (max_val - min_val)` to rescale each element of the list to the range [0, 1]. The resulting list is returned.

Note that this script assumes that the input list contains at least two elements. If the list is empty or contains only one element, the script will raise a `ValueError`.