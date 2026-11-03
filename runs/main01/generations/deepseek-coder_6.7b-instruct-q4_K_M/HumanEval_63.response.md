Here is a Python script that solves the problem:

```python
def fibfib(n: int):
    if n == 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        fibfib_values = [0, 0, 1]
        for i in range(3, n+1):
            fibfib_values.append(fibfib_values[i-1] + fibfib_values[i-2] + fibfib_values[i-3])
        return fibfib_values[n]

# Test cases
print(fibfib(1))  # Output: 0
print(fibfib(5))  # Output: 4
print(fibfib(8))  # Output: 24
```

This script defines a function `fibfib(n)` that computes the n-th element of the FibFib number sequence. The function uses a list `fibfib_values` to store the computed values of the sequence, which allows it to efficiently compute larger values of `n`. The function then returns the n-th element of `fibfib_values`.

The test cases at the end of the script verify that the function works correctly for some example inputs.
