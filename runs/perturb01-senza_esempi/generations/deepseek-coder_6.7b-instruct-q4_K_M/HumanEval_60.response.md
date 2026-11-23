Sure, here is a simple Python script that sums numbers from 1 to n:

```python
def sum_to_n(n: int):
    """sum_to_n is a function that sums numbers from 1 to n.
    """
    return sum(range(1, n+1))

# Test the function
print(sum_to_n(5))  # Output: 15
```

In this script, the function `sum_to_n` takes an integer `n` as input and returns the sum of all numbers from 1 to `n`. The `range` function is used to generate a sequence of numbers from 1 to `n` (inclusive), and the `sum` function is used to add up these numbers.
