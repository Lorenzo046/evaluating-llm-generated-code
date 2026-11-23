```
python
def func(arr):
    """
    Given an array arr of integers, find the minimum number of elements that
    need to be changed to make the array palindromic. A palindromic array is an array that
    is read the same backwards and forwards. In one change, you can change one element to any other element.

    For example:
    func([1,2,3,5,4,7,9,6]) == 4
    func([1, 2, 3, 4, 3, 2, 2]) == 1
    func([1, 2, 3, 2, 1]) == 0
    """
    left, right = 0, len(arr) - 1
    changes = 0
    while left < right:
        if arr[left] != arr[right]:
            changes += 1
        left += 1
        right -= 1
    return changes

# Test cases
print(func([1,2,3,5,4,7,9,6]))  # Output: 4
print(func([1, 2, 3, 4, 3, 2, 2]))  # Output: 1
print(func([1, 2, 3, 2, 1]))  # Output: 0
```