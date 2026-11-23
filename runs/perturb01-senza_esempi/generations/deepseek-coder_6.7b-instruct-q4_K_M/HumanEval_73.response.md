Here is a Python script that solves the problem:

```python
def smallest_change(arr):
    """
    Given an array arr of integers, find the minimum number of elements that
    need to be changed to make the array palindromic. A palindromic array is an array that
    is read the same backwards and forwards. In one change, you can change one element to any other element.
    """
    n = len(arr)
    changes = 0
    for i in range(n//2):
        if arr[i] != arr[n-i-1]:
            changes += 1
    return changes

# Test the function
print(smallest_change([1, 2, 3, 2, 1]))  # Output: 0
print(smallest_change([1, 2, 3, 1, 4]))  # Output: 1
```

This script works by iterating over the first half of the array and comparing each element with the corresponding element from the end of the array. If the elements are not equal, it increments a counter for the number of changes needed. The function then returns this count.
