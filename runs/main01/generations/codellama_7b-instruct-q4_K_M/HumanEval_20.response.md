
Here is a self-contained Python script that solves the problem:
```
from typing import List, Tuple

def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    """
    if len(numbers) < 2:
        raise ValueError("List must have at least two elements")

    smallest_diff = float("inf")
    smallest_diff_indexes = []

    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            diff = abs(numbers[i] - numbers[j])
            if diff < smallest_diff:
                smallest_diff = diff
                smallest_diff_indexes = [i, j]

    return (numbers[smallest_diff_indexes[0]], numbers[smallest_diff_indexes[1]])

# Test cases
print(find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]))  # (2.0, 2.2)
print(find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]))  # (2.0, 2.0)
```
This script defines a function `find_closest_elements` that takes a list of numbers as input and returns a tuple of the two closest numbers in the list. The function first checks that the length of the input list is at least 2, and then iterates over the list to find the smallest difference between two consecutive elements. The smallest difference is stored in the variable `smallest_diff`, and the indexes of the elements with the smallest difference are stored in the variable `smallest_diff_indexes`. Finally, the function returns a tuple of the two elements with the smallest difference.

The script also includes two test cases to demonstrate the correct behavior of the function.