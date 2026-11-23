```
python
def func(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.
    >>> func([1, 2, 4, 20])
    True
    >>> func([1, 20, 4, 10])
    False
    >>> func([4, 1, 0, -10])
    True
    """
    if not l:  # If the list is empty, it is considered monotonically increasing/decreasing
        return True
    
    increasing = decreasing = True
    
    for i in range(1, len(l)):
        if l[i] > l[i - 1]:
            decreasing = False
        elif l[i] < l[i - 1]:
            increasing = False
    
    return increasing or decreasing

# Test cases
print(func([1, 2, 4, 20]))  # Expected output: True
print(func([1, 20, 4, 10]))  # Expected output: False
print(func([4, 1, 0, -10]))  # Expected output: True
```