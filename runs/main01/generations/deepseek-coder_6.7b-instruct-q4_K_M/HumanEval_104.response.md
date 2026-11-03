Here is a Python script that solves the problem:

```python
def unique_digits(x):
    """Given a list of positive integers x. return a sorted list of all 
    elements that hasn't any even digit.

    Note: Returned list should be sorted in increasing order.
    
    For example:
    >>> unique_digits([15, 33, 1422, 1])
    [1, 15, 33]
    >>> unique_digits([152, 323, 1422, 10])
    []
    """
    def has_even_digit(n):
        """Check if a number has an even digit."""
        return any(int(digit) % 2 == 0 for digit in str(n))

    return sorted([num for num in x if not has_even_digit(num)])

# Test cases
print(unique_digits([15, 33, 1422, 1]))  # [1, 15, 33]
print(unique_digits([152, 323, 1422, 10]))  # []
```

This script defines a function `unique_digits` that takes a list of positive integers as input. It uses a helper function `has_even_digit` to check if a number has an even digit. The main function uses a list comprehension to generate a new list that contains only the numbers from the input list that do not have an even digit. The new list is then sorted in increasing order before being returned.
