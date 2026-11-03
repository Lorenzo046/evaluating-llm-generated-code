Here is a Python script that solves the problem:

```python
def double_the_difference(lst):
    if not lst:
        return 0
    else:
        return sum([i**2 for i in lst if i > 0 and i % 2 != 0])

# Test cases
print(double_the_difference([1, 3, 2, 0]))  # 10
print(double_the_difference([-1, -2, 0]))  # 0
print(double_the_difference([9, -2]))  # 81
print(double_the_difference([0]))  # 0
print(double_the_difference([]))  # 0
```

This script defines a function `double_the_difference` that takes a list of numbers as input. If the list is empty, the function returns 0. Otherwise, it returns the sum of the squares of the numbers in the list that are odd and positive.
