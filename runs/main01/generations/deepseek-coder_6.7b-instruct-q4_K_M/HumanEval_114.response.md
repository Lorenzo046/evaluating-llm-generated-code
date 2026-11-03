Here is a Python script that solves the problem:

```python
def minSubArraySum(nums):
    """
    Given an array of integers nums, find the minimum sum of any non-empty sub-array
    of nums.
    Example
    minSubArraySum([2, 3, 4, 1, 2, 4]) == 1
    minSubArraySum([-1, -2, -3]) == -6
    """
    min_sum = float('inf')
    current_sum = 0
    for num in nums:
        current_sum += num
        if current_sum < min_sum:
            min_sum = current_sum
        if current_sum > 0:
            current_sum = 0
    return min_sum

# Test cases
print(minSubArraySum([2, 3, 4, 1, 2, 4]))  # Output: 1
print(minSubArraySum([-1, -2, -3]))  # Output: -6
```

This script uses a sliding window approach to solve the problem. It iterates over the array and keeps track of the current sum of the subarray. If the current sum is less than the minimum sum found so far, it updates the minimum sum. If the current sum becomes positive, it resets the current sum to 0. The function returns the minimum sum of any non-empty subarray.
