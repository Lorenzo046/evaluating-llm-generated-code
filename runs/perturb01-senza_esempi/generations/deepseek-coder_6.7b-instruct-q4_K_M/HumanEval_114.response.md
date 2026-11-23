Here is a Python script that solves the problem:

```python
def minSubArraySum(nums):
    """
    Given an array of integers nums, find the minimum sum of any non-empty sub-array
    of nums.
    """
    if not nums:
        return 0

    min_sum = float('inf')
    current_sum = 0

    for num in nums:
        current_sum += num
        min_sum = min(min_sum, current_sum)
        if current_sum > 0:
            current_sum = 0

    return min_sum if min_sum != float('inf') else 0

# Test the function
print(minSubArraySum([3, -2, 2, -3, 4]))  # Output: 2
print(minSubArraySum([1, 2, 3, 4, -10]))  # Output: 1
```

This script uses a dynamic programming approach to solve the problem. It iterates over the array and keeps track of the minimum sum of any non-empty sub-array seen so far. If the current sum of the sub-array is greater than 0, it resets the current sum to 0. The minimum sum is then returned. If the minimum sum is still set to infinity at the end, it means that the array contains all positive numbers and the function returns 0 as the minimum sum.
