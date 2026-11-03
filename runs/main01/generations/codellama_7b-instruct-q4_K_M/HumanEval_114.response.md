
Here is a self-contained Python script that solves the problem:
```
def minSubArraySum(nums):
    """
    Given an array of integers nums, find the minimum sum of any non-empty sub-array
    of nums.
    Example
    minSubArraySum([2, 3, 4, 1, 2, 4]) == 1
    minSubArraySum([-1, -2, -3]) == -6
    """
    # Initialize the minimum sum to infinity
    min_sum = float('inf')
    # Loop through the array and calculate the sum of each sub-array
    for i in range(len(nums)):
        sum = 0
        for j in range(i, len(nums)):
            sum += nums[j]
            if sum < min_sum:
                min_sum = sum
    return min_sum
```
This script uses a nested loop to iterate through the array and calculate the sum of each sub-array. The minimum sum is initialized to infinity and updated as the sum of each sub-array is calculated. The final minimum sum is returned at the end of the function.

Here is an example usage of the script:
```
print(minSubArraySum([2, 3, 4, 1, 2, 4])) # Output: 1
print(minSubArraySum([-1, -2, -3])) # Output: -6
```
This script can be run in a Python interpreter or in a Python script file.