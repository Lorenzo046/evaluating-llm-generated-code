Here is a Python script that solves the problem:

```python
def func(n, m):
    if n > m:
        return -1
    else:
        avg = round((n + m) / 2)
        return bin(avg)

# Test cases
print(func(1, 5))  # => "0b11"
print(func(7, 5))  # => -1
print(func(10, 20))  # => "0b1111"
print(func(20, 33))  # => "0b11010"
```

This script first checks if `n` is greater than `m`. If it is, it returns `-1`. Otherwise, it calculates the average of `n` and `m`, rounds it to the nearest integer, and converts it to binary using Python's built-in `bin` function.
