Here is a Python script that solves the problem:

```python
def func(nums):
    """
    Given an array of integers nums, find the minimum sum of any non-empty sub-array
    of nums.
    Example
    func([2, 3, 4, 1, 2, 4]) == 1
    func([-1, -2, -3]) == -6
    """
    if not nums:
        return 0
    
    min_sum = float('inf')
    cur_sum = 0
    
    for num in nums:
        cur_sum += num
        min_sum = min(min_sum, cur_sum)
        cur_sum = min(cur_sum, 0)
        
    return min_sum

# Test cases
print(func([2, 3, 4, 1, 2, 4]))  # Output: 1
print(func([-1, -2, -3]))  # Output: -6
```

This script uses Kadane's algorithm to solve the problem. The algorithm maintains a running sum of the array elements and updates the minimum sum whenever the running sum becomes less than the current minimum sum. The running sum is reset to 0 whenever it becomes negative.
