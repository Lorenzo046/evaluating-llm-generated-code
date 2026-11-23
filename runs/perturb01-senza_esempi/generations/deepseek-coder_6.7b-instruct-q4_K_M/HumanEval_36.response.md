Here is a Python script that solves the problem:

```python
def fizz_buzz(n: int) -> int:
    """Return the number of times the digit 7 appears in integers less than n which are divisible by 11 or 13.
    """
    count = 0
    for i in range(n):
        if i % 11 == 0 or i % 13 == 0:
            count += str(i).count('7')
    return count

# Test the function
print(fizz_buzz(1000))
```

This script defines a function `fizz_buzz` that takes an integer `n` as input and returns the number of times the digit 7 appears in integers less than `n` which are divisible by 11 or 13. The function uses a for loop to iterate over all integers less than `n`. If an integer is divisible by 11 or 13, it converts the integer to a string and counts the number of times the digit 7 appears in the string. The count is then added to a running total. The function finally returns the total count.

The script then tests the function with `n` set to 1000 and prints the result.
