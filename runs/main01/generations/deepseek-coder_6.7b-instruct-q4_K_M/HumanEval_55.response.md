Here is a Python script that solves the problem:

```python
def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    if n <= 0:
        return "Input should be a positive integer."
    elif n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        a, b = 1, 1
        for _ in range(2, n):
            a, b = b, a + b
        return b

# Test cases
print(fib(10))  # 55
print(fib(1))   # 1
print(fib(8))   # 21
```

This script defines a function `fib(n)` that returns the n-th Fibonacci number. The Fibonacci sequence is a series of numbers in which each number is the sum of the two preceding ones. The sequence starts with 1 and 1.

The function first checks if the input `n` is less than or equal to 0. If it is, the function returns an error message. If `n` is 1 or 2, the function returns 1, as these are the first two numbers in the Fibonacci sequence.

For `n` greater than 2, the function uses a loop to calculate the n-th Fibonacci number. It starts with the first two numbers in the sequence (1 and 1), and then repeatedly updates these two variables to hold the next two numbers in the sequence.

Finally, the script tests the function with some test cases.
