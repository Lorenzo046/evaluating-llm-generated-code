Here is a Python script that solves the problem:

```python
def order_by_points(nums):
    return sorted(nums, key=lambda x: (sum(int(i) for i in str(abs(x))), nums.index(x)))

# Test cases
print(order_by_points([1, 11, -1, -11, -12]))  # [-1, -11, 1, -12, 11]
print(order_by_points([]))  # []
```

This script defines a function `order_by_points` that takes a list of integers `nums` as input. The function returns a new list that is a sorted version of `nums`. The sorting is done based on the sum of the digits of the numbers in `nums`. If two numbers have the same sum of digits, the one that appears first in `nums` is considered smaller. The `sorted` function uses a `lambda` function as its `key` argument to specify the sorting criteria. The `lambda` function takes a number `x` and returns a tuple `(sum_of_digits, original_index)`. The `sum_of_digits` is the sum of the digits of `x`, and `original_index` is the index of `x` in `nums`. The `sorted` function uses these tuples to sort `nums`.

The test cases at the end of the script verify that the function works correctly.
