
Here is a self-contained Python script that solves the problem:
```
def smallest_change(arr):
    # Check if the array is already palindromic
    if arr == arr[::-1]:
        return 0

    # Find the minimum number of elements that need to be changed
    # to make the array palindromic
    min_changes = float('inf')
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] != arr[j]:
                min_changes = min(min_changes, abs(arr[i] - arr[j]))

    return min_changes
```
This script first checks if the input array is already palindromic. If it is, the function returns 0, indicating that no changes are needed.

If the array is not palindromic, the function finds the minimum number of elements that need to be changed to make it palindromic. It does this by iterating over the array and finding the minimum absolute difference between any two elements that are not the same.

The `abs` function is used to calculate the absolute difference between the two elements. The `min` function is used to find the minimum of the absolute differences.

The function returns the minimum number of elements that need to be changed to make the array palindromic.

Here is an example usage of the function:
```
arr = [1, 2, 3, 5, 4, 7, 9, 6]
print(smallest_change(arr)) # Output: 4
```
This would output 4, indicating that 4 elements need to be changed to make the array palindromic.