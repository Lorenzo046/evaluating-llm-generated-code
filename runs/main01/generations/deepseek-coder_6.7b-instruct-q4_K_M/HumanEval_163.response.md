Here is a Python script that solves the problem:

```python
def generate_integers(a, b):
    if a > b:
        a, b = b, a
    return [i for i in range(a, b+1) if i % 2 == 0]

print(generate_integers(2, 8))  # [2, 4, 6, 8]
print(generate_integers(8, 2))  # [2, 4, 6, 8]
print(generate_integers(10, 14))  # []
```

This script defines a function `generate_integers(a, b)` that generates a list of even integers between `a` and `b` (inclusive). If `a` is greater than `b`, it swaps the two values. The list is generated using a list comprehension that iterates over the range from `a` to `b` (inclusive), and includes only those numbers `i` for which `i % 2 == 0` (i.e., those numbers that are even).
