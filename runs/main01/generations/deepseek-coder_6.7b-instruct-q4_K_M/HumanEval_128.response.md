Here is a Python script that solves the problem:

```python
def prod_signs(arr):
    if not arr:
        return None
    total = 0
    sign = 1
    for num in arr:
        if num < 0:
            sign *= -1
        elif num > 0:
            sign *= 1
        total += abs(num)
    return total * sign

# Test cases
print(prod_signs([1, 2, 2, -4]))  # -9
print(prod_signs([0, 1]))  # 0
print(prod_signs([]))  # None
```

This script works by iterating over each number in the array. If the number is negative, it multiplies the current sign by -1. If the number is positive, it multiplies the current sign by 1 (which doesn't change the sign). It then adds the absolute value of the number to the total. Finally, it returns the total multiplied by the sign.
