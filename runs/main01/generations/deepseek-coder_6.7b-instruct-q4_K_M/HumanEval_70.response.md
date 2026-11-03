Here is a Python script that solves the problem:

```python
def strange_sort_list(lst):
    lst.sort()
    result = []
    while lst:
        result.append(lst.pop(0))
        if lst:
            result.append(lst.pop())
    return result

# Test cases
print(strange_sort_list([1, 2, 3, 4]))  # [1, 4, 2, 3]
print(strange_sort_list([5, 5, 5, 5]))  # [5, 5, 5, 5]
print(strange_sort_list([]))  # []
```

This script sorts the input list in ascending order, then it pops the first and last elements from the list and appends them to the result list. This process is repeated until the input list is empty. The result list is then returned.
