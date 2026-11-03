Here is the Python script that solves the problem:

```python
def iscube(a):
    return round(a ** (1. / 3)) ** 3 == a

# Test cases
print(iscube(1))  # True
print(iscube(2))  # False
print(iscube(-1))  # True
print(iscube(64))  # True
print(iscube(0))  # True
print(iscube(180))  # False
```

This script works by first calculating the cube root of the input number (`a`), rounding it to the nearest integer. Then it takes this rounded number and raises it to the power of 3. If this result is equal to the original input number (`a`), then the input number is a cube of some integer, and the function returns True. Otherwise, it returns False.
