```
python
def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1:
        return 1  # Only '1' is the number that starts and ends with 1
    # For n > 1, calculate the count
    # There are 2*(10^(n-1)) possibilities in total for numbers starting or ending with 1
    # However, this double counts the numbers that both start and end with 1, so we subtract those (10^(n-2))
    return 2 * (10 ** (n - 1)) - (10 ** (n - 2))
```