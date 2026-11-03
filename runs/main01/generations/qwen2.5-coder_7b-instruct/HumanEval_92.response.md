```
python
def any_int(x, y, z):
    # Check if all numbers are integers
    if not all(isinstance(i, int) for i in [x, y, z]):
        return False
    # Check if any number is equal to the sum of the other two
    return x + y == z or x + z == y or y + z == x

# Test cases
print(any_int(5, 2, 7))  # ➞ True
print(any_int(3, 2, 2))  # ➞ False
print(any_int(3, -2, 1)) # ➞ True
print(any_int(3.6, -2.2, 2)) # ➞ False
```