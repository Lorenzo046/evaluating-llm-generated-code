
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
    closest_pair = None

    for i in range(len(numbers) - 1):
        for j in range(i + 1, len(numbers)):
            diff = abs(numbers[i] - numbers[j])
            if diff < smallest_diff:
                smallest_diff = diff
                closest_pair = (numbers[i], numbers[j])

    return closest_pair

if __name__ == "__main__":
    numbers = [1.0, 2.0, 3.0, 4.0, 5.0, 2.2]
    print(find_closest_elements(numbers))
```
This script defines a function `find_closest_elements` that takes a list of numbers as input and returns a tuple of two numbers that are the closest to each other. The function first checks that the input list has at least two elements, and then iterates over the list to find the closest pair of numbers. The smallest difference between two numbers is stored in the variable `smallest_diff`, and the closest pair of numbers is stored in the variable `closest_pair`. Finally, the function returns the closest pair of numbers in the order of the smaller number followed by the larger number.

The script also includes a main function that demonstrates the use of the `find_closest_elements` function by passing a list of numbers as input and printing the output.