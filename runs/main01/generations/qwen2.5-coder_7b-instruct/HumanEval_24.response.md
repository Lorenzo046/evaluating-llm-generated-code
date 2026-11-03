```
python
def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in range(n - 1, 0, -1):
        if n % i == 0:
            return i
    return 1  # If no divisor is found, return 1 (every number is divisible by 1)

# Test the function
print(largest_divisor(15))  # Expected output: 5
```