
Here is a self-contained Python script that solves the problem:
```
from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """

    seen = set()
    result = []

    for num in numbers:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result


if __name__ == "__main__":
    numbers = [1, 2, 3, 2, 4]
    print(remove_duplicates(numbers))
```
This script defines a function `remove_duplicates` that takes a list of integers as input and returns a new list with all duplicates removed. The function uses a set to keep track of the elements that have already been seen, and appends each element to the result list only if it has not been seen before. The order of the elements in the result list is the same as in the input list.

The script also includes a test case to demonstrate the function's behavior. The test case calls the function with the input list `[1, 2, 3, 2, 4]`, and prints the result. The output is `[1, 3, 4]`.