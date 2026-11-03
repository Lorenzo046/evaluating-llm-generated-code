Here is a Python script that solves the problem:

```python
def move_one_ball(arr):
    if len(arr) == 0:
        return True
    else:
        for i in range(len(arr)):
            if arr[i:] + arr[:i] == sorted(arr):
                return True
        return False

# Test cases
print(move_one_ball([3, 4, 5, 1, 2]))  # True
print(move_one_ball([3, 5, 4, 1, 2]))  # False
```

This script works by iterating over the array and checking if the array can be sorted by performing a right shift operation. If it can, the function returns True. If it can't, the function returns False.
