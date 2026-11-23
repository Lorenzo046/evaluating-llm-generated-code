Here is a Python script that solves the problem:

```python
def func(lst):
    return sum(lst[i] for i in range(0, len(lst), 2) if lst[i] % 2 != 0)

# Test cases
print(func([5, 8, 7, 1]))  # Should print 12
print(func([3, 3, 3, 3, 3]))  # Should print 9
print(func([30, 13, 24, 321]))  # Should print 0
```

This script uses a generator expression to iterate over the elements in the list at even indices (`range(0, len(lst), 2)`) and only adds them to the sum if they are odd (`if lst[i] % 2 != 0`). The `sum` function then adds up all of the odd elements at even indices in the list.
