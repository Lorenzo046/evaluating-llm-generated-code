```
python
def fizz_buzz(n: int) -> int:
    """Return the number of times the digit 7 appears in integers less than n which are divisible by 11 or 13.
    """
    count = 0
    for i in range(1, n):
        if i % 11 == 0 or i % 13 == 0:
            count += str(i).count('7')
    return count

# Example usage:
print(fizz_buzz(100))  # Output will be the number of times the digit 7 appears in numbers less than 100 that are divisible by 11 or 13
```