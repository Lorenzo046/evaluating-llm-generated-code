Here is a Python script that solves the problem:

```python
def func(n: int):
    count = 0
    for i in range(1, n):
        if i % 11 == 0 or i % 13 == 0:
            count += str(i).count('7')
    return count

# Test cases
print(func(50))  # Output: 0
print(func(78))  # Output: 2
print(func(79))  # Output: 3
```

This script defines a function `func` that takes an integer `n` as input. It then iterates over all integers less than `n`. If the current integer is divisible by 11 or 13, it converts the integer to a string and counts the number of times the digit '7' appears in the string. The total count is then returned.

The test cases are provided at the end of the script.
