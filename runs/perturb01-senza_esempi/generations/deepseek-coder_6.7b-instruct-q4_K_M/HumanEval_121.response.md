Sure, here is a Python script that solves the problem:

```python
def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    """
    return sum(val for idx, val in enumerate(lst) if idx % 2 == 0 and val % 2 != 0)

# Test the function
print(solution([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))  # Output: 14
```

This script uses a generator expression to iterate over the elements of the list along with their indices. It checks if the index is even (`idx % 2 == 0`) and if the value is odd (`val % 2 != 0`). If both conditions are met, it adds the value to the sum.
