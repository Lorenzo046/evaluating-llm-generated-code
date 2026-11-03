Here is a Python script that solves the problem:

```python
def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers"""
    if n < 8:
        return False
    else:
        return n % 4 == 0

# Test cases
print(is_equal_to_sum_even(4))  # False
print(is_equal_to_sum_even(6))  # False
print(is_equal_to_sum_even(8))  # True
print(is_equal_to_sum_even(12))  # True
print(is_equal_to_sum_even(14))  # False
```

This script works by checking if the given number `n` is divisible by 4. If it is, then it can be written as the sum of exactly 4 positive even numbers. If it's not, then it can't be written as the sum of exactly 4 positive even numbers. The function returns `True` if `n` is divisible by 4, and `False` otherwise.
