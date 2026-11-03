
Here is a self-contained Python script that solves the problem:
```
def move_one_ball(arr):
    """
    Determine if it is possible to get an array sorted in non-decreasing order by performing right shift operations.

    Parameters:
        arr (list): A list of integers

    Returns:
        bool: True if it is possible to get an array sorted in non-decreasing order by performing right shift operations, False otherwise
    """
    if not arr:
        return True

    # Sort the array in non-decreasing order
    arr.sort()

    # Check if the array is already sorted
    if arr == list(range(1, len(arr) + 1)):
        return True

    # Perform right shift operations until the array is sorted
    while not arr == list(range(1, len(arr) + 1)):
        arr.append(arr.pop(0))

    return True
```
Here is an explanation of how the script works:

1. The script first checks if the input array is empty. If it is, it returns `True` immediately.
2. The script then sorts the input array in non-decreasing order using the `sort()` method.
3. The script then checks if the sorted array is already in non-decreasing order. If it is, it returns `True` immediately.
4. If the array is not already sorted, the script performs right shift operations on the array until it is sorted.
5. The script continues to perform right shift operations until the array is sorted.
6. Once the array is sorted, the script returns `True`.

Here is an example usage of the script:
```
move_one_ball([3, 4, 5, 1, 2])
```
This should return `True`, as the array can be sorted in non-decreasing order by performing right shift operations.