
Here is a self-contained Python script that solves the problem:
```
def minSubArraySum(nums):
    """
    Given an array of integers nums, find the minimum sum of any non-empty sub-array
    of nums.
    """
    min_sum = float('inf')
    for i in range(len(nums)):
        curr_sum = 0
        for j in range(i, len(nums)):
            curr_sum += nums[j]
            if curr_sum < min_sum:
                min_sum = curr_sum
    return min_sum
```
Explanation:

The script first initializes a variable `min_sum` to infinity, which is the largest possible value for a sum of integers.

Then, it iterates over the input array `nums` using a nested loop. The outer loop iterates over the indices of the array, and the inner loop iterates over the sub-arrays of length `len(nums) - i`.

For each sub-array, the script calculates the sum of the elements in the sub-array using the `curr_sum` variable. If the sum is less than the current minimum sum `min_sum`, the script updates `min_sum` to the new value.

Finally, the script returns the minimum sum found in the sub-arrays.

Note that this script assumes that the input array `nums` is a list of integers. If the input array is a list of strings, the script will need to be modified to convert the strings to integers before calculating the sum.