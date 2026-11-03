Here is a Python script that solves the problem:

```python
def sum_to_n(n: int):
    """sum_to_n is a function that sums numbers from 1 to n.
    """
    return sum(range(1, n+1))

# Test cases
print(sum_to_n(30))  # 465
print(sum_to_n(100))  # 5050
print(sum_to_n(5))  # 15
print(sum_to_n(10))  # 55
print(sum_to_n(1))  # 1
```

This script defines a function `sum_to_n` that takes an integer `n` as input and returns the sum of all integers from 1 to `n`. The `range` function is used to generate a sequence of numbers from 1 to `n`, and the `sum` function is used to add them all up. The test cases at the end of the script demonstrate the function's correctness by checking that it returns the expected results.
