Here is a Python script that solves the problem:

```python
def largest_smallest_integers(lst):
    neg_nums = [x for x in lst if x < 0]
    pos_nums = [x for x in lst if x > 0]

    if not neg_nums:
        largest_neg = None
    else:
        largest_neg = max(neg_nums)

    if not pos_nums:
        smallest_pos = None
    else:
        smallest_pos = min(pos_nums)

    return (largest_neg, smallest_pos)

# Test cases
print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))  # == (None, 1)
print(largest_smallest_integers([]))  # == (None, None)
print(largest_smallest_integers([0]))  # == (None, None)
```

This script first separates the negative and positive numbers into two lists. Then it finds the maximum of the negative numbers and the minimum of the positive numbers. If there are no negative or positive numbers, it returns `None` for the corresponding value.
