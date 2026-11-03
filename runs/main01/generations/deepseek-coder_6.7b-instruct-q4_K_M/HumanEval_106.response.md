Here is a Python script that solves the problem:

```python
def f(n):
    def factorial(x):
        if x == 0:
            return 1
        else:
            return x * factorial(x - 1)

    def sum_to_n(x):
        return x * (x + 1) // 2

    result = []
    for i in range(1, n + 1):
        if i % 2 == 0:
            result.append(factorial(i))
        else:
            result.append(sum_to_n(i))
    return result

print(f(5))  # Output: [1, 2, 6, 24, 15]
```

This script defines two helper functions `factorial` and `sum_to_n` to calculate the factorial and the sum of numbers from 1 to n respectively. The main function `f` iterates from 1 to `n`, and for each `i`, it checks if `i` is even. If `i` is even, it appends the factorial of `i` to the result list. Otherwise, it appends the sum of numbers from 1 to `i` to the result list.
