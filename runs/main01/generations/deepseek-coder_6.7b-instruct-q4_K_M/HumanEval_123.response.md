Here is a Python script that solves the problem:

```python
def get_odd_collatz(n):
    collatz = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        collatz.append(n)
    return sorted([x for x in collatz if x % 2 != 0])

print(get_odd_collatz(5))  # Output: [1, 5]
```

This script first generates the Collatz sequence for the given number `n`. It then filters the sequence to only include the odd numbers and returns the sorted list.
