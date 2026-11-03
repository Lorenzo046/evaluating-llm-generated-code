Here is a Python script that solves the problem:

```python
def can_arrange(arr):
    """Create a function which returns the largest index of an element which
    is not greater than or equal to the element immediately preceding it. If
    no such element exists then return -1. The given array will not contain
    duplicate values.

    Examples:
    can_arrange([1,2,4,3,5]) = 3
    can_arrange([1,2,3]) = -1
    """
    for i in range(len(arr)-1, 0, -1):
        if arr[i] < arr[i-1]:
            return i
    return -1

# Test cases
print(can_arrange([1,2,4,3,5]))  # Output: 3
print(can_arrange([1,2,3]))  # Output: -1
```

This script defines a function `can_arrange` that takes a list `arr` as input. It iterates over the list in reverse order, comparing each element with the one preceding it. If it finds an element that is less than the preceding one, it returns the index of that element. If it doesn't find such an element, it returns `-1`.
