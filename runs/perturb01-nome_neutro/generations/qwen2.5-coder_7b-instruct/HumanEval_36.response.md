```
python
def func(n: int) -> int:
    """Return the number of times the digit 7 appears in integers less than n which are divisible by 11 or 13.
    >>> func(50)
    0
    >>> func(78)
    2
    >>> func(79)
    3
    """
    count = 0
    for i in range(n):
        if i % 11 == 0 or i % 13 == 0:
            count += str(i).count('7')
    return count

# Test cases
print(func(50))  # Expected output: 0
print(func(78))  # Expected output: 2
print(func(79))  # Expected output: 3
```