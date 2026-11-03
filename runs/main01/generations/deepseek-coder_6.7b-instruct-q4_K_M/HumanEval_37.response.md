Here is a Python script that solves the problem:

```python
def sort_even(l: list):
    even_indices_values = sorted([l[i] for i in range(0, len(l), 2)])
    l_prime = l[:]
    for i in range(0, len(l), 2):
        l_prime[i] = even_indices_values.pop(0)
    return l_prime

# Test cases
print(sort_even([1, 2, 3]))  # [1, 2, 3]
print(sort_even([5, 6, 3, 4]))  # [3, 6, 5, 4]
```

This script first creates a sorted list of the values at even indices in the input list. It then creates a copy of the input list and replaces the values at even indices with the sorted values. The modified list is then returned.
