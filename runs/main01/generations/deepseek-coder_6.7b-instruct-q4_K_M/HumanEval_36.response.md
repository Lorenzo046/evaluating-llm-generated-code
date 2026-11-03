Here is a Python script that solves the problem:

```python
def fizz_buzz(n: int) -> int:
    count = 0
    for i in range(1, n):
        if i % 11 == 0 or i % 13 == 0:
            count += str(i).count('7')
    return count

print(fizz_buzz(50))  # Output: 0
print(fizz_buzz(78))  # Output: 2
print(fizz_buzz(79))  # Output: 3
```

This script defines a function `fizz_buzz` that takes an integer `n` as input and returns the number of times the digit 7 appears in integers less than `n` which are divisible by 11 or 13. The function iterates over all integers from 1 to `n` (exclusive), checks if the current integer is divisible by 11 or 13, and if so, converts it to a string and counts the number of times the digit 7 appears in it. The total count is then returned.
