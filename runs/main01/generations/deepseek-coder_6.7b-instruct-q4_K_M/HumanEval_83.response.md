Here is a Python script that solves the problem:

```python
def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1:
        return 2
    else:
        return 2 * (9 ** (n-1))

# Test the function
print(starts_one_ends(1))  # Output: 2
print(starts_one_ends(2))  # Output: 18
print(starts_one_ends(3))  # Output: 162
```

This script defines a function `starts_one_ends(n)` that calculates the count of n-digit positive integers that start or end with 1. If `n` is 1, the function returns 2 because there are two 1-digit numbers that start or end with 1 (1 and 0). For `n` greater than 1, the function returns 2 times the count of (n-1)-digit numbers that start or end with 1. This is because for each (n-1)-digit number that starts or ends with 1, there are two possible n-digit numbers that start or end with 1 (by adding a 1 to the start or end of the (n-1)-digit number).
