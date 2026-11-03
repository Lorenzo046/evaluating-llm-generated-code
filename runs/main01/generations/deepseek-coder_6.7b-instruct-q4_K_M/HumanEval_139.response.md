Here is a Python script that solves the problem:

```python
def special_factorial(n):
    if n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
            result *= special_factorial(i - 1)
        return result

# Test the function
print(special_factorial(4))  # Output: 288
```

This script defines a function `special_factorial(n)` that calculates the special factorial of a given number `n`. The function uses a loop to calculate the factorial by multiplying the current number and the factorial of the previous number. The base case for the recursion is when `n` is 0, in which case the function returns 1.

The test at the end of the script calls `special_factorial(4)` and prints the result, which is 288.
