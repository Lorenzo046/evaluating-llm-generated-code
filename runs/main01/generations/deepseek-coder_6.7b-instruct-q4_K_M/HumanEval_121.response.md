Here is a Python script that solves the problem:

```python
def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    solution([5, 8, 7, 1]) ==>12
    solution([3, 3, 3, 3, 3]) ==>9
    solution([30, 13, 24, 321]) ==>0
    """
    return sum(el for idx, el in enumerate(lst) if idx % 2 == 0 and el % 2 != 0)

# Test cases
print(solution([5, 8, 7, 1]))  # 12
print(solution([3, 3, 3, 3, 3]))  # 9
print(solution([30, 13, 24, 321]))  # 0
```

This script uses a generator expression to iterate over the elements of the list along with their indices. It checks if the index is even (`idx % 2 == 0`) and if the element is odd (`el % 2 != 0`). If both conditions are met, the element is included in the sum.
