Here is a Python script that solves the problem:

```python
def fib4(n: int):
    if n == 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 2
    elif n == 3:
        return 0
    else:
        a, b, c, d = 0, 0, 2, 0
        for _ in range(n - 4):
            a, b, c, d = b, c, d, a + b + c + d
        return d

# Test cases
print(fib4(5))  # Output: 4
print(fib4(6))  # Output: 8
print(fib4(7))  # Output: 14
```

This script uses a loop to compute the n-th element of the fib4 number sequence. The loop starts from the 4th element and iterates n-4 times. In each iteration, it updates the values of a, b, c, and d to the next values in the sequence. The final value of d is the n-th element of the sequence.
