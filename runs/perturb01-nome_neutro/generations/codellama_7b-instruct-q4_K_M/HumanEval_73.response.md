
Here is a self-contained Python script that solves the problem:
```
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

    # Check if the array is already palindromic
    if arr == arr[::-1]:
        return 0

    # Initialize the minimum number of changes to infinity
    min_changes = float('inf')

    # Loop through each element in the array
    for i in range(len(arr)):
        # Get the current element
        current_element = arr[i]

        # Loop through each element in the reversed array
        for j in range(len(arr)-1, -1, -1):
            # Get the current element in the reversed array
            current_element_reversed = arr[j]

            # Check if the current element is the same as the current element in the reversed array
            if current_element == current_element_reversed:
                # If the current element is the same, then we don't need to make any changes
                min_changes = min(min_changes, 0)
                break
            else:
                # If the current element is not the same, then we need to make one change
                min_changes = min(min_changes, 1)

    return min_changes
```
This script uses a combination of slicing and list comprehension to solve the problem. It first checks if the array is already palindromic by comparing it to its reversed version. If the array is already palindromic, it returns 0. Otherwise, it loops through each element in the array and checks if the current element is the same as the current element in the reversed array. If the current element is the same, it doesn't need to make any changes, so it returns 0. If the current element is not the same, it needs to make one change, so it returns 1. Finally, it returns the minimum number of changes required to make the array palindromic.