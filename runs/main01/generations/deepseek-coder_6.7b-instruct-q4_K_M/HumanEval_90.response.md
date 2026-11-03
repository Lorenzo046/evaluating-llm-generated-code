Here is a Python script that solves the problem:

```python
def next_smallest(lst):
    if len(lst) < 2:
        return None
    lst = list(set(lst))  # remove duplicates
    lst.sort()  # sort the list
    return lst[1] if len(lst) > 1 else None

# Test cases
print(next_smallest([1, 2, 3, 4, 5]))  # 2
print(next_smallest([5, 1, 4, 3, 2]))  # 2
print(next_smallest([]))  # None
print(next_smallest([1, 1]))  # None
```

This script first checks if the list has less than 2 elements. If so, it returns None. Then it removes duplicates from the list and sorts it. Finally, it returns the second element of the sorted list if it exists, otherwise it returns None.
