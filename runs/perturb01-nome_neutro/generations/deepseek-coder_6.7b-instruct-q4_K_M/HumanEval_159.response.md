Here is a Python script that solves the problem:

```python
def func(number, need, remaining):
    if need <= remaining:
        return [number + need, remaining - need]
    else:
        return [number + remaining, 0]

# Test cases
print(func(5, 6, 10))  # -> [11, 4]
print(func(4, 8, 9))  # -> [12, 1]
print(func(1, 10, 10))  # -> [11, 0]
print(func(2, 11, 5))  # -> [7, 0]
```

This script defines a function `func` that takes three parameters: `number`, `need`, and `remaining`. If there are enough remaining carrots to satisfy the need, the function returns the total number of eaten carrots after meals and the number of carrots left after meals. If there are not enough remaining carrots, the function returns the total number of eaten carrots after meals and 0 as the number of carrots left after meals.
